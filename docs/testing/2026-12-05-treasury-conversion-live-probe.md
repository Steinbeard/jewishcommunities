**Status:** LIVE VERIFIED 2026-12-05: non-vassal conversion routes domicile income into native Treasury while the ordinary personal-income modifier remains gold. Vassal-only and combined ratios also compared; no production migration. Continues the [Treasury activation and transfers probe](2026-12-05-treasury-prototype-live-probe.md). This test-only fixture does not change the campaign government.

# Native tax conversion and domicile income

Daniel requested testing vanilla's Treasury tax-conversion mechanism. The prior probe enabled Treasury but did not set conversion ratios; it therefore did not establish whether configured conversion can capture domicile income. Vanilla's republic definition describes `monthly_treasury_from_vassals` as a tax conversion ratio; ecclesiastical government also uses `monthly_treasury_from_non_vassals`.

The prototype generator now supplies independent +1 (100%) modifiers for each ratio and a +1 `monthly_income` private-income control. New hidden console events 11/12 add/remove the non-vassal ratio, 13/14 add/remove the vassal ratio, and 15/16 add/remove the private-income control. Existing events 5/6 add/remove +1 domicile income, and event 1 logs raw saved scope values for gold, Treasury and both monthly income figures. The test mod is a complete external standalone copy with Treasury rule and flag, avoiding the overlay-priority ambiguity of the first attempt.

Required phases: no conversion, non-vassals only, vassals only, both. Compare domicile +1 off/on after the engine has advanced; test monthly cash changes where relevant. Compare the private +1 control where feasible. Record actual game dates, character identity, Treasury activation, modifiers, raw balances and error baseline. Immediate cached values are not sufficient; failed or unadvanced phases must remain unrun, not pass. Keep income from unrelated campaign events separate from the controlled modifier delta.

## Actual Terra probe

Daniel explicitly requested Terra in place of Luna for this test, overriding the repository's Luna-only testing instruction for this session. Terra resumed the prepared standalone prototype, verified the owned visible isolated process (PID 7748), connected through temporary stdio xTiger, and loaded the copied disposable Worms save. No global configuration or production campaign was changed.

The target was Isaac, internal ID 34645, on 15 September 1066: gold 120, Treasury 0, monthly personal balance 2.72 and monthly Treasury income 0. After enabling the non-vassal conversion ratio of 1 and the domicile +1 control, an engine advance to 18 September yielded personal balance 0 and Treasury income 4.69. Initial staffing/cache changes mean this is not an isolated +1 measurement.

With the domicile control subsequently removed and time advanced to 30 January 1067, Treasury had actually accrued to 13.98 and reported monthly income 3.53; personal balance was 0. Campaign events affected personal gold (120 → 119.18), so total cash deltas are not an exact controlled accounting model.

| Controlled phase (non-vassal conversion 100%) | Date | Monthly personal balance | Monthly Treasury income |
|---|---|---:|---:|
| Domicile +1 active | 1 February 1067 | 0.00 | 4.86 |
| Domicile +1 removed | 8 February 1067 | 0.00 | 3.53 |
| Private `monthly_income = 1` active, domicile control absent | 15 February 1067 | 1.05 | 3.53 |

The domicile toggle changes Treasury income by 1.33; modifiers on the income may explain why it is not a raw 1, but this run does not identify each multiplier. The private-income control instead changes personal income by 1.05 and leaves Treasury income unchanged. This corrects the initial tentative interpretation that the converter captured all personal income: the tested ordinary `monthly_income` source stays personal. Other private sources (loans, routes, salary, etc.) still need their own coverage before broad claims.

Terra also verified the vanilla top bar shows Treasury income +3.5, consistent with raw 3.53. This is a native monthly income and accrual result, not a periodic scripted deposit presented as income. The supported next implementation direction is the native non-vassal conversion ratio, coordinated with Treasury spending and save/succession handling; this prototype does not perform that production migration.

### Comparative conversion and exact cash result

| Phase | Date | Monthly personal balance | Monthly Treasury income |
|---|---|---:|---:|
| Vassal ratio only, domicile +1 on, private off | 22 February 1067 | 4.86 | 0.00 |
| Vassal ratio only, domicile +1 off | 1 March 1067 | 3.53 | 0.00 |
| Both ratios, domicile +1 on | 8 March 1067 | 0.00 | 4.86 |

Vassal-only conversion did not capture domicile income. With both ratios active and the domicile control on, the observed Treasury cash change was exactly 18.84 → 23.70 (+4.86), while personal gold remained 119.18. This supports genuine native Treasury accrual without a second personal-gold credit. The non-vassal ratio is the setting that captured the tested domicile earnings; the vassal ratio added no visible domicile-conversion benefit. These results supersede the earlier uncertainty about whether configured native conversion could route domicile income at all.

### Error comparison, evidence and cleanup

Post-load/first-probe error baseline: 575,057 bytes; final: 3,328,076 bytes. The delta was dominated by 8,400 repeated unused-variable and 3,632 unset-target diagnostics associated with probe scripts. Additional errors included eight distant title grants, nine DLC-locked vanilla personal-tenet errors and one existing Kehillah crisis phase mismatch (`phase_takeover_points`, held versus struck). No Treasury-specific errors were observed. This was not an error-clean campaign run; the financial conclusions rely on the explicit scoped numeric traces and observed native display/cash changes.

Raw evidence remains in `C:/Users/Daniel/.codex/ck3-test/treasury-standalone-profile-20261205/logs/debug.log` and `error.log`. The temporary stdio MCP helper was `C:/Users/Daniel/AppData/Local/Temp/ke_call.py`; it used the installed xTiger executable with `CK3_USER_DIR` matching the isolated profile. Terra rechecked the command line and stopped only owned PID 7748. No production game, unrelated process or global Codex configuration was changed.
