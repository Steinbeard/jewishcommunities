**Status:** SOURCE FIX AND AUDIT 2026-12-04; live reconciliation UNRUN. Supplements the [2026-12-03 audit](2026-12-03-money-and-building-audit.md). Daniel requires community economy values to register in vanilla's income calculation and top-bar UI.

# Community economy: vanilla income audit

## Finding

The current implementation does not yet meet that requirement for the complete recurring balance. Work tax is represented by native court-position domicile gold and signed `domicile_monthly_gold_add` character modifiers, calculated as the difference between total job value and native job gold. Buildings and some offices also use native domicile modifiers. These are intended to participate in the engine's income calculation; their exact aggregation, multipliers, and presentation have not been established at runtime. The generated adjustment is quantized to 0.001.

Basic needs, employee wages and relief are instead paid as cash-limited script transactions once per quarter; host tribute is a separate cash-limited quarterly transfer based on `monthly_character_balance`. These payments are not native monthly expense modifiers, so the vanilla monthly balance cannot be relied on to reflect them. Workers' external trade earnings are credited to individuals and are not an expense to the community leader. One-off events and transactions likewise should not be conflated with recurring monthly income. The Community Economy work balance is an estimate, not actual total monthly net.

Adding negative monthly modifiers while keeping the quarterly deductions would charge the community twice. Replacing quarterly payments requires a design that preserves actual employee receipts, funding and insolvency behavior, relief, tribute calculation, settlement guards, migration and save compatibility. Domicile multipliers can affect these modifiers, and negative native-income behavior is unverified. Therefore no hypothetical monthly expense modifier was added in this fix; the top-bar requirement remains open.

## Confirmed error fixed in source

The quarterly effect used negative `add_gold` for upkeep and wages, observed in the December 3 live run, and for relief as well. All three now use `remove_short_term_gold` with their existing nonnegative, cash-limited amounts. Salary credits to employees remain in place. The generator template and its output are changed together. This is a source fix, not a runtime pass.

## Required live reconciliation

Use the isolated, owned CK3 profile and Luna-only test procedure. In a disposable save: record the top-bar tooltip, treasury, `monthly_character_balance`, employee purses, staffing, buildings and event `kehillah_employment.90` values; advance one month and one quarter, separating other income and expenses. Confirm each of the three deductions and salary receipts, and use `.91` on a disposable save to check the repeat guard. Check no-cash and partial-funding cases, host tribute, a hired/dismissed worker, and an added building multiplier. Compare actual deltas with the vanilla top bar and both the job and total treasury estimates, including negative income and whether modifiers and native court-position income aggregate as expected. Compare error logs with the boot baseline. Only then implement and test an accounting redesign that shows genuine recurring income and costs in vanilla UI without double-charging or creating gold.

A Luna tester checked on 2026-12-04: no CK3 process was running but no xTiger/CK3 MCP tools were exposed. No game was launched. This does not establish UI or runtime behavior.
