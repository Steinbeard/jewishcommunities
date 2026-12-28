**Status:** built 2026-12-28 by reading and arithmetic: no new linter findings, not played. Approved by Daniel ("Pillar proposals 1-4 sound good"). Changes the numbers of [three pillars, three behaviours](../spec/2026-12-24-three-pillars-three-behaviours.md) 4.7 and replaces its rule that the outside world counts only in Danger. Changes the deed fade of [the pillar model](../spec/2026-11-26-pillar-ceilings-deeds-and-founding.md). Greatness is untouched.

# Stability and Affluence, rebalanced

## The trouble

A game of forty years without a player, 77 communities in 1066 and 83 in 1106. Everything rose and almost nothing fell.

| Median (Strained / Healthy / Flourishing / Legendary) | 1066 | 1106 |
|---|---|---|
| Affluence | 392 (44/33/0/0) | 824 (4/9/60/10) |
| Stability | 451 (5/72/0/0) | 846 (6/21/39/17) |
| Greatness | 304 (61/16/0/0) | 630 (6/48/27/2) |

What stands by itself gave Stability 890 at the median in 1106. Deeds gave 82. Only waiting cases pulled down.

## What changed

**1. What stands by itself gives less.** Council posts, seats and annexes weigh 0.5 instead of 1.4, the task that carries out rulings gives at most 15 instead of 30, the Synagogue 0.7 instead of 1.4, the leading families half. The footing rose from 170 to 315, because at the start these items gave about 140 more than they do now. The court and its waiting cases keep their weight: they are the leader's own doing.

**2. Care follows the people.** Places to tend the sick, against adult members. A level of the Hekdesh is 8 places, an annex (kuppah, tamchui, hostel, burial society) 3, a post 3 to 5 by its holder's skill. All tended is +60, half of them nothing, none −60.

**3. What weighs on a community,** while its cause lasts. Each is a line in the tooltip.

| Line | When | Size |
|---|---|---|
| The lord is cold / hostile to us | his outlook on the Jews; his opinion of the leader adds to it | −40 / −80; −15 or −40 |
| A new lord sits on the throne | he took it under 2 years ago; under 5 | −40; −20 |
| The leader is not yet accepted | he followed another under 2 years ago; under 5; set over us by a lord after a dispute, ten years | −50; −25; −75 |
| We live with violence | an attack, ten years, by its severity; a rising, five years; an armed host marching | −10 to −100; −40; −50 more |
| Decrees weigh on us | the badge; the servants' decree; a ban on settlement; defying an expulsion | −30; −20; −40; −60 |
| The Quarter is overcrowded | each adult over the comfortable size and ten more; each without work beyond what we carry | −2; −3; at most −80 |
| Our members keep different customs | each percent beyond a fifth whose rite is not the leader's | −1; at most −60 |
| People are afraid | each point of Danger over 20 | −2; at most −80 |

A new weight goes through the cushion, so it is felt in full after about two years. A founder is not a new leader. The hope a new leader brings fell from 50 to 20 (and what a leader set over us loses of it, the same).

**4. Affluence.** Trade counts in full up to 150 (was 250), a fifth from there to 500, three fifths beyond, and never more than 500. Good and bad business is now counted on all our trade, not on the part that counts, so it moves Affluence more, both ways.

**5. Deeds last longer.** They fade by 3.5% a quarter instead of 5%: half gone in five years instead of three and a half. A deed repeated every year settles at 7.5 times its size instead of 5.4. This was not in the four proposals. Without it nobody could reach Legendary Stability, and bad deeds would be forgotten too soon.

**Day one is as it was.** The game opens with a cushion the size of whatever already weighs on a community, so a hostile lord in 1066 is felt over the first two years and not on the first day. The start median should be about 460 (was 451) and the lowest about 400 (was 378). The warning of dissolution begins under 150.

## Three communities, before and after

By hand from the script. *Small*: the median start. *Median*: 1106, 46 adults, Synagogue III, Hekdesh II with two annexes. *Large*: everything built and staffed, 72 adults, with a court at 100.

| Stability | Small | Median | Large |
|---|---|---|---|
| Footing | 170 → 315 | 170 → 315 | 170 → 315 |
| Court | 42 → 42 | 138 → 138 | 180 → 180 |
| Care | 63 → 50 | 125 → 29 | 176 → 55 |
| Synagogue | 56 → 28 | 140 → 70 | 224 → 112 |
| Council | 126 → 45 | 248 → 91 | 371 → 137 |
| Families | 0 → 0 | 50 → 25 | 100 → 50 |
| **Steady** | **457 → 480** | **871 → 668** | **1221 → 849** |
| Waiting cases | −24 → −24 | −192 → −192 | 0 |
| Overcrowding | none | 0 → about −20 | 0 → about −60 |

With an ordinary court (60) the large one rests at 729, the foot of Flourishing. Only the leader's own court lifts it to 849, and deeds must do the rest.

| Affluence | Small | Median | Large |
|---|---|---|---|
| Footing | 260 | 260 | 260 |
| Trades | 81 → 81 | 450 → 270 | 1000 → 500 |
| Work and charter | 46 | 115 | 160 |
| **Steady** | **387 → 387** | **825 → 645** | **1000 → 920** |

## The wall, rarer

**The trouble.** In the long game 76 of 83 communities had a wall by 1106 and 51 a fortified quarter. Any charter that allowed a watch was enough. An encouraging realm gave the top term to every charter at once, a step won was kept, and by 1106 all 81 regional charters stood at the top.

**First try, replaced the same day (c97ae88b).** The lord's outlook on the Jews had to be 50 or more at the moment of building. The charter still said the quarter could be walled when it could not, so the lord's leave stood in two places.

**What holds now (Daniel: "walls locked by the quarter defensive policy", and charters "much less likely to allow walls").** Only the charter decides, and few charters allow it. The outlook rule is gone.

| Level | What the charter must grant | Christian or Muslim charter | Basic charter (other lords) |
|---|---|---|---|
| Gates and Night Watch | a licensed watch, and the building right as before | Security, second rung | nothing: it has no term about a watch |
| Quarter Wall, Fortified Quarter | a walled quarter | Security, top rung, now named *Walled Quarter* | *Walled Quarter: Gated and Walled* |

Gates used to need no watch; they are "Gates and Night Watch", so now they do. A leader who is his own lord needs no charter. A rebuilt Quarter gets back what it had, and a wall that stands is never taken down.

**How a charter comes to grant it** (numbers in `kehillah_quarter_values.txt`):

| Way | Before | Now |
|---|---|---|
| The realm encourages settlement | always, unless the lord was cold | never by itself |
| The lord offers it when a charter is sealed | – | his outlook 35 or more, and Greatness 550 or more |
| The Shtadlan's petition at the sealing | 20 + 2 × Diplomacy percent, at most 60 | a quarter of that, at most 15; the lord well-disposed (15), Greatness 400 |
| His favour, or protection after a crisis | the second better term, always | 15 percent under the same two conditions, or the last term still open |
| Petition to Revise (players) | the lord weighs it at −40 | −80 |

**In 1066** 47 of 77 charters allowed a watch and so a wall; about 7 had the top rung (estimated from the log). Now 2 or 3 of 77 should have a walled quarter. No community starts with a wall.

**It can be lost.** The same paths as before, and Security is the first term to go: demands refused, a crisis that struck, a policy lowered, a new realm. New: when a realm raises its policy to Encouraged and writes its charters anew, a walled quarter it had granted stays, unless the lord is cold. A new lord of the same realm changes nothing by himself; a cold one makes demands, and refusing them costs the term.

**Computer communities fortify only in danger** (Danger 25 or more, `kehillah_fortified_ai_danger_needed`). A player may do it whenever the charter allows.

**What to expect in 1106.** A small model on the outlook and Greatness of the 77 communities in 1066, 1074 and 1080, with the rate of new charters from the log: about 30 percent hold the term long enough to build, so 23 to 35 percent with a wall. After 1080 the model is guesswork. A Fortified Quarter: 5 to 12 percent, a guess.

**To measure:** wall level 2 and 3 in 1086 and 1106, and `walled_term=1`, all in the census. Over a third with a wall: raise `kehillah_walled_quarter_offer_greatness` to 600. Under a fifth: lower it to 500. Too many fortified: raise the Danger number.

**Known and left alone**

- **Danger is not counted twice.** The charter term gives −2, the same for a watch and for a walled quarter; the stones give −15 or −25. But a walled quarter also lessens harm in an attack (a fifth instead of a tenth), so fewer top charters means somewhat harsher attacks.
- **Iberia.** The struggle reads the worth of the charter: 25 for a walled quarter, 10 for a watch, as before. The step comes less often, so charters move the struggle less.
- **A lord neither Christian nor Muslim** (a Jewish lord too) never grants the term by himself; only a player's petition wins it. So it was before, for walls.
- **Petition to Revise** asks nothing about Greatness; a well-liked player can win the term with a small community. Giving it up again counts as a large concession, though a wall already built stays.
- **Saves from before** keep the top rung where they had it, so walls stay common there. Only a new game shows the change.

## Danger, not changed

- **Its level.** The median was 0 in 1066, 1074 and 1080; 11 of 77 communities had 10 or more in 1080, and 5 had 30 or more. Before the floor at 0 the sum is about −26 at the median: a friendly lord (−12), Stability at 631 (−32), the charter and the wall outweigh wealth and renown.
- **What it does.** Each quarter Danger / 10 percent of an incident, never under a quarter percent (about 1% a year) and never over 12. An accusation becomes a mob in 25 + Danger / 2 of 100 cases. In 18 years and 77 communities the log had about 10 crises and 4 pogroms.
- **What this change does to it.** Lower Stability takes away about 13 points of shield, a missing wall 10 (20 where the quarter would have been fortified); less wealth gives back about 7. So Danger should rise by itself by 15 to 25 points in most communities, and reach some that were far under 0.
- **Recommendation:** leave it until the next long game. If attacks are still this rare, weaken the shield of Stability (a point for each 30 instead of each 20) before adding anything new.

## What to expect in 1106

A model on the tester's own save of 1106, with the chances of a new lord, a new leader and a cold lord guessed:

| | Median | Failing / Strained / Healthy / Flourishing / Legendary | Wanted |
|---|---|---|---|
| Stability | 560 to 590 | 0–1 / 16–18 / 54–55 / 11–13 / 0 | 600; a few / 8–15 / – / – / 2–6 |
| Affluence | about 630 | 0 / 4 / 50 / 29 / 0 | 600; same |

**The model does not reach every target.** It shows no Legendary community and hardly a Failing one. It leaves out what widens the spread: more attacks where walls are rare, good and bad years in trade, and deeds that a low community does not do. It also puts Stability near 440 around 1074, when cases pile up and little is built, with perhaps 30 of 77 Strained. If the early years prove too hard, raise the footing; if nobody becomes Legendary, slow the deed fade further.

**A Jewish Majority** needs all three pillars at Legendary, so it becomes rarer still: a computer community will seldom or never have one.

## What the tester should measure

1. `event kehillah_pillar_census_debug.1` in September 1066, 1074, 1086 and 1106. New in it: the eight weights, what stands by itself and the deeds, places for the sick, adults, crowding, the lord's outlook, the level of the wall.
2. Day one: Stability median 440 to 480, nobody under 350, no dissolution warning in the first two years.
3. Each weight: how many communities carry it and how much. One carried by nearly everybody is only a lower footing; one carried by nobody is not worth its line.
4. Falls of a band in twenty years (it was 7), communities that failed, and how many came back.
5. A player's community: can deeds bring it to Legendary, and how long does it stay there?
6. On screen: the Stability tooltip with nine lines, and the card with a weight among its three reasons.
7. A save from before this change: Stability falls to its new level over about two years, not at once.

## Weighed and left out

- **An accusation still pending, or a crisis in its early stages.** It ends in weeks, and its outcome already counts.
- **War, crusade and plague.** They count in Danger, which now reaches Stability by *People are afraid*.
- **A disputed succession that the community settled itself.** The new leader's own weight covers it. Only one set over it by a lord counts for more.
