# A painted icon for every court position

**Status:** built 2026-12-29, approved by Daniel from the full sheets; **not yet seen in the game.**
Replaces the art described in [business role icons](2026-11-27-business-role-icons.md).

- All 99 positions (54 offices, 45 trades) have one object each, painted like vanilla's court positions. Before,
  14 offices shared vanilla's hand of coins, others shared four more vanilla pictures, and the trades had yellow
  line drawings.
- The files in `gfx/interface/icons/court_position_types/` are the art itself. `kehillah_business_positions.py` and
  `kehillah_communal_offices.py` used to copy placeholder icons over them on every run; they now only check that
  each position has one.
- **A new position** needs a painted icon, and its name in `LAYOUT` in `scripts/kehillah_position_icons.py`. A test
  fails if two positions share a picture.
- `scripts/kehillah_position_icons.py` cuts the icons from the painted sheets in `scripts/icon_sources/positions/`,
  which are on Daniel's machine and not in Git.
- The line drawings in `kehillah_professions/` stay: the quarter's buildings use them.

## To check in the game

1. The court positions window of a community: every office and trade shows its own object.
2. The trades window, which uses the same pictures at a small size.
3. The faith window and the rite list: the nine new faith icons beside vanilla's.
