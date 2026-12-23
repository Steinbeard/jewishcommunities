# Script values: why their size matters, and three shrinks

**Status:** Built 2026-12-23, at Daniel's request. No number changes in play. The remaining files listed at the end are not done.

## Why

In a `-debug_mode` game, saving any file in `common/script_values` makes CK3 re-read every script value, and the window freezes until it finishes. The cost follows the total, not the file that was saved, so splitting a big file into small ones does not help. An unchanged rewrite freezes it too.

## What changed

| File | Before | After | How |
|---|---|---|---|
| `kehillah_track_chance_generated_values.txt` | 10.6 MB | 3.5 MB | The five copies of each chance, one per depth, are now one shared copy (`_df`) |
| `kehillah_review_stance_values.txt` | 5.9 MB | 0.6 MB | Each tenet's share is written once (`kehillah_review_stance_of_<tenet>`) |
| `kehillah_library_standing_values.txt` | 3.1 MB | 1.6 MB | Each tenet's ceiling is written once (`kehillah_lib_ceiling_of_<tenet>`) |

All script values together went from 37.4 MB to 23.6 MB.

The generators are `scripts/kehillah_track_chance.py` and `scripts/kehillah_library_catalog.py`. Names used elsewhere (`kehillah_lib_mastery_chance_<work>_t<id>_d<depth>`, `kehillah_review_stance_<work>_value`, `kehillah_lib_ceiling_<work>`) are the same as before.

## Passing a number to a script value

A script value takes no parameters, but a `limit` may save a temporary value for the values it goes on to read:

```
chance_d3 = { value = 0 if = { limit = { save_temporary_scope_value_as = { name = kehillah_forecast_depth value = 3 } } value = chance_df } }
```

This works in effects and when the interface asks for the number. A `_df` value means nothing on its own: always go through a `_d<depth>` one.

## Name clashes

CK3 appears to look script values up by a 32-bit hash of the name (MurmurHash3, seed 0). Two names with the same hash silently share one value, with nothing in any log. This happened once, between a real name and a test-only one. `scripts/test_kehillah_script_value_name_clashes.py` checks the mod and vanilla together; if it fails, rename one of the two in its generator.

## Next, if wanted

The most each remaining file could save, measured on 2026-12-23 by replacing it with dummy values: teachers and aids (`kehillah_mastery_methods_generated_values.txt`) 9 s, tooltip copies 5 s, the rest of the chance file 4 s, languages 3 s.
