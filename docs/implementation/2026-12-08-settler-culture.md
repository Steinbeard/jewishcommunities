# Daughter communities keep the local culture

**Status:** implemented 2026-12-08; source-checked, **not live-tested**.

**Report.** Djerba's settlers founded an Ashkenazi community at Sfax. In the save, the
founder (Yaakov Treves) was an Ashkenazi courtier of Djerba, and eight courtiers created on
the founding date had Yaakov's culture. That the game itself creates them for the new title
is an inference: no mod effect that does so was found.

**Changes.**
- `kehillah_settlers_leader_candidate_trigger`: only courtiers of the mother leader's culture
  qualify, unless none could lead.
- `kehillah_founding.0001`, one day after `kehillah_found_with_founder_effect`: houseless,
  parentless courtiers of the founder's culture with no member variables take the county's
  Jewish culture and the mother leader's rite.

Existing communities are not changed.

**Live test.** Send out settlers (ideally with a founder whose culture differs from the
county's, via the debug founding events), pass two days, and check the new court's cultures
and `debug.log` for `kehillah_founding.0001`.

## Leaders take up the community's ways (same day, Daniel)

Two decisions, shown only when they apply, after five years in the seat
(`kehillah_new_in_seat`, set with the tenure record); AI weight 80, checked yearly.

- **Culture:** the culture of more than half the adult Jewish courtiers.
- **Rite:** the rite of more than half the adult Jewish courtiers, within the same faith.
- Only the leader and their under-16 children of the old culture or rite change.

Leaders already recorded in an existing save have no waiting period.

**Drift (revised the same day).** The first version also pulled leaders to the county's
culture, which would have stopped communities drifting; that rule is removed. Instead,
`kehillah_county_culture_drift_effect` (yearly) gives a county its community's culture once
the leader and court majority have held it for 25 years. Counties whose own culture is
Israelite are left alone.
