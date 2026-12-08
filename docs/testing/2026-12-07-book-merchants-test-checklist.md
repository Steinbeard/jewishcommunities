# Book merchants, slice 1: live test checklist

**Status: UNRUN — 2026-12-07; treasury steps 9a-9d added the same day.** Source-built and xTiger-clean (no report on any new file). Spec:
[2026-12-07-book-merchants.md](../spec/2026-12-07-book-merchants.md), sections 2–7 and the build
addendum. Record the results here when run.

Setup: a debug game at `bm_1066_kehillah_worms`, playing the Kehillah of Worms. Before you start,
note the `kehillah`-tagged lines already in `error.log`.

## Player visit

1. `event kehillah_book_merchant_debug.1`. **Expect:** "A Dealer in Books" opens, with Isaac and a
   travelling dealer as portraits, the travelling-dealer opening text, and three named books listed.
2. Hover each Buy option. **Expect:** one line each for rarity, condition and the dealer, plus
   "In demand" or "From afar" where they apply. The cost line shows gold, plus "The money goes to
   [dealer]" and "The copy joins our Beit Midrash at once". There are no numbers in the factor lines.
3. `event kehillah_book_merchant_debug.3`, then read `debug.log`. **Expect:** each slot's price,
   multiplier, rarity (0–3) and condition (0–2), and Seek a copy's price for comparison. Check that
   a Common Sound copy is cheaper than Seek a copy and a Scarce one dearer.
4. Hover Haggle. **Expect:** vanilla's duel tooltip with a chance for each of the three outcomes.
   Pick it. **Expect:** a toast (Success, A Fair Price or Failure), then the event reopens with
   Haggle gone. Run `.3` again: the prices moved down (good), not at all (fair) or up (poor).
5. Buy one book. **Expect:** the gold leaves Isaac and the dealer's gold rises by the same amount.
   The event reopens with "lays out what is left", and the bought book is gone from the list.
6. Open the Beit Midrash. **Expect:** the book is on the shelf at the condition its tooltip named,
   with years left. If a Seek a copy order was pending, it is still pending.
7. Buy the rest, or choose "That will be all". **Expect:** the event closes. Run `.1` again with too
   little gold. **Expect:** the Buy options are shown greyed out, not hidden.
8. `event kehillah_book_merchant_debug.2`. **Expect:** a non-Jewish house's opening text if one is
   in range; otherwise the log says there is none and a Jewish house or a travelling dealer comes.
9. In an 867 start, `.1`. **Expect:** the Radhanite opening text.

## Paying from the communal chest (added 2026-12-07)

9a. With a fresh visit open, note Isaac's gold and the Treasury. Buy a book. **Expect:** the
    Treasury falls by the price, Isaac's own gold is unchanged, and the dealer's gold rises.
9b. Choose "I will pay for these myself" (shown only for a Kehillah with a Treasury). **Expect:**
    the event reopens with "Let the communal chest pay" in its place. Buy a book. **Expect:**
    Isaac's gold falls, the Treasury is unchanged, and Isaac gains a little Piety.
9c. Spend the Treasury down below a book's price. **Expect:** that Buy option is greyed out under
    the communal chest, and available again under the own-purse toggle if Isaac's gold covers it.
9d. Seek a copy: buy a surplus manuscript. **Expect:** the Treasury pays, not Isaac's gold, and
    the source community's Treasury (or gold, for a holder without one) receives its share.

## Yearly roll and AI

10. `event kehillah_book_merchant_debug.4`. **Expect:** the log shows the visit chance, with the
    reputation bonus capped at 40.
11. `event kehillah_book_merchant_debug.5`. **Expect:** every AI library logs `works_before` and
    `works_after`. Some go up by one, never by more. No event pops up for the player.
12. Run for 10 years at speed 5, then check `error.log` for lines naming `kehillah_book_merchant`
    or `kehillah_bm_`. **Expect:** none. Somewhere in those years the player should get a visit
    (yearly chance 10–40%, at most one every two years).
13. After the UI steps, check `error.log` for a tooltip flood (repeated loc or datafunction errors
    from the options).

## Known gaps (not bugs)

- The stock is not yet weighted toward books held near the dealer's home.
- AI purchases send no ledger news.
- The book card does not yet record which dealer a copy was bought from.
