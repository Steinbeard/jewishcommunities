**Status:** BUILT AND LIVE-TESTED 2026-11-29. Daniel chose option a, "fixed slots", in chat. Four Sonnet rounds on fresh Worms 1066 games; the core passes ([live results](#live-test-2026-11-29), [screenshots](../testing/screenshots/2026-11-29-quarter-mirror/)). Nine focused checks pass. xTiger adds only its known 1.21-token false positives (`trade_good_need`, `monthly_artisan_tax`, `building_slots_for_host_district`, `market_modifier`, district iterators), which the existing district and yeshiva code also trigger. Extends the [Jewish quarter district](2026-11-20-kehillah-quarter-building-tracks.md) §16 and [kashrut](2026-11-23-kashrut.md). It does not change the domicile.

# The Jewish quarter district mirrors the Quarter

## The problem

The host's map shows one Jewish quarter district, and a district holds only a few buildings. The community's domicile has 9 building tracks and about 30 annexes. In 1.21, market demand can only come from buildings: there are modifiers for production and for buy and sell prices, but none for demand. So the Quarter's demand must sit on district buildings, and they cannot be one per domicile building.

## The solution as built

1. **The domicile is the only source of truth.** `kehillah_quarter_mirror_sync_effect` reads it and adds or removes district buildings until the district matches. It stores nothing of its own, so it cannot drift; at worst it is one refresh late. It runs:
   - on the quarterly re-place (`kehillah_quarter_district_place_effect`), which also covers game start and founding;
   - on every finished domicile building.

   Dissolution already removes the whole district. When two communities share a town (authored starts only), every tier follows the highest any of them has.
2. **The district's primary building is fixed.** "Jewish Lane", `kehillah_jewish_quarter_01`, keeps its four needs (comforts, books, wine for Kiddush, cattle for the shochet), the salt price and its tax. It gives **7** district building slots: one for the yeshiva and one for each mirrored track. The sync never touches it.
3. **Each mirrored track is one district chain, tier for tier.**

| District chain | Domicile track | Needs | Host gets |
|---|---|---|---|
| `kehillah_qd_synagogue` (Prayer House … Sha'ar HaShamayim) | Synagogue I–V | none at I, then comforts, wine and books, growing; cattle at V | artisan tax 0.05–0.3 |
| `kehillah_qd_market` (Jewish Market Stalls, Kosher Market, Jewish Market Hall) | Market Stalls | salt / + cereals / more of both | artisan tax 0.05–0.15 |
| `kehillah_qd_charity` (Hekdesh, Hekdesh and Hospice, Jewish Hospital) | Hekdesh | cereals / + medicaments / more | county epidemic resistance 5–15 |
| `kehillah_qd_crafts` (Jewish Workshops, Craft Row, Guild Hall) | Workshops | fabrics / + dyes / + base metals | artisan tax 0.1–0.3 |
| `kehillah_qd_bankers` (Moneychangers' Tables, Jewish Bankers' Row, Jewish Exchange) | Bankers' Row | none / precious metals / more | artisan tax 0.1–0.3 |
| `kehillah_qd_funduq` (Factor's House, Funduq, Jewish Trading House) | Funduq | beasts of burden / + comforts / more | artisan tax 0.1–0.3 |

   Every met need adds 0.05 artisan tax, as the primary's needs already did. The **Beit Midrash** keeps its existing yeshiva mirror. The **Kahal** and the **Wall** are not mirrored, because neither touches the market.
4. **Annexes have no tiles of their own.**
   - **Demand:** an annex's demand is part of its track's tiers.
   - **Supply:** annex supply already reaches the market through staffed posts (`kehillah_business_supply_*`).
   - **Visibility:** each mirror building's description names its annexes as **static text**. The county view draws `BuildingType.GetDescription`, which has no province in context, so a live list there would need a further override of vanilla's county view. It is deferred.

## What the live test proved (rules for district script)

- **Gate the primary on a flag and set it around `add_regular_district`.** Without the flag the district is laid out with no primary and no slots, and every later add fails with "cannot be constructed in district".
- **Never use `replace_building_effect` on district buildings.** It refused every tier change, "cannot replace" for tracks and "cannot be constructed" for the primary. On the primary it also **destroyed the building**. This is why the primary has no tiers and the synagogue became a chain of its own. The version I first proposed had five tiers on the primary.
- **Upgrade with `add_building` of the next tier** over the current one, as the Great Yeshiva upgrade does. The sync climbs several tiers in one pass (Synagogue I→V at boot).
- **Downgrade with `remove_building`, then climb again.**
- **Name district buildings with the bare key** (`kehillah_qd_x:0`). The district panel heading reads it, not `building_x`.

## Live test, 2026-11-29

- **Rounds 1 and 2: FAIL, then diagnosed.** Round 1 found an empty district. Round 2 traced it to the missing flag, then to `replace_building_effect`, as above.
- **Round 3: PASS.**
  - At boot, Worms holds Jewish Lane, Sha'ar HaShamayim, Kosher Market, Hekdesh, Workshops and Moneychangers' Tables, and no Funduq (Worms has none).
  - Raising Market Stalls stepped the mirror to Market Hall. Lowering it stepped back to the Kosher Market, and lowering the Hekdesh removed its mirror.
  - A second re-place left everything stable.
  - **0** mirror errors in `error.log`, and all seven tiles fit.
  - Found: raw-key headings.
- **Round 4: PASS.**
  - The headings read Sha'ar HaShamayim, Kosher Market and Jewish Lane.
  - The Upgrade button is disabled for the Jewish player, with "Only the Holder of this Holding or their Liege…" and "The community keeps its Market at this level" in red.
  - No errors after hovering.
- **Untested:**
  - the Funduq mirror;
  - two communities sharing a town;
  - a host player, who would see the Upgrade button enabled once the domicile already has that tier;
  - an actual in-game quarter rollover (a re-place call stood in for it).

## Known minor issues

- The primary's tile tooltip reads "Jewish Lane (Jewish Lane)": the building's name, then its type's. It is the same pattern as before the rename.
- The district tile order follows the order buildings were added.

## Not in this slice

- Positions feeling shortages (a post's bonus depending on its good being supplied).
- Community Affluence reading the new needs: `kehillah_bd_market_supply_prosperity_value` still reads only the primary's four.
- Separate annex supply modifiers.
- The live annex list.

## Files

- [scripts/kehillah_quarter_mirror.py](../../scripts/kehillah_quarter_mirror.py) holds the tables and writes the buildings, the sync, the console probes (`kehillah_qm_debug.1` report, `.2` lower, `.3` raise) and the loc. [scripts/test_kehillah_quarter_mirror.py](../../scripts/test_kehillah_quarter_mirror.py) holds the source checks.
- Hand edits:
  - the primary moved out of `kehillah_jewish_quarter_buildings.txt`;
  - the district lists the new chain starts;
  - the flag around `add_regular_district`;
  - the two sync hooks;
  - the district description;
  - the primary renamed "Jewish Lane".

## Addendum, 2026-11-29 evening: the Synagogue is the primary (Daniel)

Daniel suggested that the district's top-level building should be the Synagogue. **This supersedes §2 and the synagogue row of §3 above.**

**Why it now works.** Daniel tested `upgrade_building_effect` on the primary live, using a test-only tier II, and it raised the primary in place (Artisan Tax 0.25 → 0.30, slots kept). So the primary chain is back:
- `kehillah_jewish_quarter_01`–`05` are the Synagogue: Prayer House, Prayer Hall, Communal Synagogue, Great Synagogue, Sha'ar HaShamayim. Tier I keeps the original four needs, and the higher tiers buy more. The key `_01` is kept so existing saves stay valid.
- The sync uses `downgrade_building_effect` to step down, then `upgrade_building_effect` to step up.
- The separate `kehillah_qd_synagogue` chain is retired. It stays defined but inert (`always = no`), so a save that holds one still loads, and the sync removes it.
- Slots drop to **6**: the yeshiva plus five tracks.

**Safety net.** If the district ever has no primary (laid out empty, or a failed tier change), the sync removes the district and lays it out again once. That path was live-proven in round 2. The sync then climbs back and re-places the yeshiva if the Quarter has one. A global flag prevents recursion.

**Live status (Daniel, fresh game, 21:20).**
- **Boot climb to Sha'ar HaShamayim: PASS.**
- **Tracks survive every rebuild: PASS.**
- **`downgrade_building_effect` on the primary: FAIL.** It logs "cannot be constructed" and destroys the primary, just like `replace_building_effect`. The rebuild guard caught each of three step-downs: V→IV, IV→III and III→II all ended on the right tier.
- **Fix:** the sync no longer calls the downgrade. A step down asks for the rebuild directly: the district is laid out again at tier I and climbs back. The outcome is the same, without the error.
- The rebuild-based step-down itself is not yet re-run live.

