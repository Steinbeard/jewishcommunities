**Status:** BUILT 2026-12-25, CK3 1.21.2. xTiger and the unit tests add nothing new. **Not yet seen in game.** This is the first
version (section 6) of [Work done in person](../spec/2026-12-25-work-done-in-person.md). It builds on the journey in
[More kinds of work](2026-12-24-more-kinds-of-work.md).

# Travel for contracts, first version: how it is built

## The waits

Every wait inside a contract goes through `kehillah_ct_wait_effect` (EVENT, MIN, MAX), which also sets the timed variable
`kehillah_ct_hear_by` on the contract. The days are those of the spec's section 5, with these exceptions:

- A lord who was sent second-rate goods and asked to give us "a month" (`.0113`) still waits 8 to 15 days for them.
- The Envoy's own waits are unchanged, except that a leader's return is now noticed within 3 to 6 days instead of 8 to 12.

## The line in the contract window

`KehillahContractWait`, once the work is taken up, says one of: I am on the road there, and by when; I am on the way home; our man
is on the road, and when he is home; he is away on this work, and by when we should hear; or only by when we should hear. For a
journey the date is the game's own estimate. Otherwise it is the last day of the wait (`GetVarTimeRemaining`).

Appeals from other communities have a text of their own and are unchanged. So are a child's lessons after the first scene, which
are the base game's.

## How far it is

The game gives no travel time before a journey starts, so `KehillahContractRoad` puts the straight distance on the map into words:
a few weeks, a few months, about half a year, most of a year, a year or more. That is one way, for a leader. Limits are in
`kehillah_ct_road_step_1` to `_4`. A leader makes 5 map units a day on land and 7 at sea. Worms to Dorohychyn is 761 units, so
about five months.

The spec said "a few days, some weeks, months". The real roads turned out to be far longer than that.

## Fetching goods from far away

| Event | What |
|---|---|
| `.0115` | As before, and now says how long the road is and offers "I will go there myself" |
| `.0260`, `.0261` | The one we send sets out, and is followed until he is home |
| `.0262` | After the second scene, waits until he is home; then the lord settles up |
| `.0263`, `.0264` | The leader sets out, and arrives |
| `.0265` | The market. Two choices, one on his Stewardship. The lord thinks 10 better of him either way |

- **Whoever we send makes a real journey,** there and back, with `kehillah_ct_light_modifier` (85 more travel speed, which should
  make him about twice as fast as a leader). Without it, silk would take a courtier a year and a half.
- **Good news comes home with him. Bad news is written from the far end,** when half his journey is behind him.
- **If the game doesn't let him travel,** `.0261` notices after two days, writes a line to `debug.log`, and he is away for a time
  that fits the distance (`kehillah_ct_road_wait_effect`). Writing to a community near the source takes the same time.
- The leader's journey uses the Envoy's variable, cancel and turn-back rules. Closing the planner brings `.0115` back.
- Work already accepted in a save goes on: an old trip still ends in `.0116` on the day it was given.

## To check in game

`event kehillah_work_debug.12`, then `.59`, posts an offer of furs, amber or incense. `.62` logs who is on the road.

1. **The offer:** the place is a link, and one line says how long the road is.
2. **Accepted:** the window says "We should hear more by" and a date.
3. **"I will go there myself":** the planner opens. Close it: the question comes back a day later.
4. **On the road:** the window says where you are going and by when. Then the market scene, the way home, and payment within days.
5. **Send someone instead:** he is seen on the map, and the window says when he will be home. `debug.log` has no "no journey on the
   map".
6. **Any other contract:** the last choice is followed by the lord's answer within three days.
