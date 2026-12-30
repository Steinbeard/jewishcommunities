**Status:** tuned 2026-12-27 by reading only: not linted, not played. Changes the numbers of [Pressure by members](2026-12-27-members-square-and-teacher-grace.md) and [Messianic movements](2026-12-27-messianic-movements.md). **Since 2026-12-30 a ruling settles a fixed amount, no longer a share ([figures](2026-12-30-court-large-windows.md#1-a-ruling-settles-a-fixed-amount)); the tables below are from before that.**

# Balance after the first long run

A tester ran 1066 to 1100 in observer mode, 59 to 61 communities, nearly all led by the computer.

| Middle community | Sept 1066 | Jan 1075 | late 1080 | Jan 1100 |
|---|---|---|---|---|
| Pressure (limit 100) | 6 | 63 | 75 | 87 |
| Authority | 58 | 60 | 45 | 4 |
| Stability taken by waiting cases | -24 | -254 | -297 | -349 |
| Adult members (average) | 11 | 22 | 26 | 36 |

In 1100, 24 of 59 stood at 95 or more. Five Messianic movements began (1083, 1085, 1086, 1095, 1098).

**How the figures below were made.** Growth and relief are arithmetic from the script. Where Pressure settles, and how many movements arise, come from small simulations outside the game, with guesses named where they are used. The simulation of the old Pressure rule gives about 72 for 22 members and 83 for 36, near what was counted, so it is a fair guide; it is not proof.

## Fault 1: Pressure runs away

### Cause

1. **Growth had no brake.** Every member added the same, and members tripled. At 36 members about 33 cases a year came in.
2. **The computer sat too seldom.** It looked once a year, at the yearly pulse. A court rests a year from the day it sits: a few days after the pulse on the map, three months after it off the map. The next pulse therefore mostly found it still resting, so it sat every second year at best, about every 2.3 years in the simulation. A player may sit every year. A crisis, a missing panel, no presiding rabbi, or a leader away from his Quarter also stops a sitting; the 100 piety does not.
3. **A sitting could not catch up.** Three good rulings settle 58 percent of what waits under full jurisdiction, 46 with appeals, 33 under the lord's courts. At 36 members about 75 came in between two sittings.
4. **Authority followed.** Above 75 the court lost 2 a quarter, 8 a year, against about 6 won in a sitting every 2.3 years, and 10 at most successions.

**Is it a spiral?** Hardly. Authority does not enter the relief of a ruling; only the charter does. A court of low standing sees more rulings refused, and a refused ruling settles nothing, so there is a weak loop in sittings held on the map.

**Did the old rule do it too?** Yes, more slowly. It counted families: 0.5 each, 0.5 for a hard head. Families are dynasty houses with a head, and since 7 December nothing limits their number. If 36 adults are 14 families (2.6 adults each, the ratio the change of today assumed; not counted in the game), growth was 6.6 a quarter against 8.2, and Pressure settles near 78 under appeals instead of 83. The members rule made it worse; it did not start it.

### Change

- **Each further member adds less.** The first ten count in full, the next ten 0.4, the rest 0.2 (`kehillah_court_pressure_counted_members_value`). Hard natures and rivalries shrink by the same share. The tooltip's yearly figures use the same values; the share for the names in it is kept on the title once a quarter, with the list itself.
- **The computer looks twice a year** (`kehillah_bet_din_ai.0011`, 183 days after the pulse), under the same rest and the same tests. The chance at each look is 10 + 1.2 for each point of Pressure, at most 90 (was 0.8). It has no relief that a player lacks.
- **Authority has a floor for this loss only:** a crowded docket by itself stops lowering it at 25, Heeded. Failed sittings, appeals and successions still can. The tooltip's warning hides there too.

### The tables

Growth a quarter. Counted for 8 and 13 members (1.90 and 2.91 in the short test); above that, assumed 22 percent of hard nature and 1, 2 and 3 pairs of rivals. No overcrowding, no Dayyan preparing.

| Members | Count as | Before | After | After, a year |
|---|---|---|---|---|
| 8 | 8 | 1.91 | 1.91 | 7.6 |
| 13 | 11.2 | 2.91 | 2.60 | 10.4 |
| 22 | 14.4 | 5.13 | 3.59 | 14.4 |
| 36 | 17.2 | 8.17 | 4.26 | 17.0 |
| 69 | 23.8 | 14.44 | 5.42 | 21.7 |

What a sitting of three good rulings settles (unchanged), by what waits. A ruling settles a quarter of it, never less than 10, times the charter's factor.

| Waiting | Full jurisdiction | Appeals | Lord's courts |
|---|---|---|---|
| 30 | 30 | 22 | 15 |
| 60 | 36 | 28 | 20 |
| 90 | 52 | 42 | 30 |

Where Pressure settles, on average over decades, for a computer leader of learning 15 whose court is stopped by a crisis in about one year of seven:

| Members | Full: before, after | Appeals: before, after | Lord's courts: before, after |
|---|---|---|---|
| 8 | 26, 12 | 34, 14 | 53, 26 |
| 13 | 37, 16 | 51, 21 | 70, 43 |
| 22 | 58, 22 | 72, 35 | 86, 58 |
| 36 | 73, 27 | 83, 43 | 91, 67 |
| 69 | 83, 37 | 89, 56 | 94, 80 |

He sits about every 1.7 to 2.2 years for 22 members and more. A small community lies below the wished 20 to 50. A large one under the lord's courts still climbs; that is the charter's price.

For a player with full jurisdiction and the same judge, just before a sitting and just after it:

| Members | Every year: before the change | after | Every three years: before the change | after |
|---|---|---|---|---|
| 8 | 8, 0 | 8, 0 | 24, 1 | 24, 1 |
| 13 | 12, 0 | 10, 0 | 52, 18 | 41, 10 |
| 22 | 21, 0 | 14, 0 | 98, 42 | 73, 30 |
| 36 | 47, 14 | 17, 0 | 100, 44 | 88, 38 |
| 69 | 96, 41 | 22, 1 | 100, 43 | 99, 43 |

A player who sits every year now holds any size easily, perhaps too easily. To make large communities harder, raise `kehillah_court_pressure_crowd_rest`.

## Fault 2: too many Messianic movements

### Cause

The old estimate of 10 to 14 came from a simulation with guessed rates. Its movements stop at the right number only if shocks are rare, and three things make them less rare:

- **An edict counts once for every community under the ruler.** `kehillah_expulsion_start_effect` raises the region by 20 each time. A king with four communities brings a region from calm to feverish in a day, and its neighbours to high. The simulation counted one.
- **Every rise reaches two to five neighbours at half strength**, while a region falls by only 5 a year. When shocks are a little more frequent the regions stay stirred: the count grows much faster than the shocks do.
- **Nothing looked at the rest of the map.** The fifteen regions roll separately, and after a crusade several are high or feverish at once.

With edicts counted as the script counts them, the old chances give 19 in 200 years at the guessed rates, and 38 if shocks come 1.6 times as often. That second case gives 4.8 for 1066 to 1100, against the 5 counted, so it is taken as the game's real pace. (Five is a small number: a true pace half or twice that is possible. How often each region was stirring, and the number of mobs and edicts, were not counted.)

The fifteen years' rest is applied as written, and a player's region has the same chances as any other; only the player himself is never chosen.

### Change

- Yearly chances **0.5, 2 and 5** percent at stirring, high and feverish (were 3, 8 and 15).
- **For twelve years after a movement begins anywhere, a quarter of the chance is left** in the other regions (`kehillah_ms_lately`, `kehillah_ms_lately_share`).
- Anticipation is unchanged, because *Proclaim the Messiah* asks for it. Neither change touches that decision. With fewer movements to end it, Anticipation stays up longer, so the decision is open somewhat more often.

### The new arithmetic

Means of 300 simulated games, 1066 to 1266, one crusade in 1096 and later ones 15 to 60 years apart:

| Shocks | Old chances | New chances alone, no wait | New |
|---|---|---|---|
| As first guessed | 19 | 8 | 6 |
| 1.6 times (fits the run) | 38 | 20 | 13 to 14 (10 to 17 in most games) |
| 2 times | 53 | 31 | 18 |

By region-years at 1.6 times: about 385 stirring x 0.5% + 288 high x 2% + 384 feverish x 5% = 27; the wait takes half of it, since it is running about two thirds of the time. About a third begin within ten years of a crusade, and the longest quiet stretch is about 34 years. A Rhineland player would be within reach of about 5 in a hundred years, a Baghdad player about 1.

## Reported, not changed

**Buildings.** No script sets a pace: the engine's computer builds whenever it can pay, choosing by `ai_value`. The Synagogue has 100 at every level and most others about 10, so it goes first whenever it is allowed. Its five levels cost 10, 25, 50, 85 and 130 gold, and level 5 asks for seven families, a weak brake now that the number of families has no limit. Building to II and III was intended (pillar census of 24 December); nearly everyone at level 5 does not look so. The Beit Midrash stops at II because the third level is a yeshiva and asks for a head and his learning. **One number:** `kehillah_synagogue_cost_5` (130).

**Members.** They doubled in eight years, too fast for births, which take sixteen years to make an adult. A computer leader recruits whenever a post stands empty and the chest holds a reserve, and recruiting lists a family with a chance of at least 50 percent **each quarter**. New buildings open posts, posts bring families, and idle adults raise the wish to build. Recruiting is intended; the loop has no upper end but gold and does not look intended. **One number:** the floor `min = { value = 50 ...` in `kehillah_newcomers_fill_chance_value`.

**Seat disputes, 11 of 12 kept.** There is no roll at the end: the claimant wins only if the leaning is above 0. It starts at -15 because the head sits there, and a weak claim gives back only 3 (a full one 10). Officers and householders are weighed by their opinion of the claimant less that of the head, up to 25 each, and they live at the head's court. Deeds nearly cancel: the head answers after the claimant each round, for as much, and a claimant who is not in the town loses 5 a round. A Settled community adds nothing for him. The first number to try is the -15 in `kehillah_dispute_lean_value`.

## What to count in the next long run

1. The same four rows, at the same dates, with members and **families** for each community, and its jurisdiction. Expect the middle Pressure between 25 and 50 from 1075 on, and few at 95 or more.
2. Sittings: lines `KEHILLAH_BD_AI HANDOFF PASS` and `OFFSCREEN` for each community-year. Expect about 0.5; before, about 0.4.
3. Authority: the middle above 40 in 1100.
4. Danger that Stability is now too high: waiting cases took about 300 from it and should take about 150.
5. `MESSIAH: BEGUN` and `ENDED` with years; the Anticipation of each region every ten years; the number of pogroms, edicts and crusades. Expect up to 3 movements by 1100.
6. The Pressure tooltip in a community of more than ten: its lines add up to the yearly figure.
