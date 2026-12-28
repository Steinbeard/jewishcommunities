**Status:** tuned 2026-12-28 by reading only: not linted, not played. Follows [the first balance pass](2026-12-27-balance-after-the-first-long-run.md), which it does not change. Changes numbers in [the pillars spec 4.2](../spec/2026-12-24-three-pillars-three-behaviours.md), [pogrom damage](2026-12-07-pogrom-building-damage.md), [the newcomers' roster](../spec/2026-12-08-newcomers-and-the-roster.md) and [the disputed leadership](2026-12-27-disputed-leadership.md).

# Balance: buildings, attacks, size and disputes

## What was counted

The tester's observer run, 1066 to 1100, about 60 communities, nearly all led by the computer:

| | Sept 1066 | Jan 1075 | late 1080 | Jan 1100 |
|---|---|---|---|---|
| Synagogues at level 5 | 1 | 1 | 9 | 45 of 59 |
| Synagogue, average level | 1.9 | 2.8 | 3.3 | 4.6 |
| Beit Midrash, average level | 1.3 | 2.1 | 2.2 | 2.4 |
| Adult members, average | 11 | 22 | 26 | 36 |
| Chest, median gold | 135 | 19 | 44 | 184 |
| Chests under 25 gold | 0 | 39 | 16 | 3 |

Seat disputes 1080 to 1095: 10 opened, 12 finished, the sitting leader kept the seat in 11.

For this pass the run's own saves (1080, 1085, 1090, 1095, 1100) and logs were read as well. Figures marked *saves* or *log* come from there. Everything about the future is arithmetic or a small model, and is marked so.

## A. Buildings

### Cause

1. **They cost nothing.** Prices were a fifth of the first design, set on 24 November so a player could look at every building.
2. **Income is higher than it looks.** *Saves:* the buildings of an active community in 1080, at the old prices, had cost a median of 53 gold for each year since 1066 (a tenth paid 29 or less, a tenth 83 or more; the buildings communities start with are in this figure, so the true sum is a little lower). From 1080 to 1085 the median was 52. A finished Quarter had cost about 1,500 gold in all, so by 1100 most had nothing left to build and the chests filled.
3. **The Synagogue's weight was 100**, against 4 to 12 for the rest.
4. **Its other demand was easy.** It asked for 7 families; the middle community had 7 in the mid-1070s and 9 by 1080 (*log*).

The Beit Midrash was **not** starved by the Synagogue. 47 of 59 stood at level 2 because level 3 is a yeshiva, which asks for a qualified head, a Shas and a settled community. That stays.

### Prices, in years of building money

A small community has about 30 gold a year to build with, a middling one 50, a great one 80.

| Building | Before | After | Small | Middling | Great | Days before | Days after |
|---|---|---|---|---|---|---|---|
| Synagogue 1 | 10 | 10 | 0.3 | 0.2 | 0.1 | 180 | 180 |
| Synagogue 2 | 25 | 30 | 1.0 | 0.6 | 0.4 | 180 | 180 |
| Synagogue 3 | 50 | 100 | 3.3 | 2.0 | 1.3 | 270 | 365 |
| Synagogue 4 | 85 | 240 | 8.0 | 4.8 | 3.0 | 270 | 545 |
| Synagogue 5 | 130 | 400 | 13.3 | 8.0 | 5.0 | 365 | 730 |
| Beit Midrash 1 / 2 | 12 / 28 | 12 / 34 | 0.4 / 1.1 | 0.2 / 0.7 | 0.2 / 0.4 | 120 / 120 | same |
| Beit Midrash 3 | 50 | 90 | 3.0 | 1.8 | 1.1 | 180 | 240 |
| Beit Midrash 4 | 50 | 180 | 6.0 | 3.6 | 2.3 | 270 | 365 |
| Beit Midrash 5 | 50 | 300 | 10.0 | 6.0 | 3.8 | 270 | 450 |
| Kahal House 1 / 2 | 12 / 28 | 12 / 34 | 0.4 / 1.1 | 0.2 / 0.7 | 0.2 / 0.4 | 120 / 120 | 120 / 180 |
| Kahal House 3, Hekdesh 3 | 50 | 160 | 5.3 | 3.2 | 2.0 | 180, 270 | 300 |
| Market, Workshops, Banking, Funduq, Wall 1 | 10 | 10 | 0.3 | 0.2 | 0.1 | 120 to 150 | same |
| the same, level 2 | 22 | 28 | 0.9 | 0.6 | 0.4 | 120 to 180 | 180 |
| the same, level 3 | 40 | 150 | 5.0 | 3.0 | 1.9 | 180 to 240 | 300 |
| Annexes | 12 / 28 | 12 / 34 | 0.4 / 1.1 | 0.2 / 0.7 | 0.2 / 0.4 | 120 / 180 | same |
| Genizah, Students' Hall | 50 | 80 | 2.7 | 1.6 | 1.0 | 120 | same |

Piety and Prestige are unchanged. Construction time is one whole number for each level, so it can differ by level. A community builds one thing at a time, so a long build also holds back the next.

The median Quarter of 1100 would cost 2,740 gold at these prices instead of 1,500 (*saves*, repriced). With the same money, a community of 1100 stands about where one stood in the early 1080s, and lower at the top.

### What the top asks for

| | Before | After |
|---|---|---|
| Synagogue 2 / 3 | 2 / 3 families | same |
| Synagogue 4 | 5 families | 7 families and a Beit Midrash (level 2) |
| Synagogue 5 | 7 families | 10 families and a Yeshiva (level 3) |

Both show in the building's own requirement list. No Prosperity or Greatness band was used: Daniel took pillar levels out of the building requirements on 24 December. The yeshiva is the real limit on level 5. In 1100 only 11 communities had one (*saves*).

### The computer's choice

Synagogue 100 at every level → 20 / 16 / 14 / 12 / 12. Beit Midrash 10 / 9 / 8 / 6 / 6 → 14 / 14 / 14 / 12 / 12. The rest unchanged.

### What to expect in 1100

A small model outside the game spends each community's own yearly sum, choosing among what it can pay for. At the old prices it gives 45 Synagogues at level 5 in 1100, the number counted, but it builds too fast before 1080 (26 against 9). At the new prices, with a fifth less income because communities are smaller:

| Synagogue level in 1100 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Model | 0 | 1 | 53 | 7 | 0 |

The trade buildings reach level 3 in about 60 percent of communities, the Kahal House in 36. The model never saves up for a great work, so it is too low at the top. With one level 5 and five level 4 from the start, and the yeshiva as the limit, **4 to 10** at level 5 is the honest guess.

## B. Attacks

### Cause

**The losses were real.** *Saves:* 47 levels or annexes were gone between 1080 and 1085, and 44 between 1085 and 1090, a few of them from moves and successions. The Quarter's record is rewritten from what still stands, so nothing comes back free. The yearly table missed them because it counts five buildings only, and most losses were annexes or were bought back within a year or two. *Log:* 23 struck Quarters lost 2.1 things each. The line "buildings lost N" is also written when N is 0, twice in the 23.

A loss cost about 70 gold to put right, a little over a year's money.

### Change

| Severity of the attack | Before | After |
|---|---|---|
| One trade building, or the Kahal House, down a level | from 20 | from 15; the Hekdesh can now be hit too |
| One annex wrecked | from 30 | from 25 |
| Synagogue down a level | from 45 | from 40 |
| A second trade building, if one stands at level 3 | never | from 50 |
| A second annex | from 60 | from 55 |
| Beit Midrash or scribes down a level | from 75 | from 65 |
| The Synagogue down a second level, if still at 3 or more | never | from 85 |

On 19 severities found in the log (11 to 69) this gives 2.7 losses an attack instead of 1.9. At the new prices they cost about 250 gold in a rich Quarter, five years' money. Attacks come no more often. Nothing falls below level 1. The gates and walls are still never damaged.

## C. Size

### Cause

Members arrive through the roster, births, wives who marry in, refugees, returning students and invitations. They leave by death, one family a year at most when something pushes them, the decision to ask families to leave, attacks and expulsion.

1. **Recruiting was fast.** At least 50% a quarter while any post stood empty.
2. **Every building opened posts**, and posts were the only limit on size. Buildings brought people, whose work paid for buildings.
3. **Most arrivals only changed places.** *Log:* of 677 families taken in from 1080 on, 547 came from another community as ordinary families, 42 from crowded ones, 2 from the road, and 86 were newly made. A family that left opened a post behind it, which was filled in turn.
4. **The total grew from within.** New families came with one to four children, scripted births added 244 more in the same stretch of log, and nothing slowed either while there was work.

### Change

**Slower recruiting, own people first.**

| | Before | After |
|---|---|---|
| Recruiting multiplies the chance by | 2.5 | 2 |
| and lifts it to at least | 50% | 25% |
| Two or more members without work | no effect | half the chance |
| Quarter full (below) | no effect | a quarter of the chance |
| The computer recruits | while a post is empty and it has over 36 gold | also only with fewer than two idle and room in the Quarter |

A typical recruiting community was listed two families a year. It is now one, half of one with idle members, a quarter of one when full.

**The counterweight: a comfortable size.** Built, because it only adds conditions to the newcomer, birth and departure systems. It is not a limit: nobody is turned away.

Comfortable size = 6, + 2 for each Synagogue level, + 5 with a yeshiva, + 0 / 3 / 7 / 12 / 16 by Affluence band.

| Community | Adults in comfort |
|---|---|
| Synagogue 2, Affluence 150 to 400 | 13 |
| Synagogue 3, 400 to 700 | 19 |
| Synagogue 3, 700 and up | 24 |
| Synagogue 4 with a yeshiva, 700 and up | 31 |
| Synagogue 5 with a yeshiva, 700 / 950 and up | 33 / 37 |

Over it:
- fewer families ask for a place;
- scripted births stop, and the engine alone gives a couple one child or none;
- the yearly chance that a family leaves rises by 5 for each adult too many, at most 40;
- families looking for a place come first from full communities, then from poor ones.

A family is also 10 likelier to leave a community below 150 Affluence, and 10 likelier in the ten years after an attack. It goes only where there is an open post and room, and prefers settled and prosperous places.

At the start of the run there were about 660 adults, in 1100 about 2,100. Sixty comfortable sizes add up to about 1,250, or 21 each.

## D. Disputes

### Cause

A weak claimant had 3 in 100 a year whether or not anyone wanted him. Once it opened, he began at -15 + 3. A prosperous community added -6, and the officers, whom the leader chose, spoke for a quarter of their opinion each way. The two men's acts nearly cancelled out. An average claimant therefore started near -28 and lost.

### Change: who opens one

| Yearly chance, in 100 | Before | After |
|---|---|---|
| Weak claim | 3 | 2 |
| Strong claim | 8 | 7 |
| A wanderer who set out to press it | + 10 | + 10 |
| Unstable community, officers who prefer him | + up to 40 in all | same |
| **Then multiplied by his prospects:** | | |
| the community would lean over 15 against him | | × 0.1 |
| over 5 against him | | × 0.5 |
| about even | | × 1 |
| over 5 for him | | × 1.5 |

So a weak claimant nobody wants goes from 3 to 0.2, a strong one with fair support from 8 to 7 or more. Only driven men are considered, as before. Of several, one more learned than the leader comes forward first.

### Change: the contest

| | Before | After |
|---|---|---|
| The leader already sits there | -15 | -8 |
| Strong / weak claim | 10 / 3 | 12 / 6 |
| Officers' opinion | a quarter, at most 25 | a fifth, at most 20 |
| Learning, claimant less leader | × 1, at most 15 | × 1.5, at most 20 |
| Piety level, claimant less leader | × 4, at most 12 | × 5, at most 15 |
| Claimant speaks: won / lost | 10 / 6 | 12 / 5 |
| Claimant wins an officer: won / lost | 4 / 3 | 6 / 3 |
| Claimant feeds the poor | 7 | 8 |
| Claimant answers the leader: won / lost | 8 / 5 | 9 / 5 |

The leader's own acts are unchanged. Learning and piety count both ways: a learned leader is safer than before. A claimant who opens at about -7, and gains 2 more than the leader over three rounds with a spread of 12 either way, wins about one time in three. The opening figure and the spread are guesses.

A player is still told the day a dispute opens and has every answer he had.

## What a player at Worms sees

- **Start:** nothing changes in what stands. Levels 1 and 2 cost at most 6 gold more.
- **Building:** a level 3 is a plan for two or three years, not a few months. The Synagogue is already Sha'ar HaShamayim, but if a mob burns it the level costs 400 gold and two years, and needs a yeshiva and ten families.
- **Families:** Recruiting brings about one family a year instead of two. The Newcomers card names the two new reasons, and says how many adults the Quarter houses in comfort. Some families move away from a full Quarter.
- **Attacks** cost more, above all to a rich Quarter.
- **Disputes** are rarer and more dangerous.

## What to count next

| | Count | Hoped for in 1100 |
|---|---|---|
| A | Synagogues at each level, every five years | 4 to 10 at level 5, most at 2 or 3 |
| B | Levels standing before and two years after each attack, all buildings | not all bought back after two years |
| C | Adult members: median and the ten largest | median 12 to 25, great seats 30 to 45 |
| D | Disputes opened, and how many the claimant won | under 10 in 15 years, one in three |

Also watch chests under 25 gold about 1070 to 1075. Levels 1 and 2 were kept cheap for that reason, but a chest can now be emptied by one level 3.

## Left for Daniel

- **Two years for the last Synagogue level** stops all other building meanwhile. Shorter if it feels dead in play.
- **Costs to the player and the computer are the same.** If 400 gold is too much by hand, the price should fall for both.
- **Comfortable size** brings back a soft form of the headcount he removed on 7 December. It turns nobody away. If he dislikes it, the slower recruiting stands without it.
- **Fewer members also bring fewer cases** to the Bet Din, so Pressure should settle a little lower than the last pass worked out.
