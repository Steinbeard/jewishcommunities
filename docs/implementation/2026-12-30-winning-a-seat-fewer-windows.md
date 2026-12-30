**Status: BUILT 2026-12-30 at Daniel's request ("We can definitely condense them and keep the writing solid"). Not played.** Changes what a new leader reads after [a disputed leadership](2026-12-27-disputed-leadership.md) or after the old leader steps down ([the Exilarch's return](2026-12-28-exilarchs-return.md)).

# Winning a seat: two windows, not seven

Daniel took Baghdad as David in December 1069: he asked Ezra for the seat and Ezra gave it. About ten windows and messages followed. Several systems each announced the same change.

| Before | Now |
|---|---|
| `kehillah_dispute.0070` The Seat Is Mine, day 1 | Stays, and takes in the officers, the accounts and the choice about the officer who objects |
| `kehillah_succession_notice.0001`, a message: A New Leader Takes Office | Not sent; the Stability is shown in .0070 |
| `kehillah_candidacy.0020` Called to the Community, if he had also stood for the seat | Not sent |
| `kehillah_new_seat.0010` Arriving, day 3 (twice possible, see below) | Not sent: he is there already |
| `kehillah_new_seat.0011` The Officers I Inherit | Part of .0070 |
| `kehillah_new_seat.0012` My First Shabbat Here | Stays, on the seventh day |
| `kehillah_david_story.0003` My Father's Place, within the month | Part of the first Shabbat, with its choice to go on to the Exilarchate |

A promised post is still reported by a short message on the fifth day.

## Who still gets the old order

- A claimant who wins while away, or in a community with fewer than two officers: .0070 is short, and the arrival follows when he comes.
- A leader who comes from elsewhere after a death, an election or an invitation: arrival, officers, Shabbat, as before.
- A man who led or lived there before gets no first Shabbat: its text is a newcomer's. For David the monthly story check then brings .0003.

## How

- `kehillah_seat_told`, on the winner for 30 days: .0070 tells it, so the message and .0020 keep quiet.
- `kehillah_new_seat_met`, on him for 30 days: he has met the officers. `kehillah_cand_take_seat_effect` runs two days later for a claimant who had also stood for the seat, and used to start the arrival a second time.
- The story check waits for both, then sends .0003 if the first Shabbat never came.

## To see in the game

1. David is given Baghdad: .0070 with the officers, then the Shabbat with his father's office, and nothing else about the seat.
2. The same after standing for the seat first.
3. The length of .0070 after a ruling by the lord, its longest form.
4. The choice about the father's office opens *The Empty Office*.
5. A leader called from elsewhere still gets his three scenes.
