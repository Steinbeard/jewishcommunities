**Status:** WRAPPED UP 2026-12-06 at Daniel’s request. Core Treasury payments, native income UI, automatic successor income refresh and balance persistence passed live checks by Terra. Screenshots are saved locally and now [published to the testing site](https://steinbeard.github.io/jewishcommunities-playtests/#community-treasury-dec06). Final refreshed-successor income save/reload, fresh-bookmark grants and a balance/AI soak were not completed. PR #93 remains unmerged.

# Community Treasury and leader salary

Implementation: [design and account boundaries](../spec/2026-12-05-community-treasury-and-leadership-salary.md). Actual checkout: `codex/community-economy-audit-20261204`, production checkpoint `36991e0d` plus the successor-refresh hook; mounted as a complete external copy at `C:/Users/Daniel/.codex/ck3-test/treasury-release-test-20261205` in the isolated test profile. Parent does source work; Terra owns live control. Daniel explicitly requested screenshots and publication to the existing testing gallery.

## Source checks

45 targeted checks pass: 25 employment, 14 workplace UI and 6 Treasury checks. The first production implementation and initial handoff validation matched the baseline: 0 fatal, 1037 errors, 2105 warnings, 37 untidy, 166 tips. The final source run after removing the ineffective load hook reports 0 fatal, 1028 errors, 2068 warnings, 37 untidy, 166 tips. Comparing diagnostic headings found no new fatal/error heading; one additional scope-inference warning concerns unchanged `global_var:hchar_rashi` (bool versus character). This is not a globally clean validator run; xTiger also warns that its 1.20 grammar predates installed CK3 1.21.1.1. New diagnostic-event formatting warnings and a template BOM fault were fixed before the production-copy run. The crisis action commit suite has6 failing subtests on HEAD as well as current source; unchanged scene-count expectations. The older crisis tooltip suite has9 failures on unchanged crisis localization; no tooltip-length or scene redesign is included here. These are not claimed passing.

## First live round

Terra launched only owned isolated PID20196. The loaded disposable save already had campaign progression, so it does not establish new-bookmark starting funds. Exact scoped actor Isaac internal34645 / history9000002. Initial gold120.09, Treasury13.98, personal monthly0.17, Treasury monthly3.36 and expected native leader share0.17. With +1 domicile control after engine advance: personal monthly0.24, Treasury4.61 (changes approximately5/95 under modifiers and fixed-point display).

Settlement debug event2: Treasury13.98→13.07, personal gold120.09 unchanged, recorded staff pay0.67, upkeep0.24, relief0. Repeat event3 left Treasury13.07 unchanged: duplicate guard worked. Event4 with zero Treasury kept personal gold120.09 and paid no upkeep/wages/relief. However zero removal calls produced `remove_treasury` errors; this was a failed error-free settlement check. The native effect reports zero as a negative-value operation. The public helpers now skip nonpositive amounts, including receive/transfer helpers and the debug empty-chest operation.

Artificial -10 domicile control yielded personal monthly-0.53, Treasury monthly-10.14, expected salary display0. Native conversion shares losses too. The control was removed; the production Kollel's negative domicile modifier was replaced with0.20/month institutional upkeep, billed only from Treasury quarterly. All production job receipts are nonnegative. Unrelated external modifiers introducing negative domicile income retain engine behavior; no general compatibility pass is claimed.

Terra rechecked command line/userdir and stopped only PID20196 before patching. An attempted post-bug save was incomplete/unverified and is not relied upon; the earlier verified disposable save remains available. Initial evidence is preserved as `initial-debug.log` and `initial-error.log` under `C:/Users/Daniel/Documents/ck3-playtest-captures/2026-12-05-treasury-implementation/`.

## Corrected round

Owned isolated PID18528; zero-value guards, Kollel institutional upkeep and the final public event cost alignment included. Actual results follow below.

### Corrected results, completed 2026-12-06

- Scoped snapshot before UI work: native monthly Treasury2.59, personal0.13 and expected native leader share0.13 (display/fixed-point truncation). This is consistent with95/5; earlier controlled +1 domicile check likewise produced approximately95/5 deltas.
- Funded settlement: Treasury100→99.09, personal gold120 unchanged, staff pay0.67 and upkeep0.22 (raw dumps display limited decimal precision). Repeat remained99.09. With Treasury0, the settlement charged no public bills and left personal gold120 untouched. No Treasury/negative-value errors appeared at these corrected probe times.
- Terra set public funds to200 in the disposable test state to exercise UI actions. The actual Contribute decision moved personal gold120→95 and Treasury200→225 exactly, with no second cost charged.
- Native Bet Din Chamber construction displayed28 Treasury and9 piety. Clicking Construct changed Treasury225→197 and piety650→641, kept personal gold95 unchanged, and queued construction with54 days left. This is a real UI construction payment, not an `add_domicile_building` script.
- Scripted console death of Isaac34645 triggered actual appointment of Asher Geller49887 and successful player continuation. Scoped title Treasury remained197. The death-screen “No Player Heir” warning did not prevent the available Continue as Parnas Asher action. A first test-only `die = yes` script was rejected as unknown and then replaced with the valid console kill; that parser error is not a production mod error.
- A successor save was completed and loaded. Snapshot after reload: Asher49887, Treasury197 and personal100.13, exactly matching before save. The temporary nonresponse during loading eventually completed; it was not treated as a persistence failure.

## Successor income continuity: confirmed bug and correction

Review of captures 06–07 found that the successor’s native income was much lower than the work estimate. This was a real refresh gap: some income modifiers belong to the leader character, while Treasury belongs to the title. The existing title-gain flow restored the Quarter without explicitly refreshing all employment income modifiers on the successor.

Terra’s manual diagnostic on Asher showed gross work 1.55 and native-work reconciliation value 0.22 unchanged before/after refresh, but native monthly Treasury increased from 0.26 to 1.88 and personal monthly income from 0.01 to 0.09 after one engine day. Immediate cache readings alone had concealed the change.

The correction adds a Kehillah-title-only `on_title_gain` callback, delaying the existing business/income refresh by two days so government and domicile initialization finish first. It grants no money, does not settle quarterly bills, and adds no salary payment or experience tick. It does not change appointment laws or the succession candidate pool.

**Automatic title-gain check passed:** Terra killed Asher in the disposable campaign and continued as appointed successor Gavriel Epstein (internal ID74997). Without manually refreshing, after about three days the refresh marker appeared and native monthly income was 1.91 Treasury / 0.10 personal, compared with 0.26 / 0.01 before succession. Gross work remained 1.55; normal elapsed charges changed public reserves from197.00 to196.83. Final captures09–10 show vanilla’s rounded +0.1 personal and +1.9 Treasury figures. Native multipliers and rounding mean the model’s estimate is not an exact top-bar forecast.

**Attempted save-load hook failed and was removed:** `on_game_start` did not fire when loading the already-stale Asher save, despite the employment-started marker being present. Advancing September15→18 produced no refresh marker and did not repair that state. Production therefore makes no immediate-on-load migration claim. An existing stale save can refresh via the ordinary quarterly/appointment paths (source verified), or a diagnostic refresh in a disposable test; their timing was not re-tested here. Removing the inert callback and shortening its debug message were the only source differences after the successful title-gain test.

The final ledger capture11 includes the explicit5% leadership allocation, basic needs and institutional upkeep lines, confirming the final display correction rendered. Captures01–08 predate the successor-refresh correction;06–07 preserve the stale-income case and must not be presented as the final result.

## Evidence and wrap-up

All11 original captures are saved in:

`C:/Users/Daniel/Documents/ck3-playtest-captures/2026-12-05-treasury-implementation/`

[Capture manifest and SHA-256 hashes](2026-12-06-community-treasury-captures.json) records provenance and which images represent intermediate or final states. Despite their `.png` names, the originals contain JPEG bytes; preserve originals and use `.jpg` names if publishing them later. Reduced review copies are in the `review/` subfolder. Initial, corrected, manual-refresh and final-handoff debug/error logs are preserved beside the captures; logs contain pre-existing errors and are not globally clean.

At the initial wrap-up Daniel requested a report before publication was completed. He subsequently explicitly requested publication. The [Community Treasury gallery](https://steinbeard.github.io/jewishcommunities-playtests/#community-treasury-dec06) now presents eight annotated scenes and retains all11 byte-identical originals in its [public capture manifest](https://steinbeard.github.io/jewishcommunities-playtests/treasury-dec06-captures.json). Final native-income and ledger captures lead the section; the earlier stale-successor-income capture is labelled as a failed intermediate state. Gallery commit `5aec6b0` passed [GitHub Pages deployment](https://github.com/Steinbeard/jewishcommunities-playtests/actions/runs/47721220528). The live HTML, all11 original hashes and all8 previews were verified over HTTP. Existing Exilarchate and Yeshiva entries were preserved. No new game run was performed for publication.

### Remaining limits

- The earlier Asher save/reload proved exact public/private **balances** persisted. Saving/reloading Gavriel after the successful automatic income refresh was requested but not completed before the Terra tester hit its usage limit and Daniel ended testing. Persistence of these refreshed **income modifiers** is therefore unrun, not a pass.
- Fresh-bookmark25-personal/rest-public grants are source-tested, not live-verified. Existing personal gold is intentionally not swept into public reserves.
- Quarterly public bills remain discrete payments; vanilla’s monthly income display shows native recurring receipts, not a net forecast including these bills. The Community Treasury work balance discloses its estimate and exclusions.
- AI behavior, long-term balance, all legacy narrative costs and compatibility with external negative domicile-income modifiers were not exhaustively tested.
- At wrap-up, the owned isolated test process was still running (PID19768, `Kehillah_Treasury_Standalone`, the isolated profile above). The delegated tester exhausted its allowance before cleanup. No unrelated CK3 process was controlled or stopped.

Implementation review: [PR #93](https://github.com/Steinbeard/jewishcommunities/pull/93). This report does not claim a merge or installation into Daniel’s separate, dirty shared checkout.
