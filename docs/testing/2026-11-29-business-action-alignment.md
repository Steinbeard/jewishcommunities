**Status:** SOURCE BUILT 2026-11-29; focused source checks pass; isolated visual retest UNRUN.

Daniel requested more space between Appoint and the right edge after reviewing the November 28 gallery. Continues PR #87 and supersedes only the action-column width in [the previous visual iteration](2026-11-28-business-visual-iteration.md).

The shared generated Appoint/Replace/Dismiss buttons are now 110 rather than 130 layout units wide. The inner business row is 460 rather than 480 units wide. Text stays at 280 units and cards at 516 × 104, preserving the descriptions and four-row viewport while moving the action edge inward by 20 units. Native appointment bindings and gameplay are unchanged. The generator owns the change; regenerating its output passes the existing 17 business/advice checks.

For the player: build premises, then staff the resulting vacancy in Quarter → Communal economy → Businesses. The seven productive trades are internal Craft Row buildings, with one post per distinct trade. Higher trade tiers improve the same business rather than adding another employee. The Market unlocks its Steward; its winery annex has a separate Vintner, while Sales to the Town shares the Steward. Copying sources share Master Copyist; Bankers’ Row and Funduq have their own operators. Craft Row itself adds room/infrastructure, not another job. Current non-leading household heads are candidates, with one business per household. No merchant government or Silk and Silver requirement is added.

## Validation

xTiger before/after has exactly the same findings: 0 fatal, 588 errors, 812 warnings, 37 untidy and 165 tips. Full finding comparison adds zero entries. The installed game is 1.21.0.3 and this validator targets 1.20; this is a no-new-findings result, not a zero-error claim. These counts reflect the current shared branch, including other work since November 28.

Luna attempted the focused visual retest but could not establish process ownership/profile continuity. The launcher script reported an isolated PID, while the remaining process PID 30076 had no isolated `-userdir` marker and the isolated logs retained November 28 timestamps. No valid isolated visual pass or publishable screenshot is claimed. The unverified process was left untouched after the mismatch was identified. Further live testing remains pending; the existing gallery continues to show the November 28 layout. No market delivery, native appointment callback or UI-scale matrix test is implied.
