# Native book contracts

**Status: SOURCE BUILT 2026-12-09; automated script/accounting checks pass;
live contract, travel and rendering checks UNRUN.** Daniel explicitly requested
"Please complete the whole contract flow". This replaces the interim scheduled
dealer request described in
[the earlier acquisition flow](2026-12-08-book-acquisition-flow.md) and implements
the fulfillment flow in sections 3-6 of
[book contracts and demand](../spec/2026-12-07-book-contracts-and-demand.md).

## What the player does

**Acquire More Books** opens **Seek Books Through Merchants**. Confirming opens
budget selection (modest, generous or lavish), followed by a preference: any
worthwhile work, community demand, rare works, or the yeshiva's teaching. Cancel
either setup event without paying. Posting the final notice reserves its budget
from the communal chest. This is refundable purchasing money, not a posting fee.

The native `kehillah_book_supply_contract` is offered to eligible player merchants
and adventurers in range, then a bounded nearest AI pool: up to three Jewish
houses, three further houses, and three camps. The contract names the community
and displays its reserved budget. Each candidate receives a native owned contract
at the community's province. The first acceptance claims the shared notice and
invalidates the competing offers. Existing AI offers can be reconsidered; newly
eligible candidates are offered the notice on subsequent quarterly checks.

A player taker follows two search events. Estate sales and copying test Learning;
dealers test Stewardship or Intrigue; court negotiation tests Diplomacy. Copying
takes longer but guarantees at least some progress. Native duel tooltips show the
checks. The AI rolls its search in script. After searching, a player may describe
the copies honestly, conceal wear, or pass off a false text. Delivery uses native
travel to the community's current seat, with an arrival callback and a cancellation
callback; an already-present taker proceeds without another journey.

At delivery, the existing dealer event presents a haul of up to four works:

- Poor/fair/excellent results govern quantity, condition and the reach of the search.
  Two copies are offered at low quality, three from quality 2, four at quality 4,
  subject to actual eligible supply.
- A missing foundational work is offered first whenever an eligible surviving copy
  exists. This uses the complete current-rite list, including Tanakh volumes.
- Other poor/fallback stock is common and regional. Better searches reach scarce
  and distant books; an excellent search can contain at most one unrecorded find.
- Regional, in-demand, rare and yeshiva pools bias the selection without naming
  particular books. Leanings and AI personality affect the choices. Held, banned,
  unwritten and duplicate works are excluded; purchases revalidate ownership and rite.
- Existing rarity, standing, condition, specialist and origin prices apply. The
  taker's search determines the price adjustment; there is no second buyer haggle
  on a commissioned haul.

Each purchase uses escrow first and withdraws only the excess from the communal
chest. The option's tooltip separates these amounts. The seller receives exactly
the purchase price. When inspection ends, the unused reserve is returned and the
native contract completes, awarding 25-85 Prestige according to haul quality.
There is no second native gold reward. If the contractor delivered eligible books
but the buyer chooses none, the fee is 5% of the original budget, capped by the
remaining reserve. Empty supply, a dead seller and the fallback dealer do not
consume that fee.

## Expiry, interruption and public money

A notice is available for acceptance for 730 days. A taker who accepts receives
a separate 730-day fulfillment deadline, so accepting late does not immediately
expire their search. On timeout, imprisonment, death, abandonment or travel
cancellation, a thin travelling-dealer fallback inherits the reserve. There is no
second deposit. The library reuses its travelling dealer; it does not generate a
new character for every failed contract. If no purchase is made, fallback funds
are returned in full.

View Book Contract shows the posting date, notice deadline, budget, remaining
reserve, spending, contractor and (after acceptance) delivery deadline. It can
cancel an open, accepted or fallback-awaiting notice and refund the remaining
reserve. Delivered books can be reopened for inspection. The Library header has
a small contract-scroll indicator with these details on hover; clicking reviews
the notice. The menu changes from Acquire More Books to View Book Contract while
a request is outstanding. There is no permanent paragraph or status row above
the shelves.

All money and notice identity live on the library title. The current holder
receives delivery and refunds. Open employer-bound offers are reissued after
succession. If neither the current holder nor a living original poster can receive
a refund, the reserve remains on the title in a recovery state. A yearly global
registry check supplements quarterly holder checks.

Every notice has a monotonically increasing serial. Search, travel and expiry
callbacks compare their captured title and serial with the current job. An old
callback cannot advance a later commission. Closing clears the pending flag and
zeros escrow before native invalidation callbacks run, preventing fallback loops
and repeated refunds. Ordinary or console-forced dealer visits cannot consume a
funded notice's pending marker.

An existing free three-month request is honoured once as a zero-escrow legacy
request. It is not charged retrospectively and is not assigned a fabricated
historical posting date. New notices use the funded native flow.

## Dishonest delivery

Inspection compares seller Intrigue with buyer Learning. A detected deception
does not receive the false condition premium. If deception passes, the first copy
is priced as sound but actually fragile; a forged text is removed on later
exposure. The title records seller, work and a 180-day review deadline. Quarterly
checks expose it even if the original buyer died. A later suspicious delivery
also audits an older unresolved case before recording the new one, so it cannot
overwrite the older evidence.

Exposure costs seller Prestige and Piety and buyer opinion; a Jewish seller has
a 25% cherem risk. No punishment is applied to a dead seller. The fraud check and
these consequences still need an engine playtest.

## Source precedents

Checked against the installed CK3 1.21 files, rather than guessed API names:

- `common/task_contracts/_task_contracts.info`: owner/employer scope contracts,
  acceptance/continuation hooks and the native travel flag.
- `gdp_merchant_luxury_contract.txt` and its scripted effects: native contract
  search events and `start_travel_plan` arrival/cancel callbacks.
- `07_dlc_ep3_story_cycle_adventurer_ai_scripted_effects.txt`: storing the active
  contract object in a variable. Merchant code also stores paired contract objects.
- Native `task_contracts_l_english.yml`: `TaskContract.MakeScope.Var(...)` and
  employer/title bindings for descriptions.
- Native law/interaction localization: `GetCurrentDateWithDiff` for date display.

No game launch or UI control was performed in this session: the CK3 runtime tools
are unavailable. In particular, native acceptance, save persistence, travel,
contract-list visibility and behavior without Silk & Silver remain unverified.

## Automated checks and live probes

Run:

```text
python scripts/test_kehillah_book_contracts.py
python scripts/test_kehillah_book_requests.py
```

Eleven tests cover production financial-effect arithmetic, escrow/excess cash
conservation, fees, cancellation, successor refunds, retained unclaimed refunds,
repeated settlement, callback identities, generated catalog coverage, four stock
slots, Library navigation and acquisition confirmation. The financial harness
parses the actual script effects and substitutes native currency/contract boundary
operations; it is not a CK3 interpreter or evidence of live native behavior.

Console probes (on a community leader unless stated otherwise):

| Event | Probe |
|---|---|
| `kehillah_book_contract_debug.1` | Post a real 100-gold notice, create native offers, check actual communal debit; requires sufficient existing public funds. |
| `.2` | Log phase, public funds, budget, escrow, spending and serial. |
| `.3` | Cancel/refund and check actual public funds. Repeat to check idempotence. |
| `.4` | Present an excellent haul on an accepted job. **Skips search/travel; payment/UI probe only.** |
| `.5` | Force timeout and run fallback with the same reserve. |
| `.6` | As a merchant/adventurer, receive an open native notice. |
| `.7` | Buy stock slot 1 through production payment/copy effects. |
| `.8` | Close inspection. Repeat, then `.2`, to check settlement. |

Live checklist:

1. Post through the actual decision: all budgets, all leanings, insufficient funds,
   cancellation at both setup steps, repeated posting and the annual cooldown.
2. As a player merchant and then an adventurer, inspect the native offer's name,
   budget, destination and reward; accept; complete both searches; use native
   travel; inspect the buyer's haul and check the seller's actual receipts.
3. Decline every book, buy within reserve, and buy beyond it. Compare buyer cash,
   seller cash and escrow before and after every step. Check the exact fee/refund.
4. Let a notice expire untaken; cancel travel; abandon; imprison or kill the
   accepted taker. Confirm fallback, one reserve and one refund.
5. Change the community holder in offered, accepted and inspection states. Save
   and reload. Verify native references, public money and event ownership.
6. After cancellation, post again when eligible and run an old saved search,
   travel or expiry callback. The later notice must remain unchanged.
7. Check all four slots, no duplicates, missing foundations beyond the fifth
   display slot, scarce foundations, banned/held works, empty supply and the
   single-unrecorded-find restriction.
8. Test both kinds of deception: detection on arrival, successful deception,
   delayed exposure, buyer succession, seller death and a second fraudulent
   delivery before the first review deadline.
9. Inspect both Library headers: indicator, dates, status, contractor, menu,
   cancellation and reopening delivery. Compare error logs before/after hovers.
10. Repeat native offer/acceptance with Silk & Silver disabled. Source presence
    of merchant houses does not establish runtime DLC behavior.

Final xTiger comparison: baseline and final both report 0 fatal, 1050 errors,
2136 warnings, 37 untidy and 158 tips. No new diagnostic remains after ignoring
source-line shifts. Existing 1.21/version-mismatch findings are unchanged.
Both regression suites pass (6 + 5 checks); touched tracked files pass
`git diff --check`. This does not substitute for the live checklist above.

## 2026-12-16: acquisition eligibility correction

**Status: SOURCE FIXED; runtime tooltip check pending.** Seek New Books had an
explicit OR branch accepting `kehillah_bm_request_pending`, because its menu also
reviewed the current contract. Posting itself already rejected duplicate notices.
The decision now requires an adult, free leader, an open library, and the existing
`kehillah_lib_acquisition_free_trigger` (neither pending contract nor copy commission).
One localized line describes each library condition and another wraps the merchant/
Sofer alternatives, suppressing internal variable/list localization. The same entry
conditions guard the request effect and opening event. Review remains available
through the Library's dedicated Book Contract button.

Validation: contract accounting tests 6/6; request tests 4/5. The remaining request
test expects `tooltipwidget` inside the Library acquisition button, but the current
menu layout does not contain that structure; neither that GUI nor its test changed
in this fix. Live rendering is unrun. Git fetch failed because `.git/FETCH_HEAD`
is read-only in this session, so a feature branch, commit and PR cannot be created
here; the source changes remain in the shared checkout with unrelated work preserved.

Validator comparison: xTiger before/after totals are identical: 0 fatal, 1061 errors,
3261 warnings, 37 untidy and 156 tips (existing game-version baseline).

### Three-book presentation cap — 2026-12-17

**Status: SOURCE UPDATED; live rendering pending.** Supersedes the four-work maximum above: deliveries offer at most three works so the expanded descriptions fit the event. Poor searches still offer two; quality 2+ offers three. Excellent searches retain their condition and rarity advantages. The fourth purchase option and description are removed; old slot cleanup remains for save compatibility.

### Search fee and faster sourcing — 2026-12-17

**Status: SOURCE UPDATED; runtime checks pending.** Supersedes upfront purchase reserves for new requests. A fixed 5-gold nonrefundable search fee is charged only when the search instructions are confirmed. New escrow is zero; the selected book is paid from communal funds on arrival. Existing funded notices retain their escrow and refund accounting. With zero escrow there is no additional refusal fee. Search starts on acceptance: AI takes 14 days, player rounds 7 days (copying leads 14). Untaken notices fall back after 30 days; accepted jobs expire after 180 days. Native travel adds distance-dependent time. Sofer base copying remains 270/540 days. Arrival prose describes the apparent haul quality; deception can still conceal defects. Search quality no longer silently modifies prices; explicit Stewardship bargaining is available on commissioned deliveries too.

### Search posted from a hidden event; the named book reaches the merchants — 2026-12-25

**Status: BUILT and seen in the game.** The options of `kehillah_book_contract.11` and `kehillah_study_guidance.0002` ran the whole posting inside `hidden_effect`. An option's tooltip runs all of the option every frame, so resting the mouse on one wrote about 2,600 error.log lines a minute. The options now save their leaning and fire the hidden `kehillah_book_contract.13`, which posts the search. A test keeps the posting out of both events.

The study guidance request also lost its book. It saved the title with `save_scope_value_as`, which keeps numbers only, so merchants never searched for the work the player named. It is now saved as a scope.

Played: both options hovered for ten seconds each with nothing logged; 5 gold charged once; the leaning, the wait and the named book all set. Not played: a merchant taking up a named request and arriving with the book.
