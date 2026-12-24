**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what stage 2 of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md) (its section 9)
really does, and where it departs from the spec. Builds on
[stage 1a](2026-12-24-kehillah-contracts-stage-1a.md) and [the appeals](2026-12-24-kehillah-contracts-stage-1b-appeals.md).
Seen in game at Worms, and after an expulsion at Reims: every event of the three new chains, the crossed lord, both
kinds of heir, the unpaid bond, and a favor spent on an expulsion, a new home and a candidacy. Not seen: a debt won
before the lord's court, a bond sold and handed over, and a ransom for the man arrested for writing to us.

# Kehillah contracts, stage 2: what is built

## Three new kinds of work

| Work | Who asks, and when | First choice | What changes | How it ends |
|---|---|---|---|---|
| His taxes: a town, or a district for two years | The overlord, when he is at war, his land is restless, or the money comes in slowly. Reads Stability, from Settled | To the penny, door to door, or pay the first quarter ourselves | One house has never paid, and it belongs to the lord's own bishop or kinsman. With a district, a second year | Fee or favor; the town remembers who came to the door |
| A post in another community | The head of a community that follows our rulings, studied with us, was settled by us, or knows us as the greater one nearby. It has no judge or an old one, or children and no teacher. Reads Greatness | Which of ours to name, or one of their own | They write again: what became of him, or a doubt about him. In one version they ask for our own Dayyan | They hold closer to our rulings. He really moves there |
| News of a distant realm | An overlord of king's rank or above, about a ruler he does not border or is fighting. Reads Stability, United or better | Send somebody, write to the community there, or ask at the fair | What is true there, from the real ruler, and who wrote it. That man can be arrested for it | Fee or favor; or we warn the other ruler instead |

- **The council's tax task stays.** The contract isn't offered while the council is farming revenues. While we
  collect under it, Danger rises just as it does with the task, and more where the town is angry.
- **For a post we don't name the leader's own heir** if anybody else will do.
- **The man arrested becomes a captive like any other,** so his community's ransom can come to the board as an appeal.

## When lords collide

- **Two patrons.** After work well done, a lord who is at war with the man we served, or is his rival, has a 45% chance
  to hear of it. Say so openly, send a gift, or deny it. A favor he owed us can be lost.
- **An heir.** When a lord we served in the last ten years dies, his favor dies with him. An heir who disliked him starts
  cooler toward us, one who loved him a little warmer.

## An unpaid bond

A loan of the community's chest that is three years old may come to the board as work of our own. Take his goods, take it
before his own lord, sell the bond to another lord, forgive it for a favor, or let it stand. A lord
who refuses to pay, because his clergy call the bond usury, brings the same choice at once.

## New uses of a favor

| Spend it on | Whose favor |
|---|---|
| One more year before an expulsion | Overlord |
| A town to go to after one | A lord elsewhere |
| A word for another community in danger | The lord it lives under |
| Backing when you stand for a seat. The board resents a lord's pressure | A lord or a community |

## Fixes to earlier steps, made here

- **Visitors are spread over the year.** Guests, emissaries and callers at the door all came on the same January day.
- **The Torah learner at the door** moves in through a hidden event. Hovering over the option recounted the whole
  household many times a second.
- **News of appeals** elsewhere comes only from neighbors.
- **Towns are called by their own names** in all contract texts, and ten long options were cut to fit.

## Departures from the spec

- **The unpaid bond is work we set ourselves,** on the same board. It has no lord who pays.
- **Refuge after an expulsion** comes from any lord who owes a favor and has room, not only the great ruler.
- **The informer at home** (spec section 5) waits for the redesign's section 4.11.

## For whoever builds next

- **Debug events:** `kehillah_work_debug.7` to `.9` post the three new kinds, `.37` to `.39` also take them up, `.40` and
  `.41` are the unpaid and denied bond, `.43` the crossed lord, `.44` and `.45` the two heirs, `.46` gives you the
  overlord's favor.
- **Stage 4, the barons,** is the only stage left. It waits for the engine test the spec names.
