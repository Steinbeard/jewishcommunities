**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what stage 1a of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md) (its section 9)
really does, and where it departs from the spec. Seen in game at Worms in a test copy: the pins, the offers, every event
of the six chains, both kinds of ending, offers that lapse, and the three new uses of a favor. Not seen: the great ruler
from far away, and a leader outside Christian Europe.

# Kehillah contracts, stage 1a: what is built

## The board

- **Offers are pins on the map** at the seat of whoever asks, with a message and the notice "Work Is Waiting". Three
  places, two accepted at once, a 40% chance each quarter, players only, as the spec has it. The first draw of a game
  always brings an offer, so a new player meets the board early.
- **Who asks** is `kehillah_ct_gather_cast_effect`: the overlord, the county's lord, up to two neighbors (kept as
  counties, so a successor takes over his father's place) and, on the top rung only, one great ruler far away.
- **Why he asks is true:** an empty chest, a war, an illness, a wedding, a rival. Nobody with a need, no offer.
- **The rung** is read from one pillar for each type. The rung sets the sum or fee, the difficulty of the rolls (9, 12
  or 15) and which reasons can come. A lower rung can always come too.
- **Your style's types weigh three times as much.** The same lord does not ask for the same thing twice in five years.
- **An offer waits a year.** Letting it lapse costs a little of his opinion, unless he is dead or no longer needs it.

## The six kinds of work

| Work | First choice | What changes | How it ends |
|---|---|---|---|
| A loan | What does he already owe? | You know, or don't, what he can pledge | Interest; a pledge; no interest and a favor; half; nothing |
| Rare goods | Pay, buy on credit, or pass off our own | The cart falls in the ford, another lord bids more, or his steward looks closely | Fee or favor |
| A translation: a letter | The man it accuses is at your back door with a purse | What you read aloud | Fee or favor |
| A translation: science | Where to find a copy | Who keeps the fair copy | Fee, favor, or the book |
| A translation: our Scripture | What to write at the disputed verse | Your own scholar objects | Fee or favor |
| Hebrew lessons | How to begin | The pupil asks why you are not a Christian, or a Muslim | Fee or favor; the pupil keeps the language |
| A person for the court | Your best, your second, or a hired man | The sick man is no better, or the lord offers him a house | Fee or favor; he may stay there for good |
| News of another lord | Whom to ask | What you learn is read from the real man | Fee or favor; being found out |

Everything ends in `kehillah_work.0900`, except a loan, which ends when the terms are settled. How well he is served is one
number on the contract: two or more earns the fee **or** a favor, one earns part of the fee, less earns nothing.

## Favors

- **A favor is vanilla's hook.** A lord who already owes one can't be asked for a second, and a loan does not wipe out a
  favor he owes.
- **New uses:** he drops a Demand; he answers for you when you are accused; a neighbor takes the quarter in when a mob
  comes. A loan's hook works for these too.

## Departures from the spec

- **A loan's plain terms give a hook to use once,** as question 2 recommends. A pledge gives the stronger hook, but
  only when you found out what he has left to pledge.
- **Where Stability is Divided or worse,** the objection comes after you accept work that reads Stability, as the first
  event of the chain. You can still give the work up then.
- **The three everyday events the board replaces are out of the pool** (A Due at the Gate, The Count of the Households,
  The Physician Is Sent For). The yearly offer event, the old tutor and translation events and the old way of paying loans
  from the leader's own purse are removed.
- **William's royal loan** (the Norman story) is now posted on the same board.

## Hebrew lessons for a grown pupil

2026-12-25, after Daniel saw a zealous count who hates Jews ask a child's question. Children keep the old text.

- **A Cold or zealous Christian or Muslim ruler learns Hebrew to argue with us** (`kehillah_ct_learns_to_argue_trigger`). The offer
  says so. In the second lesson he argues from "Let us make man" (Genesis 1) or "a prophet from among their brothers"
  (Deuteronomy 18). You answer on Learning, stay out of it, or let him win for a little piety.
- **Any other adult** asks the old question as a grown man, with the old options. That includes Cold and zealous rulers of other
  faiths, who don't share our scripture; their offer is the ordinary one.
- **The first lesson** begins with a verse an adult knows, not a story.
- **Hostile rulers still never ask.** Pay, favors and the better outlook afterwards are unchanged.

## For whoever builds next

- **The chains are generated.** The texts and events were written from two scripts that are not in the repository; edit
  the files directly from now on.
- **People travel as variables on the contract,** because accepting one starts a new chain without saved scopes.
- **`kehillah_ct_over`** is set when a contract ends in any way. A chain checks it, so no event follows a dead contract.
- **Vanilla's word for a contract's rank** (`GetTaskContractTierName`) has no entry for our government, so it is
  overridden with one line added.
- **Testing:** `event kehillah_work_debug.1` to `.6` post an offer of each kind, `.11` to `.13` set the rung, `.30` takes up
  every offer, `.21` writes the board to debug.log. `kehillah_ct_debug_scopes_effect` with a contract type, then
  `trigger_event = kehillah_work.<n>`, shows any one event.
