**Status:** SOURCE AUDIT AND UI WORDING FIX, 2026-12-03. Based on the shared checkout, including the ongoing uncommitted employment rebuild; not a runtime accounting pass. This records current behavior and recommended decisions, not a replacement economy specification. ROADMAP remains the authority for current status.

# Money and Quarter buildings: audit

## Scope and method

Traced recurring work income, the quarterly household/employment settlement, host tribute, native domicile modifiers, and the Quarter's direct gold modifiers. Discrete decisions, events, construction, loans, trade routes and vanilla character income can also move money; the table is not an inventory of every event in the mod. The worktree contains active, uncommitted changes; no claim is made that this is a released build or that the scripts have been exercised at runtime.

## Money flows

| Flow | Source and destination | Timing and visibility |
| --- | --- | --- |
| Work tax | `kehillah_employment_gold_value` sums staffed job values. Native court-position domicile modifiers provide part; `kehillah_employment_income_effect` applies the difference as signed domicile modifiers to approximate the desired total. Old business income modifiers are cleared during refresh. | Intended to accrue natively each month; quantized to 0.001 before engine behavior and affected by domicile multipliers. Whether every component is visible and reconciles in the vanilla tooltip needs a live probe. |
| Basic needs | Leader loses up to available cash, from `kehillah_employment_upkeep_quarter_value`. | Scripted once per guarded quarterly settlement; not a native monthly expense. |
| Official wages | Community transfers to eligible salaried courtiers, scaled to available funds after upkeep; title stores due and paid. | Quarterly scripted transfer, not a native monthly salary line. |
| Trade earnings | `kehillah_employment_household_pay_effect` adds job-specific amounts to eligible workers; the source comment says earnings are external, not deducted from the leader. | Quarterly scripted credits to individuals, not transfers from community treasury. Check guard and recipient totals at runtime. |
| Relief | Leader pays the unmet amount after calculated ma'aser, up to available cash. Ma'aser is an abstract offset, not a separate treasury transfer. | Quarterly scripted expenditure. The model estimates ma'aser as 30% of total job-tax value; verify that every included income component really corresponds to the household earnings assumed by that formula. |
| Host tribute | Transfer from leader to suzerain, based on nonnegative `monthly_character_balance`, charter rate and three months; capped by cash. | Separate quarterly pulse. Previous live research found native contract tax did not see domicile income; the scripted payment is not represented by that native tax. The balance used as the base does not itself include the quarterly employment deductions, so tribute can be assessed on a different net than the work panel. |
| Building/office modifiers | Domicile buildings and certain court positions add or multiply domicile monthly gold independently of the work value. | Native recurring modifiers; their actual aggregation and display need live reconciliation. |
| Other flows | Vanilla income, travel/trade routes, decisions, events, construction, borrowing and other mod systems. | Separate from the employment estimate; some are one-time or conditional. |

The employment panel's `retained` is **work tax minus estimated wages, basic needs and net relief**, not the whole treasury balance. The previous “Net balance” label and “settled each quarter” tooltip could imply that it included buildings and tribute and that income itself was quarterly. This audit changes the label to “Work balance” and clarifies timing, exclusions and the availability-of-funds qualification. It does not alter the calculation. The native top-bar figure can still differ: the difference must not be hidden by presenting an estimate as a transaction.

## Direct Quarter building gold effects

Values below are per individual tier or building definition, not a claim that all tiers stack; native upgrade replacement must be verified before totals are projected. See `common/domiciles/buildings/kehillah_domicile_buildings.txt`.

| Building | Direct domicile monthly gold effect | Review |
| --- | --- | --- |
| Synagogue tiers 1–5 | +0.20, +0.20, +0.25, +0.25, +0.30 | Foundational communal institution and capacity; income persists without a worker. Decide whether this represents donations or is an obsolete baseline. Removing it without replacing starting income changes solvency. |
| Countinghouse tiers 1–3 | +0.30; +0.30 and +10%; +0.40 and +15% | Financial infrastructure already has posts. Flat income and broad multiplier need a distinct rationale alongside job taxes. |
| Slaughterhouse tiers 1–2 | +0.20, +0.35 | Strong candidate for overlapping a staffed shochet and meat economy; verify staffed and vacant cases and goods before replacing. |
| Market Stalls tier 3 | +10% | Broad multiplier rather than income from market staffing alone; measure its interaction with the work adjustment. |
| Bankers' Row tier 3 | +10% | Broad multiplier; distinguish banking activity from its separate posts. |
| Pledge Store tier 1; Strong Room tier 1; Fair Stalls tier 1 | +0.15; +0.05; +0.30 | Passive income even if the associated positions are empty. Review as explicit infrastructure revenue or migrate into staffed activity. |
| Tax Assessors tier 1 | +15% | Applies to the domicile income base, not explicitly only tax collection; clarify scope before relying on its label. |
| Kollel tier 1 | −0.20 | Native recurring institutional cost, separate from wages and quarterly upkeep; keep visible in a whole-treasury view and assess alongside its benefits. |

The Countinghouse, Market, Bankers' Row and Tax Assessors multipliers may change the final effect of *all* domicile additions, including generated work-income adjustments and negative modifiers. The exact engine aggregation, applicable upgrade behavior, negative-income behavior, and native tooltip presentation require a controlled live test. A source-only removal or blanket conversion to jobs would be an untested balance redesign, so this audit retains the values pending that evidence and a replacement model.

## Next verification and design decisions

1. In a disposable owned game, record treasury, `monthly_character_balance`, the vanilla tooltip, employment.90, buildings, staffing and cash. Advance a full month and a quarter; compare actual treasury and named employee balances to predicted recurring flows and settlements. Repeat after toggling one worker and a building multiplier. Include no-cash and tributary cases; isolate scripted events/other income and compare logs. Use the existing employment.91 guard probe only on a disposable save.
2. Decide whether the player-facing vanilla number must represent true recurring monthly flows or an estimate including quarterly liabilities. Do not add negative native modifiers on top of the existing quarterly charges: that would charge expenses twice. Native salaries and relief would require redesigning payment, recipients, insufficient-funds behavior, tribute base and migration together.
3. Reconcile the ma'aser base with actual household-earning jobs, and review modifiers for other native income sources and the clearing/migration paths. Measure the effect of domicile multipliers before using the work-tax value as actual deposited gold.
4. After baseline checks, choose an explicit revenue owner for each building and office. Compare viable starting and developed communities before removing passive income. Review the separate pillar ceilings and building importance presentation after their roles are settled.

No runtime or tooltip-rendering pass is claimed. Live testing is deferred under the repository's Luna-only rule.
