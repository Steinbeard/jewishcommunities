# Culture headship among landless Jewish leaders — live test

**Status: TEST RECORD — 2026-12-15.** Run against Daniel's open debug game (player: Fez, paused at 22 January 1067).
No mod files changed. Answers the open item at
[2026-12-03-ck3-1.21.1-port.md](../implementation/2026-12-03-ck3-1.21.1-port.md) §4 (l.635).

## Method

`ck3_script` probes: a survey of every `heritage_israelite` culture and its rulers;
`recalculate_cultural_heads_of_type = domain` twice; a ranking of Ma'aravi and Beta Israel by moving the head to
another culture, recalculating, repeating, then restoring; a stat boost on the Ma'aravi player.

## Results

- All Jewish cultures use `head_determination_domain`. Landless leaders all tie at domain 0 and realm 0.
- Recalculation is repeatable: a second pass changed nothing.
- It does not keep the sitting head. The first forced pass replaced the heads of Mizrahi, Italki, Radhanite,
  Sephardi and Ashkenazi.
- Ma'aravi ranking: Sijilmasa, Qalaa Bani Hammad, Fez (player), Mahdia, Ouargla, Djerba, Salé. Restoring everyone
  returned headship to Sijilmasa.
- Adding 100,000 prestige, piety and gold and +50 to every skill to the player (ranked third) did not change the head.
- The ranking does not follow prestige, piety, learning, diplomacy, age, gold or character id. It does not look like
  title definition order. **What fixes the order is unknown.**
- Beta Israel: the independent Duke of Gondar (adult, three counties, none of Beta Israel culture) was never head.
  A landless company held it, and with both companies removed the culture had no head. So a landed ruler does not
  necessarily outrank landless ones. Why is unknown; a likely factor is that no county has the culture.

## Not tested

Community size, buildings, domicile level; whether the order holds in another campaign; a culture that has counties
and both landed and landless rulers.

## Consequence

Headship among landless leaders is in effect arbitrary and script cannot assign it. Mod content should not treat
`culture_head` as a mark of merit or leadership. Keeping or neutralising what hangs on it is a design decision,
not made here.

## Side effect on the test game

Some culture heads differ from before the test, and the player gained lifetime fame and devotion from the boost.
Reload instead of saving over it.
