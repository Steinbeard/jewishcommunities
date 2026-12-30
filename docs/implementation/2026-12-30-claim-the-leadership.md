**Status: BUILT 2026-12-30, approved by Daniel. No new xTiger reports, not played; needs a restart.** Replaces the opening of [a disputed leadership](2026-12-27-disputed-leadership.md) and "Ask for the Community" in [the Exilarch's return](2026-12-28-exilarchs-return.md), section 3.

# Claim the Leadership: one window, and a reminder

Two interactions, Ask for the Community (sons of David only) and Dispute the Leadership, are now one: **Claim the Leadership**. It keeps the key `kehillah_press_community_claim_interaction`; `kehillah_return_ask_keys_interaction` is gone.

## The three choices

| Choice | Cost | What follows |
|---|---|---|
| Ask him to step down | none | Yes: the seat is handed over (`kehillah_return.0030`). No: `kehillah_dispute.0009` |
| Ask, and offer a post | none | The same, with a better chance; not offered to a player |
| Dispute it at once | 150, 350 or 750 prestige, by the community's rank | The dispute of about a year, without his consent |

After a refusal, `kehillah_dispute.0009` offers the dispute at the same price, waiting, or giving up the claim (piety, and his gratitude). Giving it up is not offered to a son of David at an old seat of the Exilarchs, because his whole return depends on that claim.

- **Who may ask:** every adventurer with a claim, in the town. Without the Exilarch's return behind him he starts 30 lower; having led the community before gives 15; a sitting Exilarch is 60 harder to move.
- **Asking again:** after two years (`kehillah_seats_asked`, a list on the claimant). A cooldown on the interaction would have blocked the dispute too.
- **Asking first has a price:** the leader thinks less of the claimant. He may write to the ruler against a son of David who waits, or who disputes the seat.
- **After a lost dispute:** asking is still possible, a new dispute is not for ten years.
- The computer opens its disputes as before (`kehillah_dispute_on_actions.txt`).

## The reminders

`common/important_actions/kehillah_seat_claim_actions.txt`. Low priority; several communities share one icon.

- **You Can Claim a Community:** in the town. A click opens the window above.
- **You Have a Claim on a Community:** elsewhere. A click opens the leader's own window.

Neither shows during a dispute, at war, in prison, or for two years after that leader refused.

## To see in the game

1. The window opens with "Ask" chosen. Choosing another option replaces it, and the price appears only for the dispute.
2. The consent line reads sensibly for each choice, above all that "does not need his consent" shows only for the dispute.
3. A yes hands over the seat; a no brings *Refuses* within a few days, with the prestige taken only when the dispute is chosen.
4. After "I will say no more about it for now", the window offers only the dispute.
5. A claimant who is not a son of David can ask, and his chance looks right.
6. The reminder in the town and the one away from it: the text, the click, and two claims at once.
7. `error.log` has nothing about `kehillah_claim_reminder` after a few minutes.
