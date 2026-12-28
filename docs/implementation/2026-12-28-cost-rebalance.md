**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played, unit tests not run.** Approved by Daniel. Prestige and piety prices raised for a seat, a dispute over a seat, deeper study and writing a book. Builds Part 2, sections 2.1 to 2.3, of [the audit](../iteration/2026-12-28-audit-opinions-costs-decisions.md).

# Cost rebalance

## Before and after

| What | Before | After | Values |
|---|---|---|---|
| Stand for a seat | 100 prestige, plus 10 for each community ranked below it; half if invited | 250, the rest unchanged | `kehillah_cand_declare_base_cost_value`, `kehillah_cand_declare_rank_cost_value` |
| Open a dispute over a seat (player) | 150 prestige | 150 / 350 / 750 by the community's rank | `kehillah_dispute_press_cost_low`, `_high`, `_first` |
| Open a dispute (computer) | free | free | |
| Win support with a good name, once in a dispute | did not exist | 75 / 150 / 350 prestige, moves the leaning by 6 | `kehillah_dispute_name_cost_low`, `_high`, `_first`, `kehillah_dispute_name_worth` |
| Open a course of study | 10 piety | 10, for everyone | `kehillah_learn_torah_piety_cost` |
| Study a core text more deeply (player) | nothing more | 0 / 10 / 20 / 30 / 40 more, for the first to the fifth depth | `kehillah_study_depth_piety_cost` |
| Write a book (player) | 75 piety | 250 for the first, 500 for the second, 1000 for each one after | `kehillah_book_piety_cost_first`, `_second`, `_later` |
| Write a book (computer) | 75 | 75 | `kehillah_book_piety_cost_ai` |

## The rank

`kehillah_seat_band_value` reads the place in Standing that already prices standing for a seat (`kehillah_rank_standing` of `kehillah_rank_of`): the lower half or unranked, the upper half, the first ten. In a world of fewer than twenty communities a place among the first ten counts only in the upper half.

## How each works

- **A good name.** Every round's event is full at four options, so this is an option in `kehillah_dispute.0006`, "how it stands", which the alert and the decision open. That event now has four options at most. The claimant must be in the town. The other man, if a player, gets a message. A computer character on either side may do it at the end of a round: 15 in 100, only with twice the price in hand.
- **Study.** The first 10 is taken when the course opens. The rest is taken by the option that chooses a way of reading (`kehillah_study_torah.0002`), or that goes on, tries again or changes way (`kehillah_study_guidance.0001`, `kehillah_learn_torah_journey.0031`). The price is worked out as the window opens. A first reading costs only the 10, and the next book of a running course still opens free. So a deeper course in a running scheme costs 0 to 40, not 10 to 50.
- **Writing.** The count is the two lists his profile in the Ledger already shows (`kehillah_written_works`, `kehillah_written_great_works`), so books finished before this change count. The decision now shows the price; it is still paid when the writing begins.
- **Three typed 10s** for study (the decision's value, the library button's check and its charge) read one value.

## The first year

The history file gives the leader of Worms no prestige or piety. Two old runs show 1,150 piety and 1,200 prestige at the start of 1066 ([soak test](../testing/2026-10-12-balance-soak-test.md)); the start has not been checked since. With that he can pay any single price above. The first thing he cannot pay for is a third book (250 + 500 + 1000 = 1,750 piety) unless he earns more. Nothing here is needed in a first year. David ben Chizkiyahu may be asked 750 to dispute Baghdad if it ranks among the first ten; asking its leader for the keys stays free.

## Not built

Not asked for in the order, though the audit proposes them: Seek Endorsement from 50 to 150 prestige, and half price for a player who writes his own historical work. Opinions, the Bet Din, merged decisions and the five other sinks were left out by order.

## What to test

1. Weigh a seat of low rank: 250 prestige and a little more. Weigh a great one. With too little prestige the option is grey and says why.
2. As a wanderer with a claim, open Dispute the Leadership on communities ranked low, in the upper half and in the first ten: 150, 350, 750.
3. In a dispute, click the alert. "I will remind people who I am" shows its price and a gain; the bar has moved when the window is opened again, and the option is gone. Do it once as the claimant and once as the head.
4. Let the computer play several disputes; look for the message about the other man's good name, and for errors from `kehillah_dispute`.
5. Learn Torah: 10 piety. Study a core text already read: each way shows its price, none at the first depth. Never Mind gives back 10.
6. With little piety, a way studied to a depth is grey and names the piety it needs, and a way not yet studied is open.
7. Finish a deeper course and go on with it: the price shows on the option and is taken once.
8. Write a Sefer shows 250. After a finished book it shows 500, then 1000.
9. Watch that computer authors still write as often as before.
