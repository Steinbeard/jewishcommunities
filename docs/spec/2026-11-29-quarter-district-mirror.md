**Status:** SOURCE BUILT 2026-11-29 (Daniel chose option a, "fixed slots", in chat). Focused checks pass. xTiger adds no finding beyond its known 1.21-token false positives (`trade_good_need`, `monthly_artisan_tax`, `building_slots_for_host_district`, `market_modifier`, district iterators), which the existing district and yeshiva code also trigger. Live test PENDING; see the end. Extends the [Jewish quarter district](2026-11-20-kehillah-quarter-building-tracks.md) §16 and [kashrut](2026-11-23-kashrut.md). It does not change the domicile.

# The Jewish quarter district mirrors the Quarter

## The problem

The host's map shows one Jewish quarter district, and a district holds only a few buildings. The community's domicile has 9 building tracks and about 30 annexes. In 1.21, market demand can only come from buildings: there are modifiers for production and for buy and sell prices, but none for demand (checked 2026-11-29). So the Quarter's demand must sit on district buildings, and they cannot be one per domicile building.

## The solution

1. **The domicile is the only source of truth.** `kehillah_quarter_mirror_sync_effect` reads it and adds, upgrades, downgrades or removes district buildings until the district matches. It stores nothing of its own, so it cannot drift; at worst it is one refresh late. It runs:
   - on the quarterly re-place (`kehillah_quarter_district_place_effect`), which also covers game start and founding;
   - on every finished domicile building (`kehillah_on_domicile_building_completed`).

   Dissolution already removes the whole district. When two communities share a town (authored starts only), every tier follows the highest any of them has, so their syncs never fight over the district.
2. **The district's primary building follows the Synagogue.** `kehillah_jewish_quarter_01`–`05` are renamed by tier: Jewish Quarter, Jews' Street, Jewish Quarter of the Town, Great Jewish Quarter, Jewish Town.
   - It keeps the four needs it already had (comforts, books, wine for Kiddush, cattle for the shochet), with amounts growing 5 → 15.
   - Artisan tax grows 0.25 → 0.55.
   - Every tier gives **6** district building slots (option a): one for the yeshiva and one for each mirrored track. It used to give 1.
3. **Each mirrored track is one district building, tier for tier.**

| District chain | Domicile track | Needs, tier I / II / III | Host gets |
|---|---|---|---|
| `kehillah_qd_market` (Jewish Market Stalls, Kosher Market, Jewish Market Hall) | Market Stalls | salt / + cereals / more of both | artisan tax 0.05–0.15 |
| `kehillah_qd_charity` (Hekdesh, Hekdesh and Hospice, Jewish Hospital) | Hekdesh | cereals / + medicaments / more | county epidemic resistance 5–15 |
| `kehillah_qd_crafts` (Jewish Workshops, Craft Row, Guild Hall) | Workshops | fabrics / + dyes / + base metals | artisan tax 0.1–0.3 |
| `kehillah_qd_bankers` (Moneychangers' Tables, Jewish Bankers' Row, Jewish Exchange) | Bankers' Row | none / precious metals / more | artisan tax 0.1–0.3 |
| `kehillah_qd_funduq` (Factor's House, Funduq, Jewish Trading House) | Funduq | beasts of burden / + comforts / more | artisan tax 0.1–0.3 |

   Every met need adds 0.05 artisan tax, as the primary's needs already did. The **Beit Midrash** keeps its existing mirror, the yeshiva (`kehillah_quarter_yeshiva_01/02`, from the Yeshiva tier up), and is untouched. The **Kahal** and the **Wall** are not mirrored, because neither touches the market.
4. **Annexes have no tiles of their own.**
   - **Demand:** an annex's demand is part of its track's tier table. For example, Hekdesh II asks for medicaments because the hospice comes with it.
   - **Supply:** annex supply already reaches the market. The craft and wine annexes produce through their staffed posts (`kehillah_business_supply_*` province modifiers).
   - **Visibility:** each district building's description names the annexes it stands for. This is **static text**. The live list I proposed is not possible here: the county view draws a description with `BuildingType.GetDescription`, which has no province in context. A live list would need a further override of vanilla's county view, and is deferred.

## Not in this slice

- Positions feeling shortages (a post's bonus depending on its good being supplied).
- Community Affluence reading the new needs: `kehillah_bd_market_supply_prosperity_value` still reads only the primary's four.
- Separate annex supply modifiers beyond the existing post production.
- The live annex list.

## Files

- [scripts/kehillah_quarter_mirror.py](../../scripts/kehillah_quarter_mirror.py) holds the tables and writes the buildings, the sync, the console probes (`kehillah_qm_debug.1`–`.3`) and the loc. [scripts/test_kehillah_quarter_mirror.py](../../scripts/test_kehillah_quarter_mirror.py) holds the source checks.
- Hand edits:
  - the primary's tier I moved out of `kehillah_jewish_quarter_buildings.txt`;
  - the district lists the new chain starts;
  - two hook lines;
  - the district description.

## Live test (the deciding check)

1. Boot Worms 1066 and run `kehillah_qm_debug.1`. The district should hold `kehillah_jewish_quarter_05` (Worms has Sha'ar HaShamayim) and the mirror of each track Worms has. Check the county view for the tiles, names, needs and tooltips, and that there are no raw keys.
2. `kehillah_qm_debug.2` lowers Market Stalls and Hekdesh: the mirrors step down or go. `kehillah_qm_debug.3` raises Market Stalls: the mirror steps up.
3. The two unknowns are whether `replace_building_effect` works on a district's **primary** building, and whether six tiles fit the county view.
4. Dissolve a community: its district goes. Check `error.log` throughout.
