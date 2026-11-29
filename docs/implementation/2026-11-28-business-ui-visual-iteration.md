**Status:** SOURCE BUILT 2026-11-28, Daniel’s request after reviewing the latest captures. Twenty-five focused checks pass; representative Luna visual validation and the final inset retest PASS. Extends [business guidance/UI](../spec/2026-11-27-business-guidance-and-ui.md) and supersedes the business-row presentation and dark profession art in [role icons](2026-11-27-business-role-icons.md). Continues PR #87. No income, eligibility, production, assessment or pillar balance changes.

# Visual iteration

- **Header:** the Communal economy header explicitly expands horizontally and reserves space for the right-hand close control. It replaces the long Households & businesses label. The source library panel already used horizontal expansion; the economy header had omitted it.
- **Compact rows:** 104-pixel cards replace the 168-pixel cards. A 40-pixel profession glyph or occupied head portrait, fixed text column and right-aligned vertical action column share the row. All four fresh Worms premises fit in the 440-pixel viewport in the live check. A follow-up capped the text column at 280 and the inner box at 480 to reserve visible action-border space before the scene. Status and economics have explicit wrap areas. Native appointment/replacement/dismissal bindings remain unchanged.
- **Decision support:** the count of unassigned eligible households is visible beside utilization, making clear that several ready vacancies can compete for the same head. Vacancies show built-tier potential output and base income under When staffed. Occupied rows show actual operating output/income. The details tooltip explains that Craft Row fees and income modifiers are separate; these forecasts do not change or guarantee market delivery.
- **Role title:** Keeper of the Lending Table becomes Communal Banker in the native court grid; the position ID is unchanged.
- **Affluence hover:** household contribution, staffing, available households and next action appear before the full baseline breakdown. Longer rules remain in the economy help tooltip. The action text is shorter and does not pretend to rank businesses optimally.

## Gold/ivory profession glyphs

The black building glyphs solved missing textures but had insufficient contrast on dark court/card backgrounds. Twelve new **code-native SVG** profession symbols use a consistent gold/ivory foreground and dark outline on transparency. They are not generated gameplay screenshots or edits of the original raster art.

Editable SVG paths live in `gfx/interface/icons/kehillah_professions/`. `scripts/kehillah_profession_icons.py` renders the small documented primitive/path subset to antialiased 70×70 RGBA PNG and DDS using Pillow. The main business generator calls it before synchronizing the native key-named court-position DDS files. Source geometry and foreground style are deterministic; the original Quarter art stays untouched. The three older non-business role aliases retain their earlier native art.

Tests cover bright foreground occupancy, alpha/size, editable vector sources, all native role files, byte-identical copying of canonical DDS, and idempotence. Forecast checks require built-tier potential values rather than the vacant zero cache. Existing economics/conservation and native-authority checks remain.

## Live verification

See [the dated validation record](../testing/2026-11-28-business-visual-iteration.md). Inspect native court glyph contrast/title width, the header/close control, vacancy and occupied row layouts, payoff labels, available-head count and Domain summary order. Save game-window-only full-resolution captures and publish them to the existing gallery after the check. Keep former captures labeled as historical revisions. No full UI-scale/localization matrix is implied by a single Worms check.
