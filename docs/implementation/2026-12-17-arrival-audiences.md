# Newcomer audiences and refugee livelihoods

**Status: SOURCE BUILT 2026-12-17; six source regression checks pass; runtime and rendering checks BLOCKED.** Requested by Daniel after Nechunya of Córdoba was offered to Fez with the impossible recommendation “Mikvah Attendant.”

## Design

Supersedes the notification-only introduction and immediate roster acceptance in
[Newcomers and the roster](../spec/2026-12-08-newcomers-and-the-roster.md).
The quarterly recruitment conditions, migration sources, fares and roster expiry
are retained. Arrival is still an offer until the player accepts it.

New offers open **A Place for a Family**. Its reason is derived from the actual
saved source: unemployment beyond the source community's support allowance,
ordinary voluntary migration, travelling, or a newly generated family. It does
not imply a pogrom for an ordinary migrant. Up to three suitable vacancies are
selected by the candidate's personal aptitude, retaining catalog order on ties.
Each job option admits the family and appoints its named adult to that post.
Tooltips name that adult and show aptitude. Two further choices welcome without
a job or leave the offer on the roster for later. The roster button is now
**Meet them**, opening the same audience even without a vacancy or travel funds.

No-work prose distinguishes all posts being filled from vacancies the candidate
cannot hold. Welcoming without employment is an explicit choice even when the
quarter has become crowded; the ordinary population/support rules still apply.
Host settlement permission, live offer validity and the appropriate passage fare
remain required. A crowded source retains responsibility for the fare.

Refugees retain their existing pogrom-origin shelter event, choices and costs.
After shelter is granted, each available adult in the accepted band receives a
**A Livelihood after the Flight** audience, with the same suitable job choices.
Its final option leaves that adult sheltered without assigning work. Children,
incapable people and already occupied adults do not receive employment audiences.
The band is already admitted: declining employment neither expels anyone nor
charges the passage again. These audiences describe employment for each adult,
not a household-wide assignment. Large bands can produce multiple audiences.

## Eligibility and state

`scripts/kehillah_arrival_audiences.py` reads native `valid_position` and
`valid_character` rules for every role in the employment catalog. The preview
retains sex, faith, clerical doctrine, building and other native conditions;
court membership is the sole deferred condition. It additionally requires an
able adult worker, no existing occupation and no post commitment. Prospective
employer and employee scopes are supplied for the native rule bodies. This
scope behavior remains part of the pending engine probe.

`scripts/kehillah_newcomers_ui.py` uses these previews for best fit and per-post
aptitude, fixing the male Mikvah Attendant recommendation in the roster as well.
Run the audience generator after position generation, then the newcomer UI
generator. The best job plus two distinct alternatives are cached for display.
Options recheck suitability, and the appointment itself rechecks the actual
native `can_be_employed_as` condition and vacancy after settlement. No existing
worker is replaced. A family is removed from its roster slot by identity after
admission, so an expired or reused slot cannot cause another family to move.

AI communities retain their existing automatic roster admission behavior; these
new audiences are for player leaders. Existing saves can use **Meet them** on
an already listed offer after reloading scripts; restart is recommended to load
all new event and trigger definitions.

## Verification

- `python scripts/test_kehillah_arrival_audiences.py`: six checks pass. They
  cover native-rule preservation across the catalog, gender and clerical
  restrictions, appointment guards, no-job welcome, roster reopening and refugee
  integration, and generated-output freshness. They are source checks, not an
  engine simulation.
- xTiger baseline: 1,070 errors, 3,292 warnings, 156 tips, 37 untidy reports.
  Its installed 1.20 validator reports a detected 1.21.2 game version, so the
  large existing baseline is retained rather than patched speculatively.
- First post-change xTiger run: the same 1,070 errors; no report in the new
  arrival files. Eight additional warnings were elsewhere in the concurrently
  edited checkout.
- Final xTiger run: 1,071 errors, 3,309 warnings, 156 tips, 37 untidy reports.
  No diagnostic references the arrival/newcomer implementation. The new error
  is an unrelated `divider_line` GUI field in the concurrently edited study
  result widget; additional warnings concern concurrent study-flow localization
  and widgets. Those files were not changed by this unit.
- [Terra live attempt](../testing/2026-12-17-arrival-audiences-live-check.md):
  process ownership query denied and no CK3/xTiger control tools exposed. No
  game was launched or controlled; all runtime checks remain pending.

Console probes on a disposable test game: `event kehillah_newcomers_debug.2`
creates a normal roster offer, `event kehillah_arrival_debug.1` reopens slot 1,
and `event kehillah_arrival_debug.2` logs reasons and eligible work for all three
slots, including a male-attendant regression assertion. Also test accepting a
real refugee band, an eligible female attendant, job assignment after admission,
all vacancies filled before answering, an expired/reused slot and a family
welcomed without work. Inspect the error log against the boot baseline.

## Publication

Implementation remains in the shared master checkout to preserve the running
mod mount and concurrent uncommitted work. Local `git fetch origin master`
failed because `.git/FETCH_HEAD` is read-only. The GitHub connector confirmed
remote master matches local HEAD (`de45e811`) but denied creation of
`codex/newcomer-audiences-2026-12-17` with HTTP 403, “Resource not accessible by
integration.” No branch, commit, push or PR was created. This is a publication
block, not a request to discard or bundle the other changes in this checkout.

## 2026-12-18: text and tooltip pass (Daniel)

The event is now **A Place in the Quarter**. The newcomer comes in person, and a
second paragraph (KehillahArrivalCompany) names who would really travel along:
spouse, children, a family to follow, or no one. The fare line left the prose.

Admission and appointment now run inside hidden_effect, because previewing them
listed every wage and tax recalculation in both courts.
kehillah_arrival_admit_tt_effect shows the real consequences instead: who joins,
who pays the fare, and the grateful leader's opinion. Source checks pass and
xTiger reports nothing on these files; not yet seen rendered in game.

### 2026-12-18 fix: the newcomer moved in without the post

Frieda joined Troyes but got no post, and her roster entry stayed, greyed out.
The log showed kh_note_head pointing at her old leader, Zvi, after the move:
kehillah_household_refresh_effect kept its kh_ref_seen list between two
communities refreshed in one chain, counted Goslar's ruling house as a new
Troyes family, and repointed kh_note_head. The refresh now empties its list and
restores the caller's kh_note_head, and admission re-saves the newcomer.

Aptitude in the option tooltips is now a word, with the calculation on hover.
The hover text reads the player's kehillah_arrival_candidate variable, so
refugee audiences now come one at a time. Not yet seen in game.

## 2026-12-19: dead offers; two posts, not three

Supersedes "Up to three suitable vacancies" above. In the 15-year test the post offers were shown
but could not be clicked in four audiences of five. An option's button is enabled by a second
evaluation of its trigger (`EventOption.IsValid`), and each offer's trigger ran the whole candidate
trigger again, with its temporary scopes. The offers now read only the ranking stored in
`immediate` and whether the post is still empty; the appointment still checks the native rules.
An audience offers the best post and the next best (`OFFER_VARS` in the generator), so the window
has at most four options. The cause is inferred from source, not proved in game. The generator
again reproduces the event file. See
[the everyday-events doc](../spec/2026-12-19-everyday-events-memory-and-pool.md).
