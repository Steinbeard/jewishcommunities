**Status:** SOURCE BUILT 2026-12-27, not checked with xTiger and not played. Replaces the design (not the script facts) of [a contest for a seat](../spec/2026-12-26-contest-for-a-seat.md), and the instant handover of [community claims](../spec/2026-11-16-community-claims-and-exilarch-recognition.md).

# Disputing the leadership of a community

Daniel's decisions, 27 December 2026: ordinary succession never involves the ruler; he comes in only when one of the two men goes to him; the head is told and can resist; an ousted head stays with a claim.

## How it runs

About a year. The state is on the community's title; the list of variables heads `common/scripted_effects/kehillah_dispute_effects.txt`.

| Event | What happens |
|---|---|
| Opening | *Dispute the Community's Leadership* (150 prestige), or the yearly look for a computer character |
| .0005 | A player who sits there is told the same day |
| .0010, three times | The claimant speaks, wins an officer, gives to the poor, calls in a favor, goes to the lord, waits or gives up |
| .0020, three times | The head rallies his officers, answers in public, sends gifts, offers money or a post, goes to the lord, or is silent |
| .0030 | The claimant accepts or refuses the money or the post |
| .0040 | The lord seats one of them, or sends them back. Each man may ask once |
| .0060, .0061 | Hidden: the handover (`kehillah_press_community_claim_effect`), or not |
| .0070 to .0073 | What each man reads at the end |

- **The community's leaning** is `kehillah_dispute_lean_value`. There is no roll at the end: above zero it takes the claimant. Both players see it as a bar under the event text, with every reason on hover.
- **The lord's leaning** is `kehillah_dispute_lord_value`, the second bar. A computer lord's choice is weighted by it.
- **A man the community did not want**, whether seated or kept by the lord, is a Disputed Leader for ten years: a modifier, his officers' resentment, a major loss of Stability, a favor owed to the lord.

## Who the claimant is

The opening for the head (.0005), the claimant's own opening (.0010) and the lord's notice (.0040) say where the claim comes from, what the claimant is known for (.0040: the head too), and which officer prefers whom. `kehillah_dispute_story_effect` works it out.

- **Former leaders are read from the title's own history**, so it works in old saves. Nearest kin first: child, brother or sister, grandchild, other family.
- **Being passed over** is recorded since 2026-12-27 (`kehillah_passed_over_for`, on the man, names who got the seat). Older claims of this kind read "has a claim to the seat".
- **An officer has a side** when his two opinions are 15 or more apart.

## Which computer characters open one

Daniel, 27 December 2026: only the ambitious, the arrogant and the stubborn; a vengeful man only if he led this community before; a wanderer who already set out to press this seat. The content, humble, craven and lazy never do (`kehillah_dispute_driven_trigger`). Traits no longer change the yearly chance: 3 in 100 for a weak claim, 8 for a full one, 18 for a wanderer who set out with a full one, and more where the community is unstable or its officers prefer him. Then ten years' rest.

## Choices that are not Daniel's

- **Carrier: dated events, not a scheme.** The game's documentation gives a scheme that is not secret full secrecy, so it is never exposed and nothing in it shows the head that it runs. Its odds belong to its owner, it needs a free hostile slot, and no hostile scheme of the base game is open.
- The lord may refuse to rule, and a head he keeps against the community's will pays the same price as a claimant he seats.
- The 100 gold and the two opinion floors of the old claim are gone. The money is spent in the rounds.
- **A player who is put out takes to the road** with a camp, his household and his claim. A resident without a title cannot be played.
- The post offered is Shtadlan or Gabbai, whichever the claimant is better at, and only to a resident.
- A computer's wanderer who set out to win his seat back brings his camp to the town when he opens the dispute.
- The Exilarchate now goes with its seat in the handover, or lapses, as when a leader steps down.

## To see in the game

`events/kehillah_dispute_debug_events.txt` opens a dispute (.2) and forces the next round (.3), the decision (.4), the lord (.5), the four endings (.6 to .9), the offer (.10) and a clean slate (.11). `.1` reports.

1. Both bars and their tooltips in .0010, .0020 and .0040, and a clean error.log while they are open.
2. A resident wins: he has the Kehillah government, a Quarter, the residents, officers and chest.
3. A player head loses: he has a camp, his household and his claim, and the game goes on.
4. An unwanted man seated by the lord: the modifier, the opinions, the Stability, the hook.
5. Baghdad: the Exilarchate after a son of David wins, and after another man does.
6. Twenty years without a player: how often disputes open, and who wins.
