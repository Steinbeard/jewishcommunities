**Status:** SECTION 2 BUILT 2026-12-25 at Daniel's request ("Could you add it?"), validated with xTiger, played in part the same day:
see section 7. Sections 3 and 4 are still a PROPOSAL. He asked whether weighing a seat is
underbaked, and said it is "not discoverable at all". Builds on [Stand for the Seat](2026-11-08-stand-for-the-seat.md)
and [adventurers, seats and invitations](2026-11-14-adventurers-seats-and-invitations.md). Would supersede how the board
counts in the first (section 3 here), and its rule that anyone may stand (section 2). Narrows "Rise" in the
[direction note](../iteration/2026-12-19-ambitions-and-agency-direction.md) to its smallest playable version.

# Finding and winning a seat

## 1. The problem

- **Nobody finds it.** The way in is to right-click the leader of another town. The only alert is for the Land of Israel.
- **Nothing happens after you stand.** You pay, then wait for a death.
- **Courting the board is nearly useless.** A fifth of its average opinion counts, so raising one of five men by 30 moves
  the score by about 1. A marriage is worth 20 and an endorsement 30.
- **It has no record of being played to the end.** The [checklist](../testing/2026-11-08-stand-for-the-seat-validation.md)
  is blank.

## 2. Finding it

1. **A decision, Seek a Seat** (Daniel, 2026-12-25: a decision is a reasonable place). Every Jewish community leader and
   Jewish adventurer sees it in the decision list, so a new player meets it by browsing. **Taking it needs one of
   these,** and the decision says which is missing:
   - he is a rabbi (Karaites and others without rabbis count, as they already do for founding a town);
   - his fame is **Distinguished** or higher, the second of five levels;
   - the town has asked for him, or he has married into one of its leading families.
2. **It opens the list of communities,** showing only seats he may stand for: the town, its leader with his age and
   health, what the town offers, and the player's place in line. Clicking a row weighs that seat. An adventurer cannot
   reach this list at all today.
3. **An alert, A Seat Will Soon Be Open,** when a leader is old or ailing, his town outranks the player's own, and the
   player would be among the first three in line. One alert at a time, for the best such seat. It works like the alert
   for the Land. **Changed 2026-12-28 (Daniel): it is a suggestion, not an alert,** because it is not urgent.
4. **While he stands,** the seat stays marked at the top of that list with his current place.

Right-clicking a leader still works, under the same rule. This replaces the answer of 2026-11-08 that anyone may stand.

**Landed Jewish rulers are left out for now.** A community leader needs a Quarter, and the game cannot give one to a
ruler who holds land, so winning would leave him broken. Later he could use the decision to put forward a relative or
courtier instead.

## 3. Seeing who decides

The window shows people before numbers:

- **The leader:** his age, his health, and whom he has endorsed.
- **The front-runner:** his portrait and his three strongest points, beside the player's.
- **The board:** each member by name, and whether he is for the player, against him or undecided, with his reasons in
  the tooltip.

**What counts changes with it.** Each board member who thinks well of a candidate adds a fixed amount to his score, and
each who thinks badly of him takes the same away. This replaces the average, for every candidate. One man won over is
then worth seeing, and gifts, sway and favors matter.

## 4. Something to do

**Go before the congregation.** While standing, the player may travel to the town once a year. One event there, with a
board member who is undecided or against him, and three ways to win him:

- teach from a book he knows well (Learning);
- settle a money quarrel between two families (Stewardship);
- speak to the town's lord for them (Diplomacy).

What the town values, by its leadership style, makes one of these easier. Success brings that man over. Failure costs
his regard.

**Ask him to step aside.** An old or ailing leader who has already endorsed the player may give up the seat while he
lives, for a pension and a place of honor. He weighs his opinion of the player, his health, and any grown sons.

## 5. Order

| Step | What | Playable by itself |
|---|---|---|
| 0 | Play winning and losing, as a leader (V1 to V8) and as an adventurer (V13) | Proves the ground |
| 1 | Finding it (section 2) | Yes |
| 2 | Seeing who decides (section 3) | Yes |
| 3 | Go before the congregation | Yes |
| 4 | Ask him to step aside | Last: a seat has never passed this way between two living leaders |

**The smallest version is steps 0 to 2.** Stop there and see whether it is fun.

**Left out:** AI leaders who stand for seats, rivals who scheme, a board that really votes, and carrying families and
books along.

**To check in step 2:** whether the tooltip on the player's score shows its parts. The lines it should list have no
names in the file, so it is probably empty.

## 6. Question for Daniel

May a leader step aside while he lives, by agreement? Recommended: yes. Otherwise every campaign still ends in waiting
for a death. It is the last step, so it need not be settled now.

## 7. What is built (2026-12-25)

The decision, the list, the alert and the shared rule of section 2. Files are named `kehillah_seek_seat`; variables start
with `kehillah_sks_`. The list, the alert and the weighing share one measure (`kehillah_sks_measure_effect`), so they
always agree on the player's place.

- The list can be sorted by the town's standing, the player's place or the leader's age. Weighing a seat closes it, and
  it comes back afterwards.
- The alert looks for a seat four times a year, so it can be up to three months late.
- What a town offers is one line on its row: what it values in a leader, and whether it is a royal capital, has a
  yeshiva, is led by the Nagid or is in crisis.
- In multiplayer, two players with the list open at once would see the place of whoever opened it last.

**Seen in the game 2026-12-25,** as the leader of Troyes: 2 and 3 below, and 6 for the list. Three things were wrong
and are fixed:

- The window opened in the middle, so the Decisions panel it is opened from covered its Weigh and close buttons. It is
  now left of middle, as the world ledger is.
- The Quarter window is drawn above it. Opening the list now closes the Quarter.
- The length of the line counted women in communities led by men only, who stay in the pool 100,000 points down. They
  are left out: Worms went from 1 of 9 to 1 of 5. In all 54 towns listed the place did not change.

**To check in the game** (restart it first: a new window needs that):

1. As the leader of Worms: the decision is in the list, and its three ways to qualify show as met or not.
2. It opens the list. Rows line up, each with a portrait, age, health and place, and the three columns sort.
3. Weigh opens the weighing for that town, with the same place as its row. Closing it brings the list back.
4. After standing, that town is first and marked.
5. As a Jewish adventurer, the decision and the list work the same way.
6. `event kehillah_seek_seat.9001` logs the list and the alert's seat to debug.log as `KEHILLAH_SKS`.
7. The alert appears within three months when there is such a seat, and clicking it opens the weighing.
