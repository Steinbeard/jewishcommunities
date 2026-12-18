**Status:** Source fixed 2026-12-16; live check pending.

**Follow-up, 2026-12-16:** The decision is now **Appeal for Communal Aid**, or
**Appeal for Rebuilding Aid** during recovery. Both use the installed vanilla
`decision_misc.dds`, visually inspected: a writer drafting a letter at a desk.
The aid concept and crisis hint use the new name.

A new top-bar alert, **Communal Aid Available**, opens the appropriate decision.
It uses `can_execute_decision` rather than repeating the eligibility conditions,
so an existing appeal, cooldown, unavailable leader or Healthy Affluence without
recovery suppresses it. An if/else chain creates only one reminder. Pattern
checked against vanilla `_important_actions.info` and existing decision alerts.
Live checks pending: the alert appears for an eligible leader, opens the correct
decision for poverty/recovery, and disappears after an appeal is sent.
Follow-up validation: xTiger totals are unchanged from the baseline (0 fatal,
1061 errors, 3261 warnings, 37 untidy, 156 tips); whitespace checks pass.
The only added diagnostic location was the new alert file in the grouped
UTF-8 BOM warning. Added its BOM and verified the bytes; no script errors were
reported in the aid changes. The full validator was not repeated for that
encoding-only correction.

Healthy communities could request poverty relief because the appeal trigger
inverted the expected-giver trigger, which tests the employment giving budget.
Restored the requirement from [mutual aid](../spec/2026-11-20-mutual-aid.md):
Affluence below Healthy, or open recovery after an attack. Giving obligations
retain their existing budget check. The general decision rechecks eligibility
as a visible requirement, and the appeal event checks it before opening.

Decision and event text now describe communal accounts, struggling households,
merchant-carried letters and the Shtadlan's personal appeal. Recovery has its
own rebuilding text. The effects preview describes the actual choice of reach.
The aid-duty tooltip no longer promises eligibility merely because giving is
not expected.

Read-only probe: `event kehillah_aid_debug.10` logs giving budget, Affluence
category, recovery state and eligibility. Live checks pending: Healthy with a
small reserve must be ineligible; Strained must be eligible; Healthy during
recovery must remain eligible through the recovery decision. No live control
was used. Git diff whitespace check passed.

xTiger before/after totals are identical: 0 fatal, 1061 errors, 3261 warnings,
37 untidy, 156 tips. The validator targets 1.20; installed CK3 is 1.21.2.

Work remains in the shared checkout, which was on master with unrelated edits.
This session's permissions make Git metadata read-only, so no branch switch,
commit, push or PR was performed.
