**Status:** source built 2026-11-29 from Daniel's screenshot review; xTiger-clean and generator tests pass; live check UNRUN.

# Community pane, Posts tab and post text (2026-11-29)

Supersedes the households-pane layout in
[the business visual iteration](../implementation/2026-11-28-business-ui-visual-iteration.md)
and the post wording in [the household posts spec](../spec/2026-11-29-household-posts-and-experience.md)
where they differ. No government, succession or title-history change.

## What changed

- **Clipping.** The Quarter window covers the right ~50 units of the 600-wide side panel. The
  Households and Posts tabs, their rows and the Plan list are now 500 units or less.
- **"Communal economy" → "Community".** The Households tab shows each family's head (name, age),
  livelihood and standing, one line of flavour by standing, and what the household earns. The
  exact sums are in the card tooltip.
- **Assessment buttons removed from the pane.** Daniel, 2026-11-29: the Light/Ordinary/Heavy
  choice should become a law. Until that is built the community keeps its current rate
  (Ordinary if never changed). The scripted GUIs and events behind the buttons are kept for the law.
- **Household tooltip shows where "sustainable wealth" comes from.** `kehillah_household_target_value`
  is now the sum of named parts (base, Stewardship, market access, local economy, war and
  restrictions, assessment, post or venture), the same arithmetic as before.
- **Posts tab.** One summary line with Current/Plan toggles; compact 80-high rows with no blank
  lines; actions inset at the right. The floating "Posts filled" button hides while a side panel
  or the building panel is open (it covered Upgrade).
- **Post text.** Building lines say only "Unlocks household post: X"; post descriptions in the
  appoint window no longer list rules or percentages; pillar posts show a size (Greatness: Minor
  bonus) rather than a number; posts with no gold (Scriptorium) show no "0 gold"; "books paper"
  reads "books"; the building panel shows "When staffed" instead of "Operating income: 0.00".
- **Building tooltip header.** The post status no longer sits beside the building name.
- **Kosher Shambles → Market Stalls** (tier 1; tiers 2–3 stay Kosher Market and Market Hall).

## Live checklist

1. Open the Quarter, then Community: tabs, summary line and cards are fully visible beside the
   Quarter window; card text lines up beside the portrait; flavour line does not clip.
2. Hover a household card: the "Where N comes from" lines add up to the sustainable wealth shown.
3. Posts tab: rows show no gaps; Appoint sits inside the row; Current/Plan toggle shows which is
   active; Plan list fits.
4. Beit Midrash and Hekdesh rows read "When staffed: Greatness/Stability: Minor bonus".
5. Open the Market Stalls building panel: no "Operating income 0.00"; the Posts filled button is
   hidden while the panel is open and returns when it closes.
6. Hover the Market Stalls slot: no status text beside the name.
7. After hovering each new tooltip, `error.log` has no new `kehillah` lines.

## Addendum, 2026-11-29: alert and card fixes (live check UNRUN)

From a second screenshot review. Supersedes the alert click and card layout above.

- The vacant-post alert is now “A post is vacant”: one sentence naming the post, no rules
  text. Clicking it opens the native appoint window for that post, not the bare Quarter.
- Household cards are 112 high (was 100) with fixed line positions, so the money line fits.
- Household portraits keep the native widget and are scaled to 0.8, as on the Posts tab.

Check: the alert names the same post as the window it opens; four card lines sit inside the
card; no portrait crosses its card; `error.log` has no new `kehillah` lines.
