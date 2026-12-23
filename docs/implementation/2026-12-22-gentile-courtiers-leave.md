# Gentile courtiers leave a Kehillah sooner

**Status:** built 2026-12-22 at Daniel's request; xTiger-checked, not live-tested.

Vanilla courtiers who are free to go decide to leave at about 2% a month (1% to 3%) and go two months
later. Faith plays no part. A gentile courtier of a Kehillah now decides at about 8% a month (at most
9%), so about half are gone within ten months.

- **Override:** `common/courtier_guest_management/courtier_management.txt` is vanilla's file (CK3 1.21)
  with two marked additions, one to the chance and one to its cap. Compare it with vanilla after each patch.
- **Who:** `kehillah_gentile_courtier_drifts_trigger`. The leader heads a landless Kehillah and is Jewish;
  the courtier is neither Jewish, close family of the leader, nor a forced convert (`var:kehillah_anus`).
- **Tuning:** `kehillah_gentile_courtier_leave_bonus`.
- **Unchanged:** vanilla's list of who may not leave (councillors, court positions, spouses, heirs, wards
  and so on), the two-month delay, the destination, and the lack of a message.
- **Landed Jewish realms keep vanilla's rate:** a lord's court is not a community (assumption).

## To check live

1. A Kehillah with a few idle gentile courtiers, run for two years: most are gone.
2. A gentile in a court position, and Jewish courtiers, stay as before.
3. `error.log` has no new lines naming `courtier_management`.
