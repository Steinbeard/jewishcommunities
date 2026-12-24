**Status:** BUILT 2026-12-24 at Daniel's request: "Please also actually implement the Nagid and ruler-side contract
implementations before playtesting, so we can capture whether our first attempt works." A first version, seen in game the
same day as the emir of Granada: all three requests from the asking to the end ([playtest](../testing/2026-12-24-pillars-and-contracts-playtest.md)). The
other side of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md): there the lords ask us; here a ruler we play asks a
community.

# A ruler asks a community for help

**Where:** right-click the leader of a community in your realm, "Ask the Community for Help", or the small round button beside the
community's Charter in the realm view.

| He asks for | Only when | His choice when they come | How it ends |
|---|---|---|---|
| **Gold from their chest** | He is at war or has little gold, and doesn't owe them already | The terms: the usual interest; no interest and a favor owed; keep it as a gift; send it back. If two families wouldn't give, he can ask which | The game's own loan, owed to the community |
| **A physician** | He is ill, or close family at his court is | What the patient drinks: all of it (a roll), something weaker (a surer, smaller cure), or nothing | Two weeks later: pay, owe a favor, keep the man at court, or send him home |
| **A teacher for his child** | A child of 7 to 15 at court who knows no Hebrew | A question at supper: let the child ask (a roll), letters only, or accounts instead | After a year: Hebrew and learning, or stewardship. Pay, owe, keep the man, or send him home |

## Rules

- **It shows whether they will say yes, and why:** opinion, how he treats the Jews, whether the leader is his Nagid, and a favor he still
  owes them.
- **One hold at a time.** The game allows one hook between two people, so a ruler who still owes the community a loan can't also owe it a favor.
  That answer is then greyed out, and says why.
- **One request at a time,** and a year's wait before the same community is asked again.
- **The people are real:** their best physician or scholar comes, and is missed at home. A keeper of the ruler's faith who sits on his council
  has a view of it.
- **The community shapes it.** A richer one can lend more (up to 100, 200 or 300 gold). A careful leader and a united town bring all of it. A
  famous one sends a better teacher.
- **Keeping the gold** costs the leader's opinion, the community's Stability, and the opinion of every other community in the realm.
- **Work well done** goes on the community's record, as work for lords does.
- **If someone it hung on dies,** a message says so and it ends. If the ruler himself dies, the man goes home and the heir is told. It
  always ends within two years.
- **Asking two communities at once:** the first to say yes is the one; the other's answer comes too late, and a message says so.
- **The gold** is never more than the chest holds on the day it is brought.
- **If the community passes to another ruler** meanwhile, nothing comes of it.
- **Not for** Jewish rulers, rulers the computer plays, or communities outside the realm. A computer's lord uses the board instead.

## Open choices

For Daniel, after trying it:

1. **Are three needs enough to start with?** News, goods and translations could follow the same pattern.
2. **Should keeping the gold cost more,** for example tyranny or warmer Danger for the town?
3. **Should a ruler be told** when a community could help, or is the button enough?

## Where it is

- `common/character_interactions/kehillah_ruler_ask_interactions.txt`, `events/kehillah_ruler_ask_events.txt`, and `kehillah_ruler_ask_*` files
  for effects, triggers, values and texts.
- To test, as a ruler with a community in the realm: `kehillah_ask_debug.1` (gold), `.2` (physician), `.3` (teacher). `.4` writes to `debug.log`
  what could be asked for.
