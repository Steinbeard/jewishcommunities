**Status:** BUILT AND LIVE-CHECKED, 2026-12-01 ([live check](../testing/2026-12-01-workplace-side-panel-live-check.md): open, appoint, fixed-position staffed row, fold, scroll end, residents, native replace/dismiss; a recheck verified the right margin and the "Replace/Fire <name>" tooltips). Daniel reviewed the rebuilt manager's captures and asked for this design. This addendum **supersedes the layout sections** of [the Community workplace manager spec](2026-12-01-community-workplace-manager.md): the 1120×690 centred overlay, the two-column list and inspector, vacancy-first ordering, the Residents and Develop Quarter views, and the financial popup. It keeps that spec's role grouping, its native appointment controls, its numeric fixes, and the experimental rule gate. Nothing about the employment mechanics changes.

## Why

On the live captures, the wide overlay sat on the Quarter window without covering it. The Quarter's own close, pin and collapse controls, and its dropdown arrow, showed beside the manager's close button. Full-width bars with short centred labels looked awkward. The tabs added a click without adding information. Sorting by vacancy moved rows after an appointment. Daniel's direction: keep the Quarter's visual language (a partial side panel, like the other domicile tabs), use a vertical scroll grouped by building with folding sections, drop the tabs, and show who is employed and who is not, plus the money and pillar contributions overall and per building.

## Layout

The manager is a 600×690 panel anchored to the left of the Quarter window. It uses `Window_Background`, `header_pattern` with its one close button, and the quick fade states: the same pattern as the vanilla bookmark panels and this mod's Households and Library panels. The Quarter painting stays visible to its right.

1. **Header.** "Community Workplaces".
2. **Summary box.** "N working · N without work · N vacancies". Then "Net: ±X.XX/month" (retained after wages, upkeep and giving). Then one line with job income, wages, upkeep and giving. Then "From work: Affluence N · Greatness N · Stability N". The money lines carry the existing ledger tooltip.
3. **Building sections**, always in the same order: Market, Craft Row, Beit Midrash, Hekdesh, Synagogue, Kahal House, Bankers' Row, Funduq, Quarter defences. A section appears once one of its jobs is unlocked. The header row shows a vanilla list-expand arrow, the name and "staffed/unlocked", the building's job income, and its pillar totals. The pillar line names only the pillars that building's jobs can move. Clicking the header folds the section.
4. **Job rows**, one per unlocked job, in a fixed order. Filling or emptying a job changes only that row.
   - The left column shows the icon, the title, and a second line:
     - when staffed, the actual contribution (money, goods, and only the pillars this job moves);
     - when vacant, the base-income forecast and the pillars it would move.
   - The right column of a filled row shows the worker's portrait, name and stage ("Novice · 0/100", experience in the tooltip). It also has vanilla's round replace and dismiss buttons (`button_change`, `button_cancel`, tooltips `COURT_POSITION_REPLACE` and `COURT_POSITION_REVOKE`), as on the native court-position cards.
   - The right column of a vacant row shows "Vacant" and an Appoint button that opens the native appointment window.
5. **Residents**, a collapsed section at the end, listing each able adult and their state (their job, available, settling-in grace, between appointments, dependent).

## Decisions made in the build

- **Pillar contributions are shown as points, not sizes.** This screen is a breakdown of standing contributions, the case where the mod's rule allows numbers (see the pillar-size rule and the existing Affluence breakdown tooltip). Event and decision text still uses sizes.
- **Unbuilt buildings are not listed.** The native Quarter remains the place to construct. A dimmed "build X to open Y" row per unbuilt building is a possible follow-up.
- **No inspector.** Per-job detail (skill, supplies, aptitude, effectiveness) stays in the existing job tooltip on the title and icon.
- **Folds are VariableSystem UI state only**, as before. No save-game variable changes.

## Implementation

`scripts/kehillah_workplace_ui.py` and `scripts/templates/kehillah_workplace_gui.txt` generate the panel, and `patch_window()` replaces the old overlay block in `gui/window_domicile.gui`. New generated values are `kehillah_wp_<building>_{gold,affluence,greatness,stability}_value`, which sum the existing per-job values, and new scripted GUIs are `kehillah_wp_<building>_any`. The legacy household pane and its gate are unchanged. `scripts/test_kehillah_workplace_ui.py` covers the new contracts: one fixed row per job, building order, bounded native controls, the side-panel geometry, per-building totals, and local-only fold state.

## Later on 2026-12-01: Community Economy overview

Daniel's review of the published captures asked for the scrollbar alignment to be fixed, a less plain overview, the name "Community Economy", and the resident list removed. These changes supersede items 1, 2 and 5 of the layout above.

- **Name.** The panel is "Community Economy". The Quarter tab it shares with the legacy household pane now shows a tooltip that depends on the game rule (`KehillahEconomyTab`).
- **Overview.**
  - A banner using vanilla's western artisans'-street scene (`gdp_artisans_street_western`), centre-cropped with the vertical fade.
  - Three stat tiles over the banner: Working, Without work, Vacancies.
  - A staffing bar below the tiles (`kehillah_wp_staffed_share_value`).
  - A dark box with net gold, coloured Affluence/Greatness/Stability labels, and the income/wages/upkeep/giving line, which now has no minus signs.
- **Building headers** carry gold glyphs in `gfx/interface/icons/kehillah_workplaces/`. They were made from the black domicile-building silhouettes, which were unreadable on the dark headers.
- **Alignment.** The overview and the rows share one 512px column inside a 536px scroll area, so the scrollbar sits just right of the rows.
- **Residents section removed.** The native appointment window lists the residents. Settling-in grace is still in the mechanics; replacing it is proposed in [work beyond jobs, hardship and experience](2026-12-01-work-beyond-jobs-hardship-and-experience.md).
