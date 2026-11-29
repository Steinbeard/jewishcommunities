**Status:** CHECKLIST, UNRUN, 2026-11-29. For [communal offices](../spec/2026-11-29-communal-offices.md).

Run this on a test save of `bm_1066_kehillah_worms` playing `d_kehillah_worms`. Before starting, take a clean `kehillah` baseline from `error.log`.

1. **Court positions window.** Only the offices of buildings Worms already has should be listed, at least the Shammash (Prayer House). No offices for unbuilt buildings should appear.
2. **Office icons.** Each listed office should show an icon, not a checkerboard.
3. **Tooltips.** Open an office's tooltip. Check that its name, description and "Requires the …" line read as real text, not loc keys.
4. **Appoint a wife or son.** It should be allowed. Then try to give the same person a second office: the "Holds no other communal office" line should block it.
5. **Appoint a Ba'al Bayit head who holds a household post.** It should be allowed.
6. **Shammash, Stability.** Fill the Shammash and open Domain → Stability. The Buildings line should rise by a small amount at the next refresh or quarter. Vacate the post: it should fall back.
7. **Build an internal, such as the Kuppah.** Its office should appear right away and disappear if the building is removed.
8. **Upgrade the synagogue.** The Shammash should stay and the Chazzan should appear.
9. **error.log.** After a few months at speed and after hovering the court window, check for no new `kehillah_office` lines.
10. **Council seating.** An AI council seating still picks a householder who holds an office. Their household's seat count should not change.

Console help: run `effect domicile = { add_domicile_building = kehillah_kuppah_01 }` from the player character. Add-building rules apply, so a building that fails its can-construct rules is not added.
