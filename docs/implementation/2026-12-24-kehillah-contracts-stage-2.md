**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what stage 2 of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md) (its section 9)
really does, and where it departs from the spec. Builds on
[stage 1a](2026-12-24-kehillah-contracts-stage-1a.md) and [the appeals](2026-12-24-kehillah-contracts-stage-1b-appeals.md).
Seen in game at Worms, and after an expulsion at Reims: every event of the three new chains, the crossed lord, both
kinds of heir, the unpaid bond, and a favor spent on an expulsion, a new home and a candidacy. A second pass
the same day reviewed all six steps and mended what it found; see [After the review](#after-the-review). Not seen: a
bond sold and handed over.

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

## Who will mind, before you say yes

Daniel, 2026-12-24: "if helping one person will affect your relationship with your local lord or liege that should be clear
as part of the contract offer before you accept." Added and seen in game the
same day ([playtest](../testing/2026-12-24-pillars-and-contracts-playtest.md)).

- **The offer names him:** who he is to us (he rules this land, he holds our town), and whether he is at war with the asker
  or hates him. If several would mind, the one who rules us is named.
- **Under the rewards** the offer shows the chance that he hears of it, the opinion it costs, and any favor he would forget.
- **News of another lord** also shows what it costs if that lord finds out who has been asking.
- **It stays true.** Open offers are looked at again every quarter, so a war that begins or ends changes the text.
- **Only the lord the offer named can blame us.** If the two have made peace, nobody does. Taxes for our overlord and our own
  debts never cross anyone.

## The lord pays

- **From his own gold.** The fee used to appear from nowhere. If he hasn't got half of it, he pays what he has and owes us a favor. If
  he has half or more, he pays that and it is settled. (At first he owed a favor for any shortfall, so one coin too few brought both
  the fee and a favor, and asking for the favor alone was never worth it.) We don't check his purse before he asks.
- **He gets something for it:** prestige for goods, prestige and learning for a translation.
- **A ruler a person plays doesn't send offers by himself.** He is to ask in his own way (ruler-side contracts, next).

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

## After the review

A review of all six steps (pillars 1 to 3, contracts 1a, 1b and 2), then more play at Worms, Granada and Reims.

**When the leader dies with work in hand.** The game doesn't call a contract's `on_invalidated` when its taker dies, so
gold was lost and a man sent away never came home. `kehillah_contract_leader_died` (on death) now returns what the chest
paid, brings him home, and closes the contract. At `on_death` the titles, the chest and the contracts still exist.

**An expulsion, and a town after it.**

- *The chest goes on the carts.* The exiles used to lose all of it; the text promised that only a share is seized. What is
  left goes into the next community's chest (`kehillah_exiles_chest`). 341 gold at Worms became 171 at Reims.
- *The ransom comes from the chest,* not from the leader's own purse, and grows with the chest.
- *An edict withdrawn while the page is open* no longer sends us away, and a favor spent on it comes back.
- *If the promised town is no longer his,* the lord finds another. If he has none, he is asked again every two months for a
  year, and then still owes us.

**Smaller repairs.**

- Gold from an appeal that ends early comes back only up to what our chest paid. If the price falls, so does our part.
- An asker who dies before we answer isn't held against us.
- The learner's book reaches the leader's successor, with words of its own.
- The scholar comes only when he really has a book we lack. Otherwise it's the trader.
- A lord who borrowed from us meanwhile can't be lent to again, and a paid debt can't be recovered.
- What the first page of a job decided is remembered on that job, not on the leader.
- The steward for a toll is never the lord's wife, son or heir. An heir who is the player can't be sent away for good.
- A choice already used up says so. It showed raw code in the expulsion, crisis, decree and trial pages.

**How it stands.** The world ran by itself from September 1066 to February 1074 without an error from these files. Of 61 communities
60 were still there. Middle values: Affluence 628 (361 to 859), Stability 654 (467 to 898), Greatness 466 (290 to 981),
Danger 11 (0 to 88). A run of twenty years then showed Stability climbing without end; see
[After twenty years](2026-12-24-three-pillars-step-1.md#after-twenty-years).

## For whoever builds next

- **Debug events:** `kehillah_work_debug.7` to `.9` post the three new kinds, `.37` to `.39` also take them up, `.40` and
  `.41` are the unpaid and denied bond, `.43` the crossed lord, `.44` and `.45` the two heirs, `.46` gives you the
  overlord's favor.
- **Stage 4, the barons,** is the only stage left. It waits for the engine test the spec names.
