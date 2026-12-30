**Status:** BUILT 2026-12-30 at Daniel's request. xTiger's only new reports are `has_potential_for_trade_good`, a 1.21 trigger it does not know; not played. Needs a restart.
It replaces the wool of [the quarter as a place](2026-12-27-the-quarter-as-a-place.md) and the wool prices of [the merchants' visit](2026-12-30-merchants-visit-the-quarter.md).

# Goods by region, and alerts for errands

## Goods

The trader offers one kind of goods in a visit, beside the letters (`kehillah_visit_pick_ware_effect`). It is likely what the county around him can yield (`has_potential_for_trade_good`), and never what the other community's county can yield. Wool is the common one everywhere else.

| Goods | A camp pays | A company pays | To win or lose |
|---|---|---|---|
| Wool | 40 | half a year's income, at least 100 | 25% |
| Furs, amber, sugar, incense, spices | 60 | 1.5 times that | 37.5% |
| Silk, gems | 100 | 2.5 times that | 50% |

- **The roll at the sale** is unchanged: Stewardship against half the trader's own.
- **The tooltip** of the purchase names what a good and a bad sale will bring. What he paid and what he can win are kept in variables, so it holds.
- **A new kind** needs a line in the pick, in `kehillah_visit_note_ware_effect`, and a name `kvware_kvw_<kind>`.
- **Goods from an older save** are sold as wool: 40 gold, 15 to win or lose.

## Alerts

`common/important_actions/kehillah_visit_errand_actions.txt`. They show what he carries, the community and the last day.

- **On the way:** a click moves the map to the town.
- **In the town:** a click opens the decision to visit it (Visit Local Settlement, or Visit Holding for a merchant).
- **Hidden** during a visit, and while nobody Jewish leads that community.

## When time runs out

After three years `kehillah_visit.0011` ends the errand and tells the player: the letters are worth nothing, or the goods and the gold paid for them are lost. Each errand has a number, so an old event leaves a newer errand alone. Errands taken before this build end without a message, as they did.

## To look at in the game

Restart first. The console events need a save you can throw away.

1. Ask for an errand in the north, and in the Middle East: do the goods differ? Does the tooltip name both prices?
2. `event kehillah_visit_debug.41` gives you furs to carry. Is there an alert with the community and the date, and does a click move the map there?
3. Go to that town: does the alert change, and does a click open the visit?
4. Sell: is the price one of the two that the tooltip named, and is the alert gone?
5. `event kehillah_visit_debug.41`, then `.42`: the message that the furs were never sold, and no alert left.
6. `error.log` has no new lines naming `kehillah_visit`.
