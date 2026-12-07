**Status:** SOURCE INTEGRATED into the shared main worktree on 2026-12-06 at Daniel’s request.46 targeted checks pass and actual-main xTiger has no new diagnostic headings. No new live-game test was performed for this integration. Delivery is through [PR #93](https://github.com/Steinbeard/jewishcommunities/pull/93).

# Treasury integration into the main checkout

The Treasury branch was reconciled with `origin/master` at `6f054ac6`, including the newer Gaonate, Exilarchate, Kallah, inspector and legalism work, and applied to `C:/Users/Daniel/Documents/Paradox Interactive/Crusader Kings III/mod/jewishcommunities`.

The first merge plan detected another session advancing main and stopped before writing. A fresh file-by-file three-way merge then applied71 Treasury paths while retaining main’s existing work. No stash, reset, branch switch or direct commit on master was used. During source application HEAD and the index were unchanged.

## Preservation

Affected files, the working/index patches and untracked work were backed up under `C:/Users/Daniel/.codex/backups/treasury-main-integration-20261207T041325Z/`. The folder timestamp is UTC; the session date is December6 in New York.

At application there were9 pre-existing modified paths and1 untracked spouse-finder file. Eight remained byte-identical. ROADMAP and Exilarch effects were merged: every original ROADMAP paragraph and the added lines of the pending Exilarch election correction were checked as retained. Later unrelated historical-office edits made by the concurrent session were left alone. Generator tests used a disposable copy to avoid rewriting shared files.

## Compatibility adjustments

- Proclaim/Restore a Gaonate and Restore the Exilarchate use `treasury_or_gold`. Refusal/no-host refunds return through the public-account helper; an accepted restoration fee still goes to the confirming host.
- Exilarch confirmation gifts, installation expenses and Gaon petitions use public funds, with corresponding affordability checks and native transfers.
- Exilarch dues read communal Treasury income and reserves instead of the leader’s retained5% income and personal purse. The cap runs after rounding so fractional reserves cannot be overdrawn. Existing rates and Greatness-band amounts are unchanged.
- Kallah native/predicted costs use `treasury_or_gold`; AI affordability and stand-in debits use public funds. Academy donations and seating gifts enter Treasury. Vanilla’s ecumenical-council activity confirms the predicted-cost resource; this is source evidence, not a fresh Kallah runtime pass.

No private purse is swept, no second salary is paid, and election laws are not redesigned. Other legacy personal/narrative paths retain the earlier audit’s stated scope.

## Validation

**46 focused checks pass:**25 employment,14 workplace UI,7 Treasury/account-boundary checks. The first disposable-copy run had45 passes and1 byte-idempotence failure because the generator normalized20 CRLF/BOM files. Comparing decoded text confirmed no content changes; after normalization all46 checks passed, including byte-idempotence. Shared generated files were not rewritten by the tests.

Actual-main xTiger before/after: **0 fatal,1029 errors,2068 warnings,37 untidy,166 tips**; diagnostic-heading multisets are identical. This is baseline-relative validation, not a globally clean validator claim.

No new live appointment/election/Kallah cycle was run. The [earlier Treasury report](2026-12-05-community-treasury-live-check.md) remains authoritative for live passes and runtime gaps, including refreshed-income save/reload, fresh-start grants and longer balance testing. The [published captures](https://steinbeard.github.io/jewishcommunities-playtests/#community-treasury-dec06) are from the earlier isolated runs, not a new live pass of this combined build. Restart CK3 to load the integrated scripts/government changes.
