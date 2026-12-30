**Status:** BUILT 2026-12-30 at Daniel's request. xTiger reports nothing on our files; not played. Needs a restart.
**Changed the same day:** wool is now one of eight goods, each with its own price and risk ([goods and alerts](2026-12-30-goods-and-errand-alerts.md)); the wool row and check 3 below are out of date.
It extends [the quarter as a place](2026-12-27-the-quarter-as-a-place.md) and [its later changes](2026-12-27-visit-greetings-and-home-offer.md).

# Jewish merchants visit the quarter

The head of a Jewish trading company (`government_is_merchant`) finds "I should call at the Jewish quarter" in the base game's Visit Holding, where a community led by a Jew has its quarter in that county. It is the same quarter an adventurer sees. Only players: the base game's computer merchants never take that decision.

| In the quarter | For a merchant |
|---|---|
| Greeting, the leader's table, the synagogue, scenes in the market, letters | As for an adventurer |
| Wool | A whole lot: half a year's income (`medium_gold_value`), at least 100 gold. He wins or loses 37.5% of it, the same share as a camp's 15 on 40 |
| Provisions | Not offered: a company has none |
| A household joins | Not offered |
| The seat, a home | Not offered: a merchant's home follows the company's seat |

- **What he paid** is kept in `kehillah_visit_goods_paid` for as long as the wool, because his income changes on the way.
- **Cooldowns:** the table, the synagogue and the market pay once in 90 days, and once a year in each community, as for adventurers. The base game's two-year cooldowns on his other stops are not shared.
- **A town he has used up:** the base game closes Visit Holding when nothing is left in the town. It now stays open where he can visit a quarter.
- **The offer of a home** (`kehillah_home.0001`) waits until he is out of the town.

## Overrides, to compare after each patch

- `events/kehillah_merchant_visit_hub_override.txt`: one event, `gdp_visit_holding_decision_event.1000`, with `id_override_priority`.
- `common/scripted_triggers/kehillah_merchant_visit_override.txt`: `visit_holding_decision_all_options_exhausted_trigger`.

## To look at in the game

As a Jewish merchant in a town with a community, take Visit Holding:

1. The quarter is among the choices, and leaving it leads back to the merchants' town page.
2. The leader's house offers only the table and the way out. The market offers no provisions.
3. Buy wool, take it to the other community, and sell it: is the price about 37.5% above or below what you paid?
4. After "I am done in the quarter" and leaving the town, Visit Holding can be taken again.
5. As an adventurer, the visit is as before, with wool at 40 gold.
6. `error.log` has no new lines naming `kehillah_visit` or `gdp_visit_holding`.
