# Missing foundational works and requested dealers

**Status: SOURCE BUILT 2026-12-08, main worktree; four regression checks pass;
live checks UNRUN.** Implements Daniel's requested bridge between the scholarly
acquisition unlock and ordinary book buying. Amends section 7.5 of
[book contracts and demand](../spec/2026-12-07-book-contracts-and-demand.md).

## Player flow

- Missing Foundational Works opens the Library, with its missing titles and
  **Seek a Book Merchant** action. The same action is in Community Decisions.
- No perk or court office is required. Sending word is free, takes about three
  months (91 days), and can be done once a year. Purchases use the existing dealer
  event, its prices, haggling and communal payment; nothing is charged upfront.
- A requested visit always offers a missing foundational work when another
  registered library holds an eligible surviving copy. The selection scans the
  full missing-foundations list, including Tanakh volumes, rather than the five
  titles displayed in the alert. It obeys the alert's circulation and standing
  conditions. Other stock retains the existing rules. Unsolicited dealer visits
  keep their 75% foundation preference.
- The Library shows an outstanding request, and the missing-foundations alert
  pauses while one is pending. A request belongs to the community title, so it
  survives succession. The delayed event delivers to the current holder. The
  yearly library pass recovers a request if the original event recipient died,
  or the community could not receive the dealer (imprisoned/minor holder,
  sealed library, or another open visit). A repeated delivery does nothing.
- If there is no eligible stock, a player receives an explanation; no payment
  has occurred. There is no promise to recreate a lost work or make a scarce
  copy affordable. The annual request cooldown still applies.
- Scholarly acquisition actions and Acquire a Foundational Work are hidden until
  Scholarly Circles or an employed Keeper of Books unlocks them. Temporary
  restrictions remain visible once the capability is unlocked. Landed Jewish
  rulers retain their previous exemption. AI Kehillah leaders use requests when
  lacking the unlock and with enough funds to consider buying a book; their
  direct acquisition decision now requires the same unlock.

## Scope of this bridge

The conservative first implementation reuses dealer visits. It does **not**
implement the broader spec's native merchant/adventurer contracts, escrow,
budget/leaning selector, search challenges, fraud, or new demand-model effects.
Those remain proposed. The dealer selection already falls back to the library's
travelling specialist if no merchant house can supply the visit. This is an
explicit interim route, avoiding a dependency on native contract runtime behavior
for basic foundational-book replacement.

## Verification

`python scripts/test_kehillah_book_requests.py` passes four cross-system checks:
generator reproducibility and unlock coverage for all 195 catalog works; alert
and Library routing; durable request state and payment separation; full-list
foundation selection without duplicate stock.

xTiger baseline: 0 fatal, 1049 errors, 2136 warnings. These include known 1.21
tokens unsupported by this 1.20 validator. Final validation has identical counts
and no changed diagnostic blocks relative to baseline. No live check is claimed: xTiger game-control tools are unavailable
in this session. No game was launched or controlled.

## Live checklist

1. Restart CK3 with the mod. As a Kehillah leader lacking both scholarly unlocks,
   click Missing Foundational Works: it should open the Library, with the missing
   titles and Seek a Book Merchant. Both per-work scholarly buttons and the
   foundational acquisition decision should be absent.
2. Request a merchant. No funds should leave the chest. The Library should show
   the pending request, with duplicate requests blocked and the alert paused.
3. Wait about three months, or run `event kehillah_book_request_debug.2` after
   `event kehillah_book_request_debug.1`. A dealer should arrive with a missing
   foundational work if an extant copy exists. Buy it: pay exactly once from the
   chest, receive one copy, and update the missing list. Repeat `.2`: no new visit.
4. Test a missing work beyond the alert's fifth slot, a missing Tanakh volume,
   a banned work, an unwritten work, and a work with no surviving copy. Only
   eligible extant foundations are guaranteed. Check all stock slots differ.
5. Add the perk or appoint the Keeper of Books: scholarly actions should appear.
   Remove both: they disappear, while merchant requests remain available.
6. Request, save/reload, then change the community holder before delivery. The
   request should remain on the title and deliver to its current holder. If the
   scheduled event was lost on death, the next annual library pass recovers it.
7. Request while funds are low, refuse purchases, and check that no money leaves
   the chest. Test an empty supply: the explanation event should appear.
8. Run `event kehillah_book_request_debug.3` for pending/stock state and compare
   the game's error log with its pre-test baseline, including after UI hovers.

## Publishing

Changes remain in the shared main worktree. Local Git metadata writes are denied
(`.git/FETCH_HEAD: Permission denied`), and GitHub integration tree creation returned
403 `Resource not accessible by integration`. No branch, commit, or PR was created.
Unrelated ongoing work was preserved.

## 2026-12-09 correction: native navigation and compact Library controls

**Status: SOURCE FIXED; five regression checks pass; live recheck pending.**
Daniel reported that clicking the alert did nothing and that the Library's new
text block and wide immediate-action button overwhelmed the shelves.

The human game's error log identifies the navigation fault:
`Reading a non-interface effect 'scope:actor' in forbidden area` at
`kehillah_library_foundation_actions.txt`. Installed vanilla's
`common/important_actions/_important_actions.info` explicitly permits only
interface effects in an alert click. The previous character-variable bridge was
therefore rejected before it could open the Library. xTiger did not catch this.

This supersedes the earlier alert destination and Library presentation:

- The alert opens **Seek a Book Merchant** with the native decision-detail
  interface effect. Its availability uses the same request trigger as the
  decision, so an outstanding request, annual cooldown or another open dealer
  visit does not advertise an unavailable action.
- The Library has one 40-by-28 book shortcut alongside the existing shelf-tab
  controls. It opens the same native decision and requires its confirmation.
  It performs no request effect itself. This follows the installed native
  `window_military.gui` decision-link pattern already used by the mod.
- A small exclamation mark indicates missing foundations; an ellipsis indicates
  an outstanding merchant request. Missing titles and request status appear only
  on hover. The separate text block, explanatory paragraphs and wide button are
  removed. The shelf's own captions and gaps are preserved.

Recheck after restarting CK3: click the top-bar alert and the book shortcut, then
confirm that both show the merchant decision without posting a request. Confirm
once there; return to the Library and hover the pending marker. Its detail should
appear in the tooltip without pushing the shelves down. Check that the earlier
forbidden-effect error does not recur. Runtime/rendering are not claimed as passed.

Validation for the correction: five regression checks pass. xTiger remains at
0 fatal, 1049 errors and 2136 warnings, with no new or changed diagnostic blocks
against this session's pre-edit baseline. `git diff --check` passes on the changed
code. No live game was controlled; the reported click failure was diagnosed from
the human game's existing log.

## 2026-12-09 header menu

**Status: SOURCE BUILT, five regression checks pass, live rendering pending.**
Daniel approved replacing the three shelf-row utility icons with a header menu,
using the exact labels **My Studies**, **All Known Books**, **Acquire More Books**.

`gui/kehillah_library_menu.gui` defines the shared header toggle, status hover,
and menu overlay. Both the standalone Library and attached domicile Library
instantiate it. The menu is the host's last child so it draws over the shelves
without reserving space, following the ledger's existing menu/backdrop pattern.
Clicking outside the menu within the Library closes it. Closing either Library
also clears its menu; the attached and standalone hosts use distinct GUI flags.

My Studies opens the player's existing Learning window; All Known Books opens
the existing Sefarim ledger; Acquire More Books opens Seek a Book Merchant for
confirmation. Acquisition is shown only for the player's own supported library,
while My Studies continues to refer to the player when viewing another library.
Missing foundations and pending requests have a small indicator beside the menu,
with the existing details on hover. They do not introduce an extra content row.

The shelf-tab row now contains only the three equally expanding genre tabs.
Their minimum combined width falls from 560 to 428 pixels. The attached pane
retains its native 600-by-690 frame and original position, avoiding the previous
utility controls' excess minimum width. Its header title leaves room for the menu.

Verification: five regression checks pass, including labels, both host hookups,
three genre-only tab buttons, tooltip-only status and acquisition confirmation.
xTiger totals equal the session baseline (0 fatal, 1050 errors, 2136 warnings);
new diagnostics are checked separately from shifted source-line references.
Live testing is unrun because no CK3 game-control tools are available in this
session. Check menu placement, tooltip hit areas, sidebar alignment, all three
destinations, outside-click dismissal, and separate attached/standalone state in CK3.

## 2026-12-09 native fulfillment replaces the interim request

The scheduled-dealer bridge is superseded for new requests by
[native book contracts](2026-12-09-native-book-contracts.md), approved by Daniel.
That implementation records actual posting/deadline dates, reserves and refunds
public funds, and supports native merchant/adventurer fulfillment. Existing free
requests are honoured once without charging them. The compact Library menu and
status hover remain. Live native behavior is not yet verified.
