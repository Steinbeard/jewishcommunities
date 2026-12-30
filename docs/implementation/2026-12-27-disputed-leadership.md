**Status:** SOURCE BUILT 2026-12-27, not checked with xTiger and not played. Replaces the design (not the script facts) of [a contest for a seat](../spec/2026-12-26-contest-for-a-seat.md), and the instant handover of [community claims](../spec/2026-11-16-community-claims-and-exilarch-recognition.md).

**2026-12-30:** how a claimant opens it has changed: see [Claim the Leadership](2026-12-30-claim-the-leadership.md).

# Disputing the leadership of a community

Daniel's decisions, 27 December 2026: ordinary succession never involves the ruler; he comes in only when one of the two men goes to him; the head is told and can resist; an ousted head stays with a claim.

## How it runs

About a year. The state is on the community's title; the list of variables heads `common/scripted_effects/kehillah_dispute_effects.txt`.

| Event | What happens |
|---|---|
| Opening | *Dispute the Community's Leadership* (150 prestige), or the yearly look for a computer character |
| .0005 | A player who sits there is told the same day |
| .0006 | How it stands now, for a player on either side who asks. The grave steps are here: to the lord, or giving it up (the claimant) |
| .0007 | To the lord: are you sure? Go, go with a gift, or think better of it |
| .0008 | A player hears that the other side went to the lord |
| .0010, three times | The claimant: three acts, or wait. See below |
| .0020, three times | The head: three acts, or no answer. See below |
| .0030 | The claimant accepts or refuses the money or the post |
| .0040 | The lord seats one of them, or sends them back. Each man may ask once |
| .0060, .0061 | Hidden: the handover (`kehillah_press_community_claim_effect`), or not |
| .0070, .0071 | The claimant has the seat; the head has lost it |
| .0072, .0073 | The claimant has failed; the head has kept it. Messages, not windows |

- **The community's leaning** is `kehillah_dispute_lean_value`. There is no roll at the end: above zero it takes the claimant. Both players see it as a bar under the event text, with every reason on hover.
- **The lord's leaning** is `kehillah_dispute_lord_value`, the second bar, shown only once somebody has gone to him. A computer lord's choice is weighted by it.
- **A man the community did not want**, whether seated or kept by the lord, is a Disputed Leader for ten years: a modifier, his officers' resentment, a major loss of Stability.

## What a round offers

Daniel, 27 December 2026: too many options in one event. A round shows at most four: three acts and one way of doing nothing. Each round has its own order, and the first three acts that can be done are offered (`kehillah_dispute_claimant_acts_effect`, `kehillah_dispute_head_acts_effect`).

| Round | The claimant | The head |
|---|---|---|
| 1 | speak in the synagogue, call on an officer, give to the poor; *a favor owed* | answer in public, rally the officers, send gifts; *visit the officer* |
| 2 | a favor owed, call on another officer, reply to what the head did; *the poor, speak* | offer a post or money, visit the officer, answer in public; *gifts, rally* |
| 3 | speak, reply, a favor owed; *the poor, an officer* | offer, rally, visit the officer; *gifts, answer* |

In italics, what steps in when one of the three cannot be done. A claimant who is too far away has only that to say. The offer is one option: a post if the head can give one, else money, and not again after a refusal.

## Going to the lord is an escalation

Daniel, 27 December 2026. A dispute belongs to the community, and nothing in the opening or the ordinary rounds touches the lord. Going to him costs the community at once, whoever wins (`kehillah_dispute_appeal_effect`):

- a moderate loss of Stability;
- +5 incident danger for five years, a new line in the mod's own danger (`kehillah_danger_value`, read from the timed title variable `kehillah_dispute_before_lord`) and in the Safety view's opposition at court;
- the community leans 10 against the side that went, and the bar names the reason;
- whoever the lord then seats or keeps owes him a favor (vanilla's `favor_hook`, a weak hook). A man set over the community's will is a Disputed Leader as well.

**A player** goes from the decision *The Dispute Over the Seat*, at any time, never from a round. The rounds run on beside it. The community's decision waits for the lord's answer.

**The computer** is asked at the end of each round, and goes only if all of these hold: ambitious, arrogant, deceitful or cynical; neither zealous nor humble; the lord's opinion of him is not negative; the second round or later; the leaning is at least 10 against him. Then the chance is 25 in 100 (`kehillah_dispute_ai_grave_steps_effect`), with a gift if he can pay for it.

## The bars and the alert

- The claimant is at the left end, where the bar fills from; the head is at the right. A mark shows where it stood when the last round ended (`kehillah_dispute_lean_last`). The officers who have taken a side stand below in two groups, with their reasons on hover.
- *Your Seat Is Disputed* and *You Dispute a Seat* are alerts. The game allows only interface effects in a click on an alert, so it cannot fire an event: it opens the decision *The Dispute Over the Seat*, and taking that shows .0006.

## Who the claimant is

The opening for the head (.0005), the claimant's own opening (.0010) and the lord's notice (.0040) say where the claim comes from, what the claimant is known for (.0040: the head too), and which officer prefers whom. `kehillah_dispute_story_effect` works it out.

- **Former leaders are read from the title's own history**, so it works in old saves. Nearest kin first: child, brother or sister, grandchild, other family.
- **Being passed over** is recorded since 2026-12-27 (`kehillah_passed_over_for`, on the man, names who got the seat). Older claims of this kind read "has a claim to the seat".
- **An officer has a side** when his two opinions are 15 or more apart.

## Which computer characters open one

Daniel, 27 December 2026: only the ambitious, the arrogant and the stubborn; a vengeful man only if he led this community before; a wanderer who already set out to press this seat. The content, humble, craven and lazy never do (`kehillah_dispute_driven_trigger`). Traits no longer change the yearly chance: 3 in 100 for a weak claim, 8 for a full one, 18 for a wanderer who set out with a full one, and more where the community is unstable or its officers prefer him. Then ten years' rest.

**Numbers changed 2026-12-28** ([balance pass](2026-12-28-balance-buildings-size-disputes.md), section D): 2 in 100 for a weak claim and 7 for a full one, then multiplied by how the community would lean that day, down to a tenth for a man nobody wants. In the contest the sitting leader starts 8 ahead, not 15, and a claimant's own learning, piety and acts count for more.

## Choices that are not Daniel's

- **Carrier: dated events, not a scheme.** The game's documentation gives a scheme that is not secret full secrecy, so it is never exposed and nothing in it shows the head that it runs. Its odds belong to its owner, it needs a free hostile slot, and no hostile scheme of the base game is open.
- The lord may refuse to rule, and a head he keeps against the community's will pays the same price as a claimant he seats.
- The 100 gold and the two opinion floors of the old claim are gone. The money is spent in the rounds.
- **A player who is put out takes to the road** with a camp, his household and his claim. A resident without a title cannot be played.
- The post offered is Shtadlan or Gabbai, whichever the claimant is better at, and only to a resident.
- A computer's wanderer who set out to win his seat back brings his camp to the town when he opens the dispute.
- The Exilarchate now goes with its seat in the handover, or lapses, as when a leader steps down.

- A winner who led the community before, or lived in it, gets one short scene of coming back (`kehillah_new_seat.0013`) in place of the newcomer's three. His time there is kept on him in the list `kehillah_seats_led`.
- The winner's wife takes the spouse's place on the council, as every leader's wife does, and a court post she held is not kept for her. Nothing was changed there.

## To see in the game

`events/kehillah_dispute_debug_events.txt` opens a dispute (.2) and forces the next round (.3), the decision (.4), the lord (.5), the four endings (.6 to .9), the offer (.10) and a clean slate (.11). `.1` reports.

1. Both bars and their tooltips in .0010, .0020 and .0040, and a clean error.log while they are open.
2. A resident wins: he has the Kehillah government, a Quarter, the residents, officers and chest.
3. A player head loses: he has a camp, his household and his claim, and the game goes on.
4. An unwanted man seated by the lord: the modifier, the opinions, the Stability, the hook. A wanted man seated by him: the hook alone.
5. Baghdad: the Exilarchate after a son of David wins, and after another man does.
6. Twenty years without a player: how often disputes open, and who wins.
7. The bar's row: faces at both ends, the mark after a round (.3 alone does not set it; answer a round), the officers' two groups and the hover on each face.
8. The alert, the decision it opens, and .0006.
9. No round shows more than four options, and the three rounds differ. `.13` goes on to the next round.
10. .0007 and its long tooltips; .0008, by letting the computer go (`.5` as the head, `.12` as the claimant).
