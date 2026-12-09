**Status:** SOURCE BUILT 2026-12-08 and installed in the shared main worktree at Daniel’s request. Manual rendering validation is pending. No tooltip screenshots or live validation were obtained in the attempted automated run.

# Explaining community income

The native income list retains current master’s named workplace taxes, such as “Communal taxes: Market”. These names now link to a guide explaining staffed jobs, separate native office entries and the Community Economy breakdown. A second guide explains Affluence, the Gabbai’s revenue task, Stewardship, the95/5 Treasury split and quarterly expenses. The guides do not read player-specific values while describing another character.

Hovering the Taxes row in Community Economy opens the existing native script-value breakdown of communal receipts, listing each staffed income-producing job and its contribution. Individual job tooltips retain their worker, aptitude, experience, premises and supply information. Older combined income entries have readable linked labels until an ordinary income refresh replaces them with the existing workplace entries; tiny legacy entries are labelled as rounding.

The generators remain authoritative for the labels and Taxes hover. Income modifiers, numerical script values and accounting effects match current master exactly. This presentation change preserves the per-workplace implementation already delivered in commit `eab1cdd7`; it does not replace it with the older aggregate calculation.

## Validation

xTiger comparison against an immutable `4b9fdc7c` baseline: baseline0 fatal/1064 errors/2169 warnings; tooltip build0 fatal/1055 errors/2135 warnings. No added fatal/error diagnostic heading; one additional scope-inference warning concerns unchanged `global_var:hchar_rashi`. Neither run is globally clean.

The full46-check run identified five pre-existing stale catalogue/UI assertions (96 roles versus93, plus an overly broad `merchant` badge check). The workplace-name test was adapted to the new linked label and passes individually. The earlier failed run’s other results are not presented as a fully green suite. A canonical-text comparison confirms financial modifier definitions, script values and effects are unchanged.

Terra prepared an isolated copy and launched PID28032, but the game was still initializing when shutdown was requested as Daniel took over manual validation. The shutdown completed before Daniel’s “don’t kill” message could cancel it. There was no tooltip rendering pass and no screenshot to publish. Startup logs are preserved under `C:/Users/Daniel/Documents/ck3-playtest-captures/2026-12-08-income-tooltips/`. No further game control is authorized by this installation step.

## Manual check

1. Restart CK3 with the normal main-worktree mod and load a community save.
2. Hover the Treasury’s monthly income, then Other Sources and Domicile Buildings. After the usual income refresh, receipts should name workplaces such as Market or Kahal House.
3. Lock the tooltip, then hover a workplace tax name. The Workplace Income explanation should open; its Income Modifiers and Treasury Share link should explain the modifiers and95/5 split.
4. Open Jewish Quarter → Community Economy. Hover Taxes: check that the list names staffed jobs and shows their contributions, rather than repeating anonymous operating-income entries. This total is before native income modifiers and the95/5 split.
5. Hover one job’s income to inspect its worker, aptitude, premises and supplies. Check that all tooltip text resolves, the list fits and remains readable, and no new parser error flood occurs.

If an older save still shows combined entries, allow the normal quarterly/appointment refresh; in a disposable debug save, `event kehillah_employment.1` invokes the existing refresh without settling money. Advance a day for the native income cache. This optional console action was not run in the attempted test.
