**Status:** BUILT 2026-12-27 at Daniel's request ("Please build an improved version that feels more like vanilla"). **Played the same night** ([test record](../testing/2026-12-27-remaining-features-live-test.md)): it works, and the four faults found are fixed.
It replaces the one-page visit of the same morning, and the tavern-row bridge of [15 November](2026-11-15-adventurer-settlement-visit-bridge.md).

**Changed later on 2026-12-27** by [Fewer choices, fair rewards, a greeting, and an offer of a home](2026-12-27-visit-greetings-and-home-offer.md). Out of date below: what each place offers, the prices and pay of wool and letters, and where Eldad speaks up (now in the leader's house).

# The quarter as a place

## What was wrong

The visit was one conversation with the leader, shown inside the adventurer's own tent, because no picture was set and the game's default for a camp is a tent. It had no rolls,
the choices were the same everywhere, and it took the tavern's row in the town.

## What it is now

The town square has a row of its own for the quarter, and **the tavern is back** exactly as the game has it. In the quarter you walk to three places:

| Place | Picture (the game's own) | Whom you meet | What you can do |
|---|---|---|---|
| **The leader's house** | a room of the region | the leader | The meal, a household for the camp, the seat, making it your home |
| **The synagogue** | the game's synagogue; a room if the community hasn't built one | its most learned man | Something is going on (a man short of ten, a cracked letter in a scroll, a stranded traveller). Or go up to the Torah, give the sermon, or pray quietly |
| **The market street** | the craftsmen's street of the region | its best trader | Provisions, at the asked price or by haggling. Letters or wool for another community. Sometimes a false silk or a quarrel to step into |

- **Rolls** are measured against the person you face where there is one, and show their odds as the game does. Failing costs Prestige, opinion, gold or stress.
- **The street answers.** After a good or bad roll, what you meet in the street changes.
- **Women** aren't called to the Torah and don't give the sermon. They have a roll of their own instead.
- **Limits:** one thing in a year at each synagogue, one meal in a year, and one errand in a year from each market.
- **In danger,** the stalls are shut, but open for somebody who brings letters or goods.
- **Wool** costs 40 gold and sells for 90 or 25. **Letters** pay 25 for certain. Either must arrive within three years.
- **Eldad's** audiences are now in the leader's house as well, not in his tent.

## Where it is

`events/kehillah_visit_events.txt` (.0001 street, .0006 house, .0004 table, .0007 synagogue, .0008 market), `common/scripted_effects/kehillah_visit_effects.txt`, and the row in
`events/dlc/ep3/ep3_laamp_decision_events.txt` (.1000). `scripts/test_kehillah_visit_quarter.py` checks pictures, ways out, both outcomes of each roll, and that the tavern is the game's own.

## Not built

A **study house** for communities with a yeshiva: argue a page with the students, or look for a book. It comes next if this version plays well.

## To look at in the game

Console, as an adventurer: `event kehillah_visit_debug.<n>`.

1. **.1** the street. Is the picture a street, and does each place have its own?
2. **.4, .5, .6** the synagogue on three different days. **.7, .8** the market on two. **.9** with wool to sell.
3. Really travel to a town with a community and take the visit decision. Are both the tavern and the quarter there, and can you go back and forth between them?
4. Do the rolls show their odds, and does a small message say what happened?
