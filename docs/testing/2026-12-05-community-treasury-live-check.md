**Status:** CORE LIVE CHECKS PASS 2026-12-06, Terra at Daniel’s request. Corrected settlement, private-purse isolation, voluntary contribution, native Treasury construction, appointment succession and successor save/reload verified. Gallery publication and final captures in progress. Full AI/balance soak and fresh-bookmark initial grants are not claimed verified.

# Community Treasury and leader salary

Implementation: [design and account boundaries](../spec/2026-12-05-community-treasury-and-leadership-salary.md). Actual checkout: `codex/community-economy-audit-20261204`, with uncommitted production implementation; mounted as a complete external copy at `C:/Users/Daniel/.codex/ck3-test/treasury-release-test-20261205` in the isolated test profile. Parent does source work; Terra owns live control. Daniel explicitly requested screenshots and publication to the existing testing gallery.

## Source checks

25 employment,14 workplace UI and5 Treasury invariant checks pass. xTiger before/after final first implementation:0 fatal,1037 errors,2105 warnings,37 untidy,166 tips; no added diagnostic headings. New diagnostic-event formatting warnings and a template BOM fault were fixed before the production-copy run. The crisis action commit suite has6 failing subtests on HEAD as well as current source; unchanged scene-count expectations. The older crisis tooltip suite has9 failures on unchanged crisis localization; no tooltip-length or scene redesign is included here. These are not claimed passing.

## First live round

Terra launched only owned isolated PID20196. The loaded disposable save already had campaign progression, so it does not establish new-bookmark starting funds. Exact scoped actor Isaac internal34645 / history9000002. Initial gold120.09, Treasury13.98, personal monthly0.17, Treasury monthly3.36 and expected native leader share0.17. With +1 domicile control after engine advance: personal monthly0.24, Treasury4.61 (changes approximately5/95 under modifiers and fixed-point display).

Settlement debug event2: Treasury13.98→13.07, personal gold120.09 unchanged, recorded staff pay0.67, upkeep0.24, relief0. Repeat event3 left Treasury13.07 unchanged: duplicate guard worked. Event4 with zero Treasury kept personal gold120.09 and paid no upkeep/wages/relief. However zero removal calls produced `remove_treasury` errors; this was a failed error-free settlement check. The native effect reports zero as a negative-value operation. The public helpers now skip nonpositive amounts, including receive/transfer helpers and the debug empty-chest operation.

Artificial -10 domicile control yielded personal monthly-0.53, Treasury monthly-10.14, expected salary display0. Native conversion shares losses too. The control was removed; the production Kollel's negative domicile modifier was replaced with0.20/month institutional upkeep, billed only from Treasury quarterly. All production job receipts are nonnegative. Unrelated external modifiers introducing negative domicile income retain engine behavior; no general compatibility pass is claimed.

Terra rechecked command line/userdir and stopped only PID20196 before patching. An attempted post-bug save was incomplete/unverified and is not relied upon; the earlier verified disposable save remains available. Initial evidence is preserved as `initial-debug.log` and `initial-error.log` under `C:/Users/Daniel/Documents/ck3-playtest-captures/2026-12-05-treasury-implementation/`.

## Corrected round

Owned isolated PID18528; zero-value guards, Kollel institutional upkeep and the final public event cost alignment included. Actual results and gallery manifest follow below after the check.

### Corrected results, completed 2026-12-06

- Scoped snapshot before UI work: native monthly Treasury2.59, personal0.13 and expected native leader share0.13 (display/fixed-point truncation). This is consistent with95/5; earlier controlled +1 domicile check likewise produced approximately95/5 deltas.
- Funded settlement: Treasury100→99.09, personal gold120 unchanged, staff pay0.67 and upkeep0.22 (raw dumps display limited decimal precision). Repeat remained99.09. With Treasury0, the settlement charged no public bills and left personal gold120 untouched. No Treasury/negative-value errors appeared at these corrected probe times.
- Terra set public funds to200 in the disposable test state to exercise UI actions. The actual Contribute decision moved personal gold120→95 and Treasury200→225 exactly, with no second cost charged.
- Native Bet Din Chamber construction displayed28 Treasury and9 piety. Clicking Construct changed Treasury225→197 and piety650→641, kept personal gold95 unchanged, and queued construction with54 days left. This is a real UI construction payment, not an `add_domicile_building` script.
- Scripted console death of Isaac34645 triggered actual appointment of Asher Geller49887 and successful player continuation. Scoped title Treasury remained197. The death-screen “No Player Heir” warning did not prevent the available Continue as Parnas Asher action. A first test-only `die = yes` script was rejected as unknown and then replaced with the valid console kill; that parser error is not a production mod error.
- A successor save was completed and loaded. Snapshot after reload: Asher49887, Treasury197 and personal100.13, exactly matching before save. The temporary nonresponse during loading eventually completed; it was not treated as a persistence failure.

The final source adds the leader’s5% share explicitly to the allocation/expenses tooltip and its bar (the expense total already included it), following source review after the runtime copy was frozen. Captures of the tested manager predate this final display-only line/bar correction; the native financial rules and payments are identical. This clarification is source-tested, not falsely presented as a new live-rendering pass.

## Successor income continuity audit (in progress)

Review of the native tooltip captures raised a separate income-continuity question: after succession the work model estimated about1.48 public income, whereas the native Treasury tooltip showed about0.2. Source inspection found that the title-gain handler restores the Quarter but does not explicitly refresh employment income modifiers on the new character; ordinary refreshes are quarterly or appointment-driven. A further scoped before/after `kehillah_business_refresh_effect` probe is in progress. The95/5 conversion, actual payments, title balance persistence and save/reload results above remain valid; exact ongoing successor work-income reconciliation is not yet claimed.
