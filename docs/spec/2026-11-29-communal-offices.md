**Status:** SOURCE BUILT FIRST PASS, 2026-11-29, at Daniel's request ("almost every building, building upgrade, and internal upgrade should have an associated court position"); xTiger adds no finding. **Live-tested in part 2026-11-29** ([live sweep](../testing/2026-11-29-live-test-sweep.md)): built-only listing, icons, text, a non-householder appointment, the Stability term and building-tooltip lines all PASS. Not run: picker blocking lines, synagogue upgrade, council seating ([checklist](../testing/2026-11-29-communal-offices-test-checklist.md)). Adds to [household posts](2026-11-29-household-posts-and-experience.md). It does not replace that spec's "one premises unlocks one post; tiers improve it" rule for household posts. That rule still governs the fourteen household posts. Communal offices are a second, separate family.

# Communal offices

## What changed

There are 46 new native court positions, `kehillah_office_<key>_position`. Each one belongs to exactly one Quarter building, upgrade tier or internal building. Before this pass, those buildings had no post of their own. The data is one catalog, [scripts/kehillah_office_catalog.json](../../scripts/kehillah_office_catalog.json). The generator [scripts/kehillah_communal_offices.py](../../scripts/kehillah_communal_offices.py) writes these files:

- `common/court_positions/types/kehillah_communal_offices.txt`
- `common/scripted_triggers/kehillah_communal_office_triggers.txt`
- `common/script_values/kehillah_communal_office_values.txt`
- `localization/english/kehillah_communal_offices_l_english.yml`
- one icon per office in `gfx/interface/icons/court_position_types/`

To rename, retune or add an office, edit the catalog and rerun both generators. The business generator reads the catalog too, for the civic trigger described below.

## Rules

1. **Who may hold one.** Any adult, capable courtier of the leader's faith. Offices are not limited to Ba'al Bayit heads. A community holds only 2–9 households but can build far more premises, so wives, sons, daughters and elders serve too. Each person may hold **one** communal office. The older single-building offices (Sofer, Shochet, Gabbai Tzedakah, Mikvah Attendant, Rosh Yeshiva) count toward that limit. Holding a household post does not block an office. Historically the parnassim were often the merchants.
2. **When it appears.** An office is shown and valid only while its building, or a higher tier of it, stands. Lower tiers keep their offices when a track is upgraded, so a Great Synagogue employs a Shammash, a Chazzan, a Gabbai and a Darshan.
3. **What a vacancy costs.** Only the office's own bonus. No building effect is ever moved behind staffing.
4. **What an office gives.**
   - A native aptitude-scaled employer modifier of one kind, shown by the game's own court-position UI: piety, gold, prestige, courtier opinion, or a lifestyle-XP rate.
   - The Stability and Greatness offices also add a flat pillar term while filled: small = 3, large = 6 (`kehillah_office_pillar_small/large`).
   - That pillar term is folded into the existing building row (`kehillah_bd_<pillar>_buildings_value`), as the Hekdesh Provisioner's already is. Baseline, Domain view and breakdown therefore show the same number.
   - If every office is filled, the totals are about +90 Stability and +45 Greatness.
5. **Cost.** No salary and no revoke cost. Aptitude is skill ×3 (cap 60), with ±15 for one suited or unsuited personality trait.
6. **Politics.** Offices are excluded from `kehillah_has_civic_court_position_trigger`, as household posts are. Holding one therefore does not give a household council "seats", keep someone back from council seating, or stop them leaving with a migrating family.

## What deliberately has no new office ("almost every")

- Second tiers of craft internals and the winery (Dye Works, Silk House and so on). These already improve the master's household post; a second master would compete for the same few households.
- The Vaulted Mikvah. It belongs to the existing Mikvah Attendant.
- The Scriptorium and Copyists. They belong to the existing Master Copyist.
- Sales to the Town. It belongs to the existing Market Steward.
- Workshops and Craft Row. They are craft infrastructure; the Guild Hall has the Warden of the Crafts.
- The Quarter Entrance. It is the empty wall site.

## Open questions for Daniel

- **Balance.** The pillar sizes and the modifier bases (`KINDS` in the generator) are first guesses.
- **Candidacy.** `kehillah_cand_local_notable_trigger` still uses `has_any_court_position`, so office holders now count as local notables for leadership candidacy. This was left as is, flagged here rather than decided silently.
- **Posts pane.** Offices appear only in the native court-positions window. A Community → Offices list (with Plan mode) is the obvious next slice.
- **Art.** Icons are byte copies of the nearest existing role icon. Office names and descriptions are period-plausible, not individually sourced, which is the same norm as the buildings file. The Kollel is anachronistic for 1066, but the building already exists.
- **AI.** Unpaid offices mean AI communities will fill most of them.
