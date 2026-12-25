# Art for the six Kehillah activities

**Status:** Built and checked against the activity definitions on 2026-12-24. See the [live check](../testing/2026-12-24-activity-art-live-check.md) for what was seen in game.

The left column shows what the player is about to do. The right column shows the same setting without painted participants, so CK3 can put the actual host and guests in front of it.

![Nine pairs of activity headers and backdrops](kehillah-activity-art.jpg)

## Where each painting appears

Bet Din, Yeshiva Visit and Synod have European and MENA versions. In the list and planner, CK3 calls `ActivityType.GetHeaderBackground( GetPlayer )` even when the player is a guest. The header uses the [decision art rule](2026-12-23-decision-art-prompts.md#built-2026-12-23) for that character. In the activity window the backdrop uses the **venue** province. A scholar from Worms visiting a yeshiva in Iberia will plan with the European header and study in the MENA hall. The existing road picture still takes priority while the student travels.

Both choices use [the same geography](../../common/scripted_triggers/kehillah_decision_art_triggers.txt), including Iberia in the MENA set. The European texture is the fallback. The other gatherings each have a specific setting, regardless of the viewer's home.

- The Kallah shows a scholar reciting before the Gaon in a Babylonian academy.
- The Assembly on the Mount of Olives shows the proclamation with Jerusalem across the valley.
- The restored Sanhedrin sits in a semicircle overlooking the hills of the Land of Israel. This is an imagined medieval meeting place.

The Synod and Sanhedrin now have independent headers. [Their generator](../../scripts/kehillah_synod_build.py) writes the activity definitions, including the art choices. The illustrations leave event popups, activity icons, the three Yeshiva purpose cards, character slots and gameplay unchanged.

## Rebuild and checks

The [source PNGs and prompts](../../scripts/activity_art_sources/) are grouped by texture folder. Run `python scripts/kehillah_activity_art.py` from the checkout to export to `gfx/interface/illustrations/`. Headers use 1100 × 440 DXT5. Backdrops use 1592 × 848 DXT1. The exporter fits each painting to the target aspect ratio without stretching.

All 18 distinct DDS files decoded at the expected sizes and formats. Each of the six activity definitions refers to its own set, with conditional entries before the defaults. `python scripts/kehillah_synod_build.py --check` passed.

xTiger 1.6.10 targets CK3 1.20 and detected 1.21.2. Its findings matched the baseline at `89bc9738` by severity, key, message, source file and line text, including 3,219 existing errors. Of 112 related tests, 110 passed. The two failures, `test_teachers_from_visits` and `test_shiur_quality_by_tier`, also failed against the original source at that commit.
