**Status:** test record, 2026-12-24, CK3 1.21.2. The first playtest of [the Nagid at court](../implementation/2026-12-24-nagid-at-court.md),
[a ruler asks a community](../implementation/2026-12-24-ruler-asks-a-community.md), the offers that name who will mind
([contracts, stage 2](../implementation/2026-12-24-kehillah-contracts-stage-2.md)) and the Greatness of who sits where
([step 3](../implementation/2026-12-24-three-pillars-step-3.md)). Pictures: [screenshots](screenshots/2026-12-24-pillars-and-contracts/).

# Pillars and contracts, played together

**How:** Granada and Sura, 1066 and 867, in five games: four from a clean copy of what was landed plus the fixes below, one from
the shared folder. The debug events post an offer or put the ruler in need; everything after that is the real event chain.

## What works

| What | Seen |
|---|---|
| **An offer names who will mind** | "Emir Badis" by name, his lost opinion, the chance that he hears of it, and that the office is at risk. Picture 01 |
| **He hears of it** | With a favor in hand the office can be saved; without one it is taken. A lie that is caught ends it at once, office and court post together. Picture 02 |
| **A favor founds the office** | With the favor offered the ruler says yes, and the favor is spent. Without it his reasons show as numbers. Picture 03 |
| **A ruler asks for gold** | 200 borrowed, 250 owed, with a bond. Where the chest holds less, the elders say so and bring 130. While he owes it, he can't promise a favor too: the answer is greyed out and says why. Pictures 04 and 05 |
| **A ruler asks for a physician** | The roll, the result two weeks later, the man kept at court, the community's name as a patron. Pictures 06 and 07 |
| **A ruler asks for a teacher** | A year of lessons: Hebrew, learning, and a favor. Pictures 08 and 09 |
| **Greatness of a Nagid and of a Gaon** | "Our leader is Nagid in Granada" and "A Gaon sits here", each in the list with its size. Pictures 10 and 13 |
| **Stability and Affluence** | Their lists read clearly beside it. Pictures 11 and 12 |
| **A lord pays from his own gold** | Emir Ali had 12 gold, less than the fee: he paid the 12 and owes the rest as a favor. Picture 14 |
| **A great teacher dies** | "We Remember Isaac", and his name joins the community's record. Picture 15 |

## The world by itself

867, eight years without a player, 23 communities. Levels from the lowest to the highest (below 150, 150, 400, 700, 950).

| Date | Affluence | Stability | Greatness |
|---|---|---|---|
| Jan 869 | 0 · 3 · 20 · 0 · 0 | 0 · 2 · 21 · 0 · 0 | 0 · 16 · 5 · 2 · 0 |
| Jan 873 | 0 · 1 · 22 · 0 · 0 | 0 · 3 · 20 · 0 · 0 | 0 · 14 · 7 · 2 · 0 |
| Jan 875 | 0 · 0 · 23 · 0 · 0 | 0 · 3 · 19 · 1 · 0 | 0 · 15 · 4 · 4 · 0 |

At the start Sura (738) and Pumbedita (735) are Far-Famed and nobody stands higher, as the spec asks. The mod logged
two kinds of error in those years, both older than this work: in the rewards for finishing a book and in adopting a tenet.

## Found and fixed

- The petition for a Nagid spent the favor without asking. Its box can now be unticked.
- A ruler who still owes a loan was promised a favor as well, which the game can't give. That answer is now greyed out and says why.
- The petition's tooltip flooded the error log, a contract card printed a raw key, one tooltip showed its title twice,
  and the Iberian struggle's notice failed when it came from a petition.

## Not tested

- After their fixes: the tooltip with its title twice, and the Iberian struggle's notice from a petition. From the start of a
  game that notice is right.
- An Exilarch's own list in play: only its numbers were checked.
- A community that loses its Nagid because the ruler dies.

**Open:** `gui/window_county_view.gui`, our copy of a vanilla window, calls two things in seven places that CK3 1.21.2 no longer has
(`GUIDistrictItem.HasImmediatelyUpgradableBuilding`, `HOLDING_RECOMMENDED_CONSTRUCTION_HERE`). It fills the error log when a county is opened.
