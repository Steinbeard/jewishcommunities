**Status:** SUPERSEDED 2026-12-24 by [Kehillah contracts](2026-12-24-kehillah-contracts.md); the prototype stays in the game.
Was: PROPOSAL with a working prototype, 2026-12-21. The prototype is reached only by debug event
and is for Daniel's evaluation; nothing here is approved as a feature. Follows the
[paper playthroughs](../iteration/2026-12-20-paper-playthroughs.md). Builds on
[v8 task contracts](v8-task-contracts.md) and [v11 event chains](v11-task-contract-event-chains.md).

# Contracts that end in a favour owed

## The prototype

Three short chains, one for each leader of the paper playthroughs. Run on a Kehillah's leader:

| Event | Chain | Who may come to owe you |
|---|---|---|
| `kehillah_favour_debug.1` | The Scholar: two questions on one page | another community's leader |
| `kehillah_favour_debug.2` | The Courtier: the lord sends for a physician | your liege, or your county's lord |
| `kehillah_favour_debug.3` | The Merchant: a boat of dye | another community's leader |

Each is a real contract with three events over about seven weeks. The first two each offer three
answers; doing the patron good twice earns the last scene, where he is in your debt. There the player
chooses between a favor, which is a vanilla hook on the patron, and a second use for the same goodwill:
an abandoned wife provided for, the lord's men at the gate, or the money back now.

## Can the present contract system carry it?

From reading the source, yes. The live check is in the
[playtest log](../testing/2026-12-21-live-playtest-log.md).

- `accept_task_contract` hands over to an event chain, as the translation contract does, and the
  last event closes it with one of three rewards.
- A hook needs no new system. The player already knows what it is and where to spend it.
- The employer can be another Kehillah's leader. The older contract types refuse that in their own
  conditions; it is not a limit of the game.
- Every person is a living courtier of one of the two households. If there is nobody to cast, the
  chain does not start.

## What was learned

1. **Casting is the hard part, as the paper predicted.** Each chain needs two or three people with a
   part to play. Rulers with small courts cannot supply them. A shipped version should cast from the
   people who already matter to the player: litigants, debtors, board members.
2. **The best choice is the last one.** "Hold the favor, or use it now for someone else" is the paper's
   "one favor, two uses". The middle steps are mostly ways to reach it.
3. **Bending a ruling needs no morality meter.** In the Scholar's chain the man you oblige owes you a
   favor himself, while the patron does not come closer. The cost is the other road.
4. **The good act must stay unpaid.** Answering the abandoned wife brings her gratitude and nothing
   else. Its tooltip shows no promise, and it should stay that way.
5. **Spending is thinner than earning.** The mod spends hooks in only a few places. More ways to earn
   them would soon leave the player holding favors with nowhere to use them.

## Recommendation

Build the spending side first: a board member's vote, an endorsement, shelter after an attack. Then
bring these chains in as rare offers, at most one open at a time, cast from people the player has met.

## Open for Daniel

1. In each chain, were there two options you wanted?
2. Should the patron's favor be a hook, or something softer that he may refuse?
3. Should contracts like these come by letter, or only from people you have dealt with?

## Seen in the game, 2026-12-21

All three chains were played to an ending. Limits of the prototype: a leader can hold one chain at a time,
and the debug cast takes any patron, so the Merchant's Rhine boat may be asked for by a leader in Spain. A
real version should choose a patron nearby.
