**Status:** BUILT UNATTENDED 2026-12-18, for Daniel's review. Source-read only: no live run, and
xTiger was not run by this pass. It fixes four findings from a live playtest of Loan Gold. It
extends [the trade-DLC lending record](2026-11-19-trade-dlc-lending-goods-and-districts.md)
(sections 1, 6 and 7) and narrows one sentence of
[the Treasury spec](2026-12-05-community-treasury-and-leadership-salary.md) (see section 1). It
supersedes neither. ROADMAP is not updated by this pass.

# Lending: playtest fixes

## 1. The chest lends (design decision)

**Found.** Loan Gold tested the leader's own gold against the principal (360 for a count). Since
the Treasury (2026-12-05) the leader keeps 5 to 25 gold, so the interaction could never be sent.

**What the specs say.**
- The lending record, section 7: "The loan belongs to the community", tagged with the community's
  title, moved to each new leader, and its repayment pays the community's pillars.
- The Treasury spec lists "private lending" among the "unaudited" gold costs it did not convert,
  and says it "is not a blanket rewrite". That reads as a limit of that audit, not a decision that
  the leader lends his salary.

**Decision.** Loan Gold lends from the communal chest. A lender with no Treasury still uses his
gold.

**How.** Vanilla's loan effects pay from the lender's gold and repay into it, and they are not
copied. Instead:
1. `on_accept` advances the principal from the chest to the leader's purse
   (`kehillah_loan_chest_advance_effect`);
2. vanilla's `set_up_new_loan_effect` (or `increase_existing_loan_effect`) pays the borrower;
3. the purse is put back to what it was and the chest bears the difference
   (`kehillah_loan_chest_settle_effect`), and the loan story is marked `kehillah_from_chest`;
4. whatever a `kehillah_from_chest` loan pays back goes on to the chest: full repayment, Demand
   Repayment and Cut Losses through the override of `partially_repay_and_end_loan_story_effect`,
   and the Bond Chest's partial collections.

The principal is `kehillah_loan_gold_principal_value`: vanilla's `gdp_loan_principal_value` with
the chest in place of the lender's gold. It clears the borrower's debt when the chest can, and is
otherwise vanilla's standard sum.

**Not changed.**
- **The loan contract and the royal loan** (`kehillah_community_lend_effect`) still lend from the
  leader's purse. Their gates are in `common/task_contracts/kehillah_task_contracts.txt` (lines 560
  and 565, `gold >= kehillah_loan_principal_value`), outside this pass's files. They have the same
  problem as Loan Gold had and need the same change.
- **AI leaders.** Their gate is still `gold > 500` of their own, which they never have. So AI
  communities do not lend, as has been true since 2026-12-05. Letting them lend from the chest
  changes every AI community's economy and should have a soak first.

## 2. Who may borrow

**Found.** Only a ruler at or below −25 gold could borrow, and there was none in the Empire in
1066 to 1068.

**What the spec says.** The lending record calls the borrower "an indebted landed ruler" and says
"each other piece is vanilla's". The gate was vanilla 1.21.0.3's. Vanilla 1.21.2 has since widened
it (`gdp_loan_money_eligible_borrower_trigger`): a ruler in debt, **or** a warlike ruler short of
war funds and at peace, **or** a building-minded ruler short of gold.

**Change.** Loan Gold uses vanilla 1.21.2's three cases, with vanilla's tooltips, and the
acceptance breakdown gains vanilla's four reasons for a solvent borrower. An AI lender still lends
only to the indebted.

**Open.** A solvent borrower is lent vanilla's standard sum, a few hundred gold for a count. A
young community's chest will not cover that. If lending should be reachable early, the sum needs
its own smaller value; that is a balance decision and was not made here.

## 3. The interest choice

**Found.** The window always read "Interest Free", and the breakdown listed the free and the open
reason together.

**Cause.** A send option's flag is a boolean scope that exists whichever option is chosen. The
interaction tested `exists = scope:free`, which is always true. Vanilla tests `scope:free = yes`.

**Change.** Every test is now `scope:free ?= yes` or `scope:open ?= yes`. The `?=` keeps the
no-option case (an AI send, `run_interaction`) quiet.

**Also.**
- "Our lending table is well known" showed no number because its text lacked `$VALUE$`. Added.
- The extra the lending table and the Pledge Chest add to an open-interest loan was applied out of
  sight. The window now has a line for it, with the amount, through `custom_description`.

## 4. The error flood

**Found.** 3,072 "Failed to fetch variable for 'kehillah_charter_cache_lending'" while the window
was open.

**Cause.** `kehillah_charter_forbids_interest_trigger` guarded its reads with a `has_variable`
line in the same AND. An option's `is_shown` and a tooltip evaluate every line.

**Change.** The reads sit behind `trigger_if`, with `trigger_else = { always = no }`. The result
is the same: no charter term, no restriction.

## 5. Repayment (no bug; nothing designed)

**Found.** In 21 months the debtor neither repaid nor defaulted, and the Debtor Roll showed no
date and no actions.

**That is how vanilla loans work, and the mod adds no schedule.**
- A loan has no term and no default.
- The debtor repays through `repay_loan_decision` only when he holds the whole sum. The AI looks
  at it every 24 months. The debtor owed 281 and held 8 to 29.
- The lender may use Demand Repayment only once the loan is two years old. The test stopped at 21
  months.
- The Bond Chest (or the Ne'eman's Keep the Pledge Chest) collects a share each quarter from an AI
  debtor with 10 gold or more. Neither was in place.
- The Debtor Roll is vanilla's panel. Vanilla's has no actions, and its second line ("Loan age")
  never shows, because nothing in vanilla sets the variable it reads.

**One display change.** A new loan now sets that variable on the debtor for two years, and the
mod's text for the line reads "Repayment can be demanded from <date>". After that date the line is
gone and Demand Repayment is on the debtor's right-click menu.
- This borrows vanilla's variable name `years_since_loan` and replaces vanilla's text
  `DOMICILE_WINDOW_BOOKMARK_DEBTORS_AGE`, because this pass could not edit
  `gui/window_domicile.gui`. The cleaner form is a line in `hbox_debtor_item` that reads the loan's
  own `demand_cooldown`.
- The variable is one per debtor. A debtor with two loans from the community shows the newer date.

### Proposal (not built)
1. **A Demand Repayment button on each Debtor Roll row**, shown once the loan is two years old,
   and a "can be demanded now" state for the date line. GUI only.
2. **The important action.** Vanilla raises "Demand Repayment" for any lender once the wait ends.
   Check in play that its button opens the Kehillah interaction and not the merchant-only one.
3. **Instalments.** A debtor who cannot pay the whole sum pays nothing. A yearly payment of a
   share of his income, for community loans, would make lending a visible return. The Bond Chest
   already does this as a building; the question is whether a plain loan should do a weaker form
   of it. This is new design.
4. **A term.** Vanilla has none. A due date, with repudiation or the host's courts after it, is
   the pillars spec's E1 ground and should be decided there.

## 6. Files

- `common/character_interactions/kehillah_lending_interactions.txt`
- `common/scripted_triggers/kehillah_banking_triggers.txt`
- `common/script_values/kehillah_banking_values.txt`
- `common/scripted_effects/kehillah_community_loan_effects.txt`
- `common/scripted_effects/kehillah_loan_repay_override.txt`
- `events/kehillah_banking_debug_events.txt` (new probe `kehillah_banking_debug.3`)
- `localization/english/kehillah_lending_l_english.yml`
- `localization/english/replace/kehillah_debtor_roll_l_english.yml` (new)
- `common/script_values/kehillah_loan_interest_rate_override.txt` (new, second pass)
- `events/kehillah_loan_events.txt` (second pass)

## 7. Live checklist

Worms 1066, a test save.
1. Give the chest gold (`add_treasury`), leave the leader's gold alone. Right-click a warlike or
   building count in range: Loan Gold is offered, with no "must have less than −25" failure.
2. Switch between the two options. The owed line changes between "Open Interest" and "Interest
   Free", the amounts differ, and the breakdown lists only the chosen option's reason. With a
   staffed Bankers' Row, "Our lending table is well known" has a number and the better-terms line
   shows.
3. `error.log` after hovering both options: no `kehillah_charter_cache_lending` lines.
4. Send. The chest falls by the principal; the leader's gold is unchanged.
   `event kehillah_banking_debug.3` logs "lent from the chest", "held by the community" and the
   chosen instrument.
5. The Debtor Roll row has the line "Repayment can be demanded from" and a date two years on.
6. `event kehillah_debug.40` (the county holder repays, so make him the debtor for this step): the chest rises by what was owed; the leader's
   gold is unchanged; the toast has "The gold goes to the communal chest".
7. Put a ruler below −25 gold with a chest that covers it: the principal is his debt plus a
   little, as before.

## 8. Second pass, after the first live test (2026-12-18)

**Status:** BUILT UNATTENDED 2026-12-18, source-read only. The first live test passed the loop
(interest toggle, the chest pays and is repaid, the probe, the roll's date line) and found five
follow-ups. This section supersedes the "Also" bullet about a better-terms line in section 3.

1. **One figure for the debt (design decision).** The window and toast promised 412; the roll and
   the repayment were 433. The lending table's and Pledge Chest's better terms were added to the
   debt after vanilla had already stated it. They are now part of the interest rate that vanilla's
   loan effects read: an override of `gdp_loan_open_interest_rate_value`
   (`common/script_values/kehillah_loan_interest_rate_override.txt`), vanilla's 0.25 plus one
   marked addition for a Kehillah lender. The sum is as before, vanilla's rate compounded with
   the community's terms, except that it is no longer rounded on its own. Vanilla's "will owe"
   line, its toast, the roll and the repayment now read one number. The separate better-terms
   line, and its missing `_global` text, are gone. Where the community's terms apply, the
   open-interest option uses a text of its own that states no rate.
   - This applies to every open-interest loan a Kehillah leader makes, the loan contract included.
   - A loan the leader comes by later (inherited, transferred) is no longer raised on adoption.
2. **The repayment reward runs outside the toast.** The 1,650 errors came from the household
   refresh being drawn as the repayment toast's tooltip: a tooltip does not run `set_variable`, so
   the refresh read variables it had not set. The reward now runs from a hidden event
   (`kehillah_loan_challenge.0900`). The household reward is kept for chest loans: it is the
   lending-table households' share, the old ledger's Prosperity reward.
   - The same errors will appear wherever `kehillah_household_refresh_effect` is called inside a
     toast, message or shown option. That is a matter for the business files, not for lending.
   - The Quarter gaining buildings is the refresh doing its ordinary work; the quarterly pulse
     runs the same refresh.
3. **A notice on repayment.** Vanilla's override does send the lender a "Loan Repaid" toast. The
   test did not see one, and source reading does not say why. A chest loan now also sends the
   leader a message, "A Loan Repaid".
4. **The roll's date line is shorter** ("Due <date>"), so the location beside it is not cut off.

**Live checks for this pass.**
1. With a staffed Bankers' Row, lend at open interest. The window's "will owe" figure, the toast,
   the Debtor Roll's "Owed" and the sum the chest receives on repayment are the same number. No
   "missing localization" text.
2. `event kehillah_debug.40`: `error.log` gains no `kh_business_remainder` or `ke_tax` lines; the
   message "A Loan Repaid" arrives; Greatness still rises.
3. The roll row reads "Located in <place>" in full, with "Due <date>" beside it.

## 9. Playtest pass 12 (Fustat 1178), 2026-12-19

**Status:** BUILT UNATTENDED 2026-12-19, source-read only.

- **Blank amounts.** Vanilla's Loan Gold texts name no sum: "a Loan of", then the gold icon and
  the word. That read as a missing number. Loan Gold now has its own description and option
  texts with the principal in them, and its own wording for the two "short of gold" conditions.
- **Where it sits.** `common_interaction = yes`, as vanilla's, so it is in the main list.
- **Who may borrow (not changed; a design choice).** A ruler in range who is in debt (−25 or
  less), or has the warlike AI personality, no Treasury, a war chest not yet full, and is at
  peace, or has a builder AI personality, no Treasury, and less than about a year's income in
  hand. Nothing in this mod excludes the host. A host with gold in hand and neither personality,
  or with a Treasury, is not a borrower under vanilla's rules. Options:
  1. the host and his liege may always borrow when they hold less than the principal;
  2. drop the personality tests, so any ruler in range short of a year's income may borrow;
  3. admit rulers with a Treasury, testing the Treasury where vanilla tests gold.
