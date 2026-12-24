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

## Twenty years, and the last fixes

**The world, 1066 to 1086, without a player.** 61 communities became 65; no crash. Levels from the lowest to the highest.

| Date | Affluence | Stability | Greatness |
|---|---|---|---|
| Jan 1067 | 0 · 22 · 39 · 0 · 0 | 0 · 1 · 60 · 0 · 0 | 0 · 44 · 15 · 2 · 0 |
| Jan 1076 | 0 · 1 · 43 · 17 · 1 | 1 · 5 · 45 · 11 · 0 | 0 · 15 · 41 · 4 · 2 |
| Jan 1086 | 0 · 4 · 25 · 33 · 3 | 0 · 8 · 33 · 22 · 2 | 0 · 16 · 40 · 6 · 3 |

- **Greatness had no brake at the top.** Jerusalem, Worms and Lucena reached the end of the scale, though only Jerusalem had a Gaon.
  Teachers, students and followers carried them, not the new offices. Beyond 700 a point now counts for half: the same three would
  show 875, 875 and 848. Worked out from the 1086 numbers; the twenty years were not run again with it.
- **How often offers came then:** about 1.6 a year, 2.1 at a ruler's own seat ([since changed](#work-for-everyone-and-twenty-years-again)). Of 63 communities each had 2 to 5 lords who could ask, and
  7 to 27 different requests open. Counted in 1086, then worked out with the board's own rule.
- **A flood in the log:** wanderers looking for a place to settle asked for the town of a county that has none. Mended.

**Then played at Baghdad, 867, with every fix in:**

| What | Seen |
|---|---|
| A lord has 99 of the 100 he owes | He pays it, and that settles it |
| He has 40 of 100 | He pays it, and owes a favor |
| An Exilarch, also that lord's Nagid, is caught in a lie | Both go at once, he keeps the title unconfirmed, and the news says so |
| A ruler dies with a request open | His heir is told three days later, carries no request, and the physician is home |
| A second community says yes | Too late: it no longer counts |
| A Nagid's ruler dies | He stays in office, and at the next quarter the new ruler confirms him |
| Greatness beyond 700 | Sura 805 shows 753, Pumbedita 730 shows 715: Far-Famed as before |

## Work for everyone, and twenty years again

What was added is in [section 13 of the contracts spec](../spec/2026-12-24-kehillah-contracts.md#13-how-often-and-work-for-the-other-communities).

**Played at Worms, 1066:**

| What | Seen |
|---|---|
| Every other community looks for work on the same days | All kinds of work, done well and badly. Worms hears only of its own Kaiser |
| Ask Around for Work | 75 prestige spent, an offer from Orléans at once, the decision greyed out for two years |
| Favors only from two stars up (added that evening) | At one star the favor is greyed out with its reason, for a job and for a loan; at two stars it can be taken. Thirty one-star jobs brought another community none |
| A contract is paid | 20 gold leaves the Kaiser's purse and reaches the chest |
| The rule Often | An offer on every try until five stand open, then no more |
| The two game rules | Both at the end of the game's list, on Normal, with their texts |

**The world again, 1066 to 1086, without a player,** with the slower Greatness and the other communities at work. 61 communities
became 64, no crash. Levels from the lowest to the highest:

| Date | Affluence | Stability | Greatness |
|---|---|---|---|
| Jan 1067 | 0 · 23 · 38 · 0 · 0 | 0 · 1 · 60 · 0 · 0 | 0 · 39 · 22 · 0 · 0 |
| Jan 1076 | 0 · 4 · 46 · 11 · 0 | 1 · 5 · 45 · 10 · 0 | 0 · 14 · 40 · 7 · 0 |
| Jan 1086 | 0 · 3 · 31 · 29 · 1 | 2 · 7 · 33 · 21 · 1 | 0 · 11 · 42 · 11 · 0 |

- **The brake on Greatness holds.** The highest stands at 875. In the first run three communities had reached the end of the scale.
- **The middle stands a little higher:** half of the communities are above 566, up from 503. Work is the likely reason: 55 of 64 had
  served a ruler with a translation or lessons.
- **370 jobs,** 85 in 100 done well. Half were translations and lessons, then news, healers and goods.
- **The lords can afford it.** They paid about 440 gold a year between them, and 42 times gave their word instead. The 55 lords whose
  towns or realms have a community held 2,700 gold at the start and 8,300 at the end. 45 of them had less than 50 gold at the start, 11 at
  the end.
- **Found: the work came too seldom,** once in three years each. The other communities spend their chests within a few years of the
  start and for most of the twenty years almost none could lend. The loan was picked anyway and came to nothing. They now choose
  work they can afford. Loans between them stay rare until the chests recover, late in the twenty years.
  Five years played again with that: 0.38 jobs a year each, one every two and a half years.
- **The wanderers' flood in the log is gone.** Nothing from the contracts either.
- One game before this closed itself while paused, with the validator running beside it. Memory is the likeliest cause. It didn't
  happen again with the game alone.

## Not tested

- The settings Rare and Off in play.
- Every text about another community's work: all eighteen came up without an error, four were read.
- After their fixes: the tooltip with its title twice, and the Iberian struggle's notice from a petition. From the start of a
  game that notice is right.
- An Exilarch's own list in play: only its numbers were checked.

**Open:** `gui/window_county_view.gui`, our copy of a vanilla window, calls two things in seven places that CK3 1.21.2 no longer has
(`GUIDistrictItem.HasImmediatelyUpgradableBuilding`, `HOLDING_RECOMMENDED_CONSTRUCTION_HERE`). It fills the error log when a county is opened.
