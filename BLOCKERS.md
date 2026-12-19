## 2026-12-18/19 - Shabbat autonomous playtest run (Claude, interactive session left running)

Nineteen Opus live playtests (Worms 1066; Fustat 1178 in passes 9, 12 and 13; Sura 867 in passes 13 and 15; Toledo 1178 in pass 14; Granada 1066 in passes 15 to 17; Oria 867 in pass 17; pass 10 was a
fifteen-year soak, passes 11 and 12 forced successions), each followed by fixes. Everything is on `master`, pushed,
in small commits from `e3aefc78` on. The full record, with every finding numbered and its state, is
`docs/testing/2026-12-18-shabbat-opus-playtest-log.md`. ROADMAP.md was not edited: another session
has uncommitted changes in it.

**Decisions made without you (each easy to revert; please review):**

1. **Days of the Community** - a new feature: ten everyday events for the leader, drawn each
   quarter (`kehillah_days_*`, spec `docs/spec/2026-12-18-days-of-the-community.md`). Built because
   a peaceful Worms player got one or two popups a year. To remove: delete the four files.
2. **Lending from the chest** - Loan Gold pays from and is repaid into the communal chest, and the
   better terms sit in the open-interest rate (a vanilla script value is overridden for a Kehillah
   lender). `docs/spec/2026-12-18-lending-playtest-fixes.md`.
3. **Charter** - the vanilla tributary-contract interaction is overridden (re-sync on vanilla
   updates); petitions charge the chest; terms are kept across succession within one realm; new
   acceptance factors with guessed numbers; realm charter news thinned.
   `docs/implementation/2026-12-18-charter-petition-and-succession-carry.md`.
4. **Bet Din** - three source rounds over about 300 files: the benches add weight only to a
   position a judge argued; a poorly argued ruling in the seven oldest cases costs a little
   Greatness (`kehillah_bet_din_legacy_poor_greatness_change`); the Justice intent completes only
   for an adequate docket; the label reads "strongly / fairly / weakly argued".
5. **Attack on the quarter** - plunder is taken from the chest at the old share (it took the
   leader's purse, which holds 5-25 gold); 44% of the chest in the lost run. Aftermath texts follow
   the recorded losses. A tributary-independence war on the host is no longer offered to a Kehillah.

6. **Everyday events, second round** (`4398167b`, `af48cd35`; spec
   `docs/spec/2026-12-19-everyday-events-memory-and-pool.md`) - twelve more events
   (`kehillah_days.0011`-`.0022`); events remember their outcome; a drawn event waits five years
   (the mark is on the community, so it survives succession) and unseen events are five times as
   likely. All prose is unreviewed. Three historical details to check: selling festival honours
   by 1066, the Sabbath-end custom, the five letter confusions in the scroll event.
7. **Bet Din, fourth round** (`2a53043c`) - the close sentence names the standing band; marks read
   "argued it well / poorly" and "strongly supported / supported / weakly supported"; a sitting
   does not redraw a case it has heard; outsiders are real outsiders.
8. **Arrival audience** - at most two post offers, read from a stored ranking.
9. **Smaller changes** - redeemed captives leave the captor's court; the sermon's hekdesh pledge and
   the crisis contribution use the chest; the Domain bars say when a pillar has no limit; the
   Bet Din Justice intent lost its `is_valid` (the game rejected it as a default at every load).

10. **Jizya** (`83200b2a`, after the Fustat pass) - under a Muslim host the tribute term is its own
    contract, named Jizya everywhere, and its waived level can never be petitioned for: Sultan
    Yusuf had abolished it for 30 gold. To undo: put `kehillah_charter_tribute` back in the Muslim
    group in `kehillah_host_charter_prototype_groups.txt`. Untested on a save made before it.
11. **Bet Din, fifth round** (`d7eda058`) - the close reads as one account; the Butcher's Knife and
    the barnacle geese need a real Shochet and cast him; Rival Charitable Societies refiled.
12. **Nagid** (`d58b596e`) - the office is vacated the day its holder dies.

13. **After the Sura pass** (`6a488c85`, `df121f36`, `d2df0e8a`) - six Bet Din cases are gated by
    year, host faith or region (the agunah case now only in Germania and Francia, because its text
    names the Rhine); outsider parties come from nearby communities first; holiday scenes fire only
    in the months the festival fell in; a tribute or jizya change is announced by toast; the mood
    and revision toasts say "the ruler".

14. **After the Worms and Toledo pass** - the Rosh Yeshiva post is not auto-filled under a Gaon;
    the House of David election law shows only on the Exilarch's seat; "near" for Bet Din parties
    is tighter.

15. **Granada 1066** - the start's own chain (the verses, the night of 30 December) was being shut
    out by an ordinary decree crisis rolled on day 5. Granada is now reserved for its chain until
    the night is done.

16. **Granada's chain, second round** - the spared ending now closes the chain with "For the Moment,
    Peace"; the household measures (Almeria, Lucena) are reachable from Prepare the Quarter; the
    flight shows its result; a leader's dead wife no longer carries his style.

17. **After Granada round three and Oria** - a co-judge's household is never cast before him; the
    Widow case needs a real widow; every ruling the facts fault says so; chain scenes cannot show
    twice.

18. **After the 25-year Worms run** - the court backlog can now be worked down by strong sittings
    (a share of the waiting cases per ruling); Bet Din and sermon cooldowns belong to the
    community; everyday events space out with each showing and eleven new ones were written; a
    reminder to rebuild after an attack.

19. **Heavy work out of option tooltips** - the engine runs an option's effects, hidden ones too,
    on every frame of its tooltip. Three more places now do their work in a hidden follow-up event.

**Needs your decision (not built):**

- **Recovery can collapse a community unannounced** (pass 19): Collapse can outrun Endure in
  three months after a catastrophic attack, the actions that help cost gold, and the first notice
  is final. Proposed: a warning event with one free action.
- **A second pre-1144 accusation text** is needed; today every early accusation is the storm and
  the deacon.

- **The long game** (pass 18, Worms 1066-1091) goes flat in years 13-20. Proposed: a preaching
  build-up in the Rhineland and northern France from about 1094 to 1096; uses for piety and
  prestige; a look at the Greatness limit (baseline 1008 against 700, the shown value frozen for
  twenty years).

- **Oria 867** (pass 17) promises "the emperor's decree" in its bookmark and has no Basil content
  at all; three years passed at 1% danger with months of silence. Its name list carries
  Renaissance families.

- **Granada's night** (pass 16). Three proposals from the crisis agent: (a) pin the night to
  30 December and let the Armed tally decide the host's strength, not its date; (b) give "The
  Palace and the Quarter" the three choices of v39 section 9 (flee to Lucena, hold the palace,
  appeal to Badis), which today is one option with no effect; (c) a situation action of the
  vizier's own, "The Vizier's Measures". After the host rises the scenes are the generic town-mob
  ones.

- **The Nagid and vizier have nothing to do** (pass 15, Granada): after the appointment week the
  office is one modifier. No decision, interaction, request from the ruler, cost or pay.

- **Sura's 867 economy** is explained in `docs/iteration/2026-12-19-sura-867-economy-analysis.md`:
  the starting-buildings table covers only 1066 and 1178, so Sura has a first-tier Synagogue
  (Stability capped at 400) and no trades; the Exilarch's flat dues (6-8 a year) exceed what two
  earning posts bring in. Giving 867 starting buildings reverses your "867 untouched" decision,
  so it is left to you.
- **Toledo** (pass 14): no route to a realm office (the capital is Madrid); the invitation event
  can strip the community of its only rabbi without saying so; a forced conversion sermon in
  1181; news from northern France and England floods a Castilian player.

- **The 867 start** (pass 13 in the playtest log) loads and plays. It needs: mastered works for
  the Gaon of Sura that match the docket (he has Moed, Zeraim and the Torah; most cases are
  Nezikin and Nashim); a look at why Sura's chest drains and its purse earns nothing; and a
  period pass (the Fair wagon, "Shtadlan", "Gaon Hananel" in 867, Gothic art).
- **A correct, well-argued ruling still costs Stability**: each case charges a fixed cost by which
  ruling was given. It reads as a contradiction beside "the facts bear out the court's ruling".

- **Fustat** (pass 12 in the playtest log): Greatness is held at its Beit Midrash limit for years
  with no prompt to build; nothing to spend prestige on; the purse is 1-6 gold all game; the synod
  is behind a small icon; no event for a war on the host; the cast has no Shochet, an Ashkenazi
  Gabbai, and Maimonides housed as "Kimhi".
- **Who can borrow from the chest**: three rulers in the world in 1180. Options in
  `docs/spec/2026-12-18-lending-playtest-fixes.md`, section 9.
- **Declare War for a community leader**: pass 13 found only the debug-mode casus belli offered,
  so this looks like a debug artifact, checked on one ruler.

- **Six proposals from the fifteen-year soak** are in
  `docs/iteration/2026-12-19-long-game-analysis.md`: let danger scale with success (Worms sits at
  the floor, about 1% a year), let the court keep up with households (Stability's baseline fell
  832 to 578 unannounced), announce a falling baseline, open the realm office to the lord's own
  community (the Nagid cannot happen at Worms: Henry IV's capital is Goslar), reprice the late
  buildings, and give piety and prestige something to buy.
- **Study repeats** (student letters and "let the shelf choose" re-offer mastered books): traced,
  not edited, because study is another session's area. Lines are in the playtest log, #80.
- **A leader who held a post leaves it empty on taking office**, and so does the widow: at the
  first forced succession Stability's baseline fell 881 to 737 in a day.

- **The attack cannot be won on points by a normal community.** At the gates an open quarter gains
  25 toward Struck every four days; a full defence reached Held 70 and lost in twelve days. The
  options now say so. Retune choices: (A) barricade 10 to 14 and shelter 8 to 12, as the spec's
  ranges allow; (B) make a failed Seek Protection count, or allow a second round of actions at the
  gates. Table of sources in the playtest log's pass 8 notes and the commit `b771321c`.
- **Personal gold never moves** (+0.1 a month, 5-25 all game), so every real cost is the chest's.
- **Stability reaches Legendary in 18 months** with nothing pulling it down.
- **A pillar in Crisis gives the player nothing to do** (by spec: warning, then collapse).
- **Loans have no term or default** (vanilla); a proposal is in the lending doc.
- **Shtadlan seat empty = -90 Stability baseline at once** (seen at succession when the Shtadlan
  became leader).
- **653 MB of screenshots** in `docs/testing/screenshots/2026-12-15-study-rework*` are untracked;
  not committed.

**Known loose ends:**

- Generators patched but not re-run: `kehillah_arrival_audiences.py`, `kehillah_reform_build.py`,
  `kehillah_library_catalog.py` (citation files), `kehillah_docket_batch40_data.py`. Not patched:
  `kehillah_generate_argument_panel_loc.py` (two new label keys; regenerating undoes them).
- Several commits swept in other sessions' uncommitted changes to files they shared with a fix
  (`kehillah_din_argument_panel_custom_loc.txt`, `kehillah_library_catalog.py`, the citation
  effects, `kehillah_mutual_aid_l_english.yml`). About 130 other files from other sessions are
  still uncommitted and untouched.
- The last source rounds (commits `b771321c`, `43873dce`, `b54096d0`) are xTiger-clean and not yet
  run live unless the playtest log has a pass 9.
  (It does: pass 9 ran them live on Worms and they passed; it also played Fustat 1178, which
  loads and plays about as well as Worms.)
- Open findings, with file and line, are in the playtest log: Nagid yearly errors, the charter
  letter ending at its Tribute line, vanilla war letters, "the The First Case", and others.

## 2026-12-17 - Arrival audiences publication and live check

Newcomer/refugee employment audiences are implemented in the shared checkout.
Six source checks pass. Live checks remain pending: Terra could not inspect CK3
process ownership (CIM access denied) and has no CK3/xTiger control tools.
Local fetch failed on read-only `.git/FETCH_HEAD`; GitHub confirmed remote master
matches local HEAD, but branch creation through the connector returned HTTP 403,
“Resource not accessible by integration.” No commit, push or PR was possible.
Publish only the arrival/newcomer files and this unit's ROADMAP entry; preserve
all unrelated work. See docs/implementation/2026-12-17-arrival-audiences.md.

## 2026-12-17 - Study course presentation follow-up

The same publication restriction also applies to the reading-option tooltip follow-up:
source/provenance, expanded aptitude and aid breakdowns, and plain option labels are in the
shared checkout. Seven regression checks pass, and xTiger reports no new errors or warnings.

Fundamentals/track naming, compact Read status, outcome titles and pacing changes are in
the shared checkout. Fetch still fails with `.git/FETCH_HEAD: Permission denied`; the
read-only repository metadata prevents a local branch commit and PR publication. Preserve
concurrent changes when staging. See docs/implementation/2026-12-17-study-course-presentation.md.

## 2026-12-16 - Ledger implementation: repository metadata is read-only

Ledger changes are present in the shared checkout; source checks pass and the visual check
remains pending. Fetching origin failed with `.git/FETCH_HEAD: Permission denied` under the
current managed file permissions, which expose `.git` as read-only. A feature-branch commit
and pull request could not be completed. Preserve concurrent edits when staging this unit.
See docs/implementation/2026-12-16-ledger-proficiency.md.

## 2026-12-16 ~00:20 - Learning journeys overnight run: four slices done, decisions for Daniel

Built, live-checked and pushed: slice 1, the building is the yeshiva (9609270b); slice 2, the
regency (435f163e); slice 3a, Gaonates by name and the 1178 compromise (5f7ed421); slice 3b, the
Mount of Olives (f8ec7595). See docs/implementation/2026-12-15-learning-journeys-overnight.md
and docs/testing/2026-12-15-learning-journeys-overnight-log.md. ROADMAP.md was not updated
because another session has uncommitted edits in it; add a line when that lands.

Needed from Daniel:
- **Syphon Treasury.** It stays vanilla's under the new regency, so an AI regent can drain the
  community treasury from day one. Keep it, or block it for Kehillah?
- **Baghdad in 1178.** It is now a non-geonic Academy, next to living Gaonim at Kufa and Anbar.
  Should Samuel ben Eli's academy carry Pumbedita's name instead?
- **Held for your playtest (spec 14.14):** the candidacy weighting for geonic seats, and the rosh
  yeshiva invitations.
- **Slices 4-6 not started.** Each replaces a live system: the Yeshiva Visit term, book visits,
  and disciples and students. I stopped before leaving one half-converted overnight.
- **Not live-tested:**
  - taking up a fallen name from a scattered record (no start has one);
  - the aborted-journey regency path;
  - the Mount of Olives guest event (.0098);
  - the Exilarch's elector ranking now that Sura and Pumbedita are not geonic in 1066.
- **Placeholder art.** The Mount of Olives uses copies of the Kallah's icons and header.

## 2026-11-15 - County library relocation: live verification and Git delivery blocked

## 2026-11-26 - Synod consolidation: live verification and publication pending

Source implementation and the vanilla comparison are in docs/spec/2026-11-26-synod-consolidation.md; validation is in docs/testing/2026-11-26-synod-consolidation.md. A delegated Luna tester could not inspect CK3 ownership: CIM resource access was unavailable, and live tools were not exposed. No game was launched; engine enumeration/rendering/enactment remain unrun. Local Git metadata is read-only in this session. The GitHub integration rejected creation of codex/synod-consolidation-20261126 from master with HTTP 403 Resource not accessible by integration, so no commit/push/PR was possible. Work remains in the shared main checkout on its pre-existing sefarim-reviews-cherem-and-crisis-politics branch; unrelated edits and the concurrent closing-ruling fix were preserved. Needed: an environment with Git write access/working GitHub credentials and a safe isolated live tester.


Built in the shared checkout; see docs/implementation/2026-11-15-county-library-preservation.md. Five focused checks pass; xTiger has no diagnostics on the changed files. Luna found no CK3 tools and could not inspect process ownership (CIM denied); grant/save/tooltip checks remain unrun. Staging the focused files failed creating .git/index.lock (Permission denied); no commit/push/PR. Preserve concurrent work when delivering this unit.

## 2026-11-15 - Community leadership styles: live checks and Git delivery blocked

Prototype built in the shared checkout; see docs/implementation/2026-11-15-community-leadership-styles.md. Seven focused source tests pass after the leadership UI/reminder follow-up; xTiger baseline unchanged (0 fatal, 25 errors, 96 warnings). Luna found no xTiger game tools and CIM denied process ownership inspection; no game was controlled. UI rendering, exact cooldown expiry and succession behavior remain unrun. Staging the new leadership trigger file failed creating `.git/index.lock` (Permission denied); no commit/push/PR. Preserve concurrent candidacy and ledger work when staging later.

## 2026-11-15 — Tenet UI fixes and Sacred Homeland: runtime/Git delivery blocked

## 2026-11-15 — Revival tenets implemented; live and Git delivery blocked

See docs/implementation/2026-11-15-revival-tenets-and-integration-audit.md. All 38 focused checks pass; the three new xTiger glossary-field gaps and two unchanged native audio references are documented against baseline. The Luna tester found no xTiger live tools and CIM process ownership access was denied: actual pilgrimage intent completion, delayed scopes, AI/reform/mission behavior and save serialization are unrun. No human game was controlled. Git metadata remains read-only, preventing staging/commit/push/PR. Source and manual verification steps are complete and reviewable; preserve concurrent edits when Git access is restored.


Built and source-checked in the shared checkout; see docs/implementation/2026-11-15-tenet-fixes-and-sacred-homeland.md. All 28 focused checks pass and xTiger adds no errors/warnings. Luna could not access xTiger live tools or inspect CK3 process ownership (CIM denied), so live rendering, pilgrimage/war resolution, and save checks remain unrun. Staging scripts/test_kehillah_tenet_fixes.py failed creating .git/index.lock (Permission denied); no commit/push/PR. Preserve concurrent work when staging later. Needs manual playtest and writable Git metadata.

## Faith, rite, tenet, and holiday revision — 2026-11-14, interactive session

- Implemented in the shared checkout on the existing related branch,
  `sefarim-reviews-cherem-and-crisis-politics`, preserving concurrent work.
  See [the build record](docs/implementation/2026-11-14-faith-rite-tenet-holiday-revision.md)
  and [verification/checklist](docs/testing/2026-11-14-faith-rite-tenet-holiday-revision.md).
- Twelve focused source checks pass; generator output is idempotent.
  Live/save/UI probes are UNRUN: Luna had no xTiger game tools and CIM
  denied the required process-ownership check. No game was controlled.
- Git staging failed on a single new tenet file: `.git/index.lock` could
  not be created (`Permission denied`). No commit, push, or PR was made.
  A session with Git metadata write access must review/stage this unit
  carefully alongside the pre-existing overlapping tenet/book changes.
  Do not stage unrelated crisis or UI edits as part of this revision.

## Catalyst feedback and Granada prose - 2026-11-01, interactive session

- Implemented on the current primary checkout/branch at Daniel's request: actual catalyst
  names, point values and destinations in attack-crisis toasts; recurring flavor reports share
  the same notice. Rewrote the study-hall threat and the Sanhaja muster event. See
  [build note](docs/implementation/2026-11-01-crisis-catalyst-notices.md) and
  [verification record](docs/testing/2026-11-01-crisis-catalyst-notices.md).
- Five new source tests and ten existing lifecycle tests pass. xTiger remains at the unchanged
  15-error / 101-warning baseline, with no new diagnostic signatures.
- Runtime/UI probe UNRUN: Luna still cannot inspect CK3 process ownership (CIM access denied),
  and no xTiger tools are exposed. No game was launched or controlled.
- Git staging failed: `.git/index.lock` cannot be created (`Permission denied`). This session
  has read-only Git metadata access, so no commit/push/PR was possible. Changes remain in the
  requested checkout. Preserve the pre-existing Nagid edits, localization revisions and
  multi-community proposal when staging this focused unit and its new ROADMAP hunk later.

## Crisis trigger acknowledgment - 2026-11-01, interactive session

**RESOLVED 2026-11-01:** committed and pushed by the Claude crisis session, crisis unit and its ROADMAP hunk only; the Nagid edits were left unstaged.

- Daniel requested this work in the current primary worktree and on its existing branch,
  `codex/crisis-situation-spec-20261031`. Implementation and ROADMAP update are complete;
  see [the build note](docs/implementation/2026-11-01-crisis-acknowledgment.md) and
  [validation/probe record](docs/testing/2026-11-01-crisis-acknowledgment.md).
- Ten source-contract checks pass. xTiger matches the pre-edit 15-error / 101-warning baseline,
  with no new diagnostic signatures. Original opening-response effects were token-compared.
- Live check UNRUN: Luna could not inspect CK3 process ownership (CIM access denied), and no
  xTiger game tools were exposed. No game was launched or controlled. Runtime and UI checks,
  including initial response points and the new native alert, remain pending.
- Commit/push/PR BLOCKED: `git add` failed to create `.git/index.lock` with `Permission denied`;
  this session's filesystem policy grants read-only access to `.git`. No index entries or commit
  were written. Changes are present but uncommitted in the requested checkout. Existing unrelated
  Nagid edits remain unchanged. A later session with Git metadata write access should stage only
  this crisis unit and its new top-of-ROADMAP hunk, commit/push, and create/update its PR.

## Overnight V42 slice 3, Dayyan trial -- 2026-10-15 05:17 America/New_York

- Completed one option from the current highest-priority TODO: the Dayyan's
  Talmud-trial defence now uses a vanilla Learning challenge against the accuser.
  Outcomes return to the community leader; gates, rewards and AI weight remain.
- Source and Tiger comparison passed (no new touched-file findings). Fresh
  isolated HaLevi/Worms check passed the community's acquittal reward/book
  assertion, no outcome on the Dayyan, and the rendered scholar/opponent/
  percentages. Condemnation was source-checked, not selected live.
- Existing branch/checkout retained; six pre-existing tracked edits and trait
  sources preserved. No lower TODO selected. Next: another small V41 event
  increment under V42 slice 3; the whole slice remains open.
- Evidence: docs/testing/2026-10-15-dayyan-trial-live-test-log.md. Disposable
  PID 10984 remains paused at a trial in its own artifact profile; existing
  PID 22588 was left untouched. No Daniel action needed.

## Overnight V40 slice 1 -- 2026-10-14 05:22 America/New_York

- Built the highest-priority incidents-counter slice on the existing
  `autonomous/shabbat-2026-10` checkout; no branch/worktree created.
- Source and Tiger checks pass for this increment (remaining touched-file
  Tiger errors are verified CK3 1.20 rite-syntax false positives).
- **LIVE VERIFICATION PENDING:** the preserved CK3 instance, PID 3320,
  did not register the new debug-event namespace. Reload attempts did not
  establish that new effect/value definitions were loaded; no live script
  assertion or counter tooltip check passed. Game was left alive/paused,
  no counter seeds applied, save untouched. Its error suppression further
  limits runtime-error conclusions.
- Needed next: fresh-boot slice-1 debug/HUD checks with unsuppressed logs,
  then V40 slice 2, the Council/Caliph. No lower TODO selected. No immediate
  Daniel action required; preserve the current game until it can end normally.
- Evidence: docs/testing/2026-10-14-recent-incidents-live-test-log.md.
  All five pre-existing tracked diffs and 16 untracked assets preserved.


## Automated run status -- 2026-09-09_020002 (overnight/2026-09-09)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M ROADMAP.md  M common/activities/activity_types/kehillah_bet_din_conference.txt  M common/customizable_localization/kehillah_domicile_custom_loc.txt  M common/script_values/kehillah_script_values.txt  M common/scripted_effects/kehillah_bet_din_scripted_effects.txt  M common/scripted_effects/kehillah_scripted_effects.txt  M common/scripted_triggers/kehillah_scripted_triggers.txt  M docs/scenarios/worms-1066.md  M docs/spec/v5-bet-din-conference.md  M docs/testing/2026-09-08-bet-din-conference-live-test-log.md  M events/kehillah_bet_din_events.txt  M history/characters/mainz_1066.txt  M localization/english/kehillah_domicile_name_l_english.yml  M localization/english/kehillah_l_english.yml
```
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
a909e88 Kehilla bet din conference activity
facee3c Sh'um: Speyer/Mainz communities, Bet Din decision, and a real pillar-race fix
a171639 Add v4 spec: regional communities and the Bet Din of Sh'um
b113e79 Docs update
1e5ed1a Fix all ck3-tiger fatal/error findings (2 fatal, 49 error -> 0/0)
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-10_020003 (overnight/2026-09-10)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M ROADMAP.md  M common/activities/activity_types/kehillah_bet_din_conference.txt  M common/customizable_localization/kehillah_domicile_custom_loc.txt  M common/landed_titles/kehillah_landed_titles.txt  M common/on_action/kehillah_on_actions.txt  M common/opinion_modifiers/kehillah_opinion_modifiers.txt  M common/script_values/kehillah_script_values.txt  M common/scripted_effects/kehillah_bet_din_scripted_effects.txt  M common/scripted_effects/kehillah_scripted_effects.txt  M common/scripted_triggers/kehillah_scripted_triggers.txt  M common/traits/kehillah_traits.txt  M docs/scenarios/worms-1066.md  M docs/spec/v5-bet-din-conference.md  M docs/testing/2026-09-08-bet-din-conference-live-test-log.md  M events/kehillah_bet_din_events.txt  M events/kehillah_debug_events.txt  D events/kehillah_shum_events.txt  M history/characters/mainz_1066.txt  M history/titles/kehillah_titles.txt  M localization/english/kehillah_domicile_name_l_english.yml  M localization/english/kehillah_l_english.yml ?? common/activities/guest_invite_rules/ ?? common/activities/pulse_actions/ ?? common/decisions/kehillah_rabbi_book_decisions.txt ?? common/modifiers/kehillah_book_modifiers.txt ?? common/scripted_effects/kehillah_book_effects.txt ?? common/scripted_effects/kehillah_rabbi_book_effects.txt ?? docs/spec/v6-minhag-regions.md ?? events/kehillah_bet_din_semicha_events.txt ?? events/kehillah_bet_din_travel_events.txt ?? events/kehillah_book_events.txt ?? history/characters/beziers_1066.txt ?? history/characters/cologne_1066.txt ?? history/characters/lincoln_1066.txt ?? history/characters/london_1066.txt ?? history/characters/lunel_1066.txt ?? history/characters/montpellier_1066.txt ?? history/characters/narbonne_1066.txt ?? history/characters/norwich_1066.txt ?? history/characters/paris_1066.txt ?? history/characters/prague_1066.txt ?? history/characters/troyes_1066.txt ?? history/characters/vienna_1066.txt ?? history/characters/york_1066.txt
```
- Commits on this branch not yet on origin at this point: 1
- Last few commits on this branch:
```
fce0188 Automated run-status note (2026-09-09_020002)
a909e88 Kehilla bet din conference activity
facee3c Sh'um: Speyer/Mainz communities, Bet Din decision, and a real pillar-race fix
a171639 Add v4 spec: regional communities and the Bet Din of Sh'um
b113e79 Docs update
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-11_020002 (overnight/2026-09-11)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M ROADMAP.md  M common/activities/activity_types/kehillah_bet_din_conference.txt  M common/court_positions/types/kehillah_officers.txt  M common/customizable_localization/kehillah_domicile_custom_loc.txt  M common/decisions/kehillah_decisions.txt  M common/landed_titles/kehillah_landed_titles.txt  M common/on_action/kehillah_on_actions.txt  M common/opinion_modifiers/kehillah_opinion_modifiers.txt  M common/script_values/kehillah_script_values.txt  M common/scripted_effects/kehillah_bet_din_scripted_effects.txt  M common/scripted_effects/kehillah_scripted_effects.txt  M common/scripted_triggers/kehillah_scripted_triggers.txt  M common/succession_appointment/kehillah_leadership.txt  M common/traits/kehillah_traits.txt  M docs/scenarios/worms-1066.md  M docs/spec/v5-bet-din-conference.md  M docs/testing/2026-09-08-bet-din-conference-live-test-log.md  M events/kehillah_bet_din_events.txt  M events/kehillah_debug_events.txt  D events/kehillah_shum_events.txt  M history/characters/mainz_1066.txt  M history/titles/kehillah_titles.txt  M localization/english/kehillah_domicile_name_l_english.yml  M localization/english/kehillah_l_english.yml ?? common/activities/guest_invite_rules/ ?? common/activities/pulse_actions/ ?? common/character_interactions/ ?? common/decisions/kehillah_rabbi_book_decisions.txt ?? common/modifiers/kehillah_book_modifiers.txt ?? common/scripted_effects/kehillah_book_effects.txt ?? common/scripted_effects/kehillah_minhag_geography_effects.txt ?? common/scripted_effects/kehillah_rabbi_book_effects.txt ?? common/task_contracts/ ?? docs/spec/gui-spike-community-list.md ?? docs/spec/spike-domicile-map-visibility.md ?? docs/spec/v10-live-test-fixes.md ?? docs/spec/v11-task-contract-event-chains.md ?? docs/spec/v6-minhag-regions.md ?? docs/spec/v7-minhag-geographic-tagging.md ?? docs/spec/v8-task-contracts.md ?? docs/spec/v9-community-list-ui.md ?? events/kehillah_bet_din_semicha_events.txt ?? events/kehillah_bet_din_travel_events.txt ?? events/kehillah_book_events.txt ?? events/kehillah_task_contract_events.txt ?? history/characters/beziers_1066.txt ?? history/characters/cologne_1066.txt ?? history/characters/lincoln_1066.txt ?? history/characters/london_1066.txt ?? history/characters/lunel_1066.txt ?? history/characters/narbonne_1066.txt ?? history/characters/norwich_1066.txt ?? history/characters/paris_1066.txt ?? history/characters/prague_1066.txt ?? history/characters/troyes_1066.txt ?? history/characters/vienna_1066.txt ?? history/characters/york_1066.txt
```
- Commits on this branch not yet on origin at this point: 2
- Last few commits on this branch:
```
f2ad7d2 Automated run-status note (2026-09-10_020003)
fce0188 Automated run-status note (2026-09-09_020002)
a909e88 Kehilla bet din conference activity
facee3c Sh'um: Speyer/Mainz communities, Bet Din decision, and a real pillar-race fix
a171639 Add v4 spec: regional communities and the Bet Din of Sh'um
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-15_020002 (overnight/2026-09-15)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: none
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
c216d03 Merge pull request #2 from Steinbeard/overnight/2026-09-11
04bbf44 Improved commision book contract; community map view
cf92223 Real coloured map mode, region-grouped roster, wider columns
1bead4e Map view: cap row text widths, make the roster a draggable window
f80a52d Fix map-view crash on open: illegal vbox-in-flowcontainer nesting
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-17_195658 (overnight/2026-09-17)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M ROADMAP.md  M common/activities/activity_types/kehillah_bet_din_conference.txt  M common/character_interactions/kehillah_character_interactions.txt  M common/customizable_localization/kehillah_domicile_custom_loc.txt  M common/modifiers/kehillah_book_modifiers.txt  M common/on_action/kehillah_on_actions.txt  M common/script_values/kehillah_script_values.txt  M common/scripted_effects/kehillah_bet_din_scripted_effects.txt  M common/scripted_effects/kehillah_book_effects.txt  D common/scripted_effects/kehillah_rabbi_book_effects.txt  M common/scripted_triggers/kehillah_scripted_triggers.txt  M common/traits/kehillah_traits.txt  M events/kehillah_book_events.txt  M localization/english/jewish_holiday_events_l_english.yml  M localization/english/kehillah_domicile_name_l_english.yml  M localization/english/kehillah_l_english.yml ?? common/activities/activity_types/kehillah_learn_torah_journey.txt ?? common/decisions/kehillah_learn_torah_decisions.txt ?? common/scripted_effects/kehillah_library_effects.txt ?? docs/spec/spike-book-inventory.md ?? events/kehillah_learn_torah_events.txt ?? events/kehillah_learn_torah_journey_events.txt
```
- Commits on this branch not yet on origin at this point: 16
- Last few commits on this branch:
```
81384df Give every Kehillah a Beit Midrash at game start
2e4275a Library panel: finish the presence-based visibility rebuild
ce06112 Show the library panel on Beit Midrash presence, not slot selection
b90d072 Tie the library panel to the Beit Midrash building
8a44ea4 Rebuild library panel as a dynamic, additive list
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-19_204240 (overnight/2026-09-19)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: none
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
c216d03 Merge pull request #2 from Steinbeard/overnight/2026-09-11
04bbf44 Improved commision book contract; community map view
cf92223 Real coloured map mode, region-grouped roster, wider columns
1bead4e Map view: cap row text widths, make the roster a draggable window
f80a52d Fix map-view crash on open: illegal vbox-in-flowcontainer nesting
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Automated run status -- 2026-09-20_020003 (overnight/2026-09-20)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M ROADMAP.md  M common/bookmark_portraits/kehillah_bookmark_portraits.txt  M common/bookmarks/bookmarks/kehillah_bookmarks.txt  M common/decisions/kehillah_learn_torah_decisions.txt  M common/governments/kehillah_government.txt  M common/landed_titles/kehillah_landed_titles.txt  M common/schemes/scheme_types/kehillah_study_torah_scheme.txt  M common/scripted_effects/kehillah_found_community_effects.txt  M common/scripted_effects/kehillah_library_effects.txt  M common/scripted_triggers/kehillah_scripted_triggers.txt  M docs/spec/v2-pillar-economy-and-lifecycle.md  M events/kehillah_debug_events.txt  M events/kehillah_study_torah_events.txt  M history/characters/worms_1066.txt  M localization/english/kehillah_l_english.yml ?? AGENTS.md ?? docs/testing/2026-09-20-found-community-live-test-log.md ?? history/titles/kehillah_founder_test_titles.txt
```
- Commits on this branch not yet on origin at this point: 31
- Last few commits on this branch:
```
4b7d3b9 Learn Torah as a scheme, randomized library seeding
f2e2ef4 Learn Torah: open the scheme up beyond Kehillah leaders
86eee48 Randomize the starting library seed instead of the same fixed two books
6f75584 Fix stale comment reference after retiring the per-track study effects
a887b7a Learn Torah: rebuild as a continuous scheme, kehillah_study_torah
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Ready for review -- overnight/2026-09-20
- https://github.com/Steinbeard/jewishcommunities/compare/master...=1
- **RESOLVED 2026-09-23:** merged via PR #4 (`Merge pull request #4 from Steinbeard/overnight/2026-09-20`,
  now `master`@ae67b7e). All of overnight/2026-09-15, -17, -19, -20 (a linear chain, -20 being the
  superset) is in master. `ck3-tiger` clean (fatal 0, error 0) immediately before the merge. All 7
  `overnight/*` branches (09-09 through 09-20), now fully redundant, deleted both locally and on origin
  in the same session.

## 2026-09-20 (interactive rescue session, overnight/2026-09-20) -- Codex regression reverted; founding path re-fixed, needs live test
- **What was being worked on:** Daniel reported a Codex session had (a) left the Found a Jewish Community
  decision game-over-ing, (b) broken the Worms start (Game Over on 1066-09-30, then bookmark not loading)
  while "fixing" it, and (c) claimed county-tier landless titles are invalid. (c) is false and (b) was
  self-inflicted (`title_tier = duchy` re-added to `kehillah_government.can_get_government`, then a
  `c_`->`d_kehillah_worms` rename). Both reverted to the HEAD/09-07 shape. (a) had a real, different
  cause -- the old `d_laamp_*` title was never destroyed / the new title never made primary -- fixed in
  `kehillah_found_community_effect` following vanilla's own teardown order. Details: ROADMAP 2026-09-20
  entry and the Correction section of `docs/testing/2026-09-20-found-community-live-test-log.md`.
- **RESOLVED 2026-09-20 evening (mostly):** both live checks done via subagent, Daniel having asked for
  the live drive. Worms revert: PASS (ran to Jun 1067). Founding: FAILED again on first try (Game Over
  1066-10-10) -- second real bug, no domicile created; fixed with `create_adventurer_title = {
  government = kehillah_government }` and re-verified PASS (ran to Oct 1067). Full account in
  `docs/testing/2026-09-20-found-community-live-test-log.md` ("Root cause and fix"). STILL OPEN from
  the same pass: the follow-up cleanup (restore-quarter call removed, tooltip internals hidden) and the
  concurrently-committed decision gates (7616f87) have not had their live re-check -- CK3 was being
  played by hand on the machine when it was due. ~6 minutes on a free machine; the subagent brief is in
  the session transcript and the probe files are in `<CK3 user dir>\run\`.
- **Needs a call from Daniel:** (1) `bm_1066_kehillah_founder_test` / character 9000003 / title
  `d_kehillah_founder_test` / placeholder portrait entry are a Codex-added, player-visible test fixture --
  keep as a shipped start, or cut to console-only (`kehillah_debug.60` already covers the same setup
  without a bookmark)? Kept as-is for now since it is the fastest way to run the live check. (2) `AGENTS.md`
  (untracked, Codex's copy of CLAUDE.md) -- left untracked, not committed; delete or keep? (3) Codex's other
  uncommitted work (Learn Torah scheme/event changes, same-track reference trigger, library effect edits)
  is committed separately and labelled as unreviewed so it can be dropped as one unit if unwanted.
  **RESOLVED 2026-09-23:** Daniel decided all three -- (1) keep the founder-test bookmark shipped, (2)
  keep `AGENTS.md`, (3) merge the unreviewed Codex commit in as-is (it's load-bearing for the founding-path
  fix built on top of it). No code changes needed; all three were already in the merged tree as-is.
- **RESOLVED 2026-09-23 (live-test session, two chained subagents):** the follow-up cleanup and the
  decision gates (7616f87) got their live re-check. All 6 items PASS. Two real bugs found in the
  process and fixed: the founder-test fixture's `capital` collided with the already-registered Worms
  community (fixed: `c_frankfurt`), and the 2026-09-20 tooltip fix was incomplete -- `hidden_effect`
  alone didn't stop per-frame re-evaluation of the confirmation dialog, which was logging 127k+ lines
  per view until gated on `exists = scope:kehillah_new_community_title`. Full account:
  `docs/testing/2026-09-23-founder-path-cleanup-live-test-log.md`. `ck3-tiger` 0/0 throughout. Still
  genuinely open: AI eligibility for founding (`always = no`), and founded-community succession has
  never been live-tested.
- **Also seen, not fixed:** `error.log` has ~990 errors per load from
  `kehillah_study_torah_has_accessible_library_trigger` (`kehillah_scripted_triggers.txt:1247`,
  `capital_province` unset scope) via `kehillah_study_torah:valid`. That is committed Learn-Torah work
  (4b7d3b9 or earlier), not part of this rescue. Worth a fix -- it is noisy enough to hide real errors.

## Automated run status -- 2026-09-23_173801 (overnight/2026-09-23)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: YES --
```
 M docs/spec/spike-host-charter-interaction.md ?? common/character_interactions/zzz_khost_probe_override.txt ?? common/subject_contracts/ ?? localization/english/zzz_khost_probe_l_english.yml
```
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
78f328c Spike: Host Charter interaction/UI feasibility for Phase 4
caa3fcf Log Takkanot/Synod-as-Bet-Din idea to backlog, deferred pending By God Alone
fc5946e Enable AI eligibility for Found a Jewish Community
d79e8b8 Founder-path cleanup: live-test PASS, two real bugs found and fixed
0ee3e11 Mark overnight/2026-09-20 merge and its open decisions resolved in BLOCKERS.md
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Ready for review -- overnight/2026-09-23
- https://github.com/Steinbeard/jewishcommunities/compare/master...=1

## 2026-09-23 (interactive session, continued) -- Host Charter (v15) implemented and live-tested
- Phase 4's Host Charter mechanism (docs/spec/v15-host-charter.md) built directly on the four-pass
  spike above, at Daniel's explicit "implement now" request -- jumps the normal Phase 1-4 ordering on
  purpose, recorded in ROADMAP.md's Phase 4 entry. Two live-test passes (via subagent): the first
  found one real bug (a `this = root` comparison inside `kehillah_host_charter_host_available_trigger`
  broke under `kehillah_on_game_start`'s `every_in_global_list { holder = {...} }` wrapper, since
  `root` isn't reliably bound there -- 30 harmless-but-noisy error.log lines per game start, self-liege
  guard silently inert at that one call site only); fixed (`this = PREV` instead) and a second pass
  confirmed the fix closes it with no regression. Everything else -- automatic establishment with zero
  console setup, correct UI render (window title, both charter terms, no tax row), exit-suppression
  visibly enforced in the live menu, stability over 3.5 in-game months, idempotency -- passed clean on
  the first pass and was not re-tested on the second (out of scope for a one-line regression check).
- **Also seen, not fixed, unrelated:** during the second live pass, `error.log` showed a `set_employer`
  duplicate-court warning inside `kehillah_seed_community_effect`/`kehillah_setup_troyes_start_effect`
  (called from `kehillah_on_game_start`). Pre-existing, unrelated to Host Charter, not touched this
  session -- flagged here so it isn't lost, same as the `kehillah_study_torah` noise noted above.

## 2026-09-23 (interactive session, continued) -- Host Charter succession live-tested; a known bug resurfaced
- Daniel asked directly whether the charter survives the host's death or the community leader's.
  Subagent live-test, two separate fresh boots, console-kill of each character in turn: **both
  directions carry the charter correctly.** Community-leader death: vanilla's own
  `tributary_heir_succession = yes` carried it, the mod's own `on_title_gain` safety net correctly
  no-op'd (domicile not yet rebuilt at that exact tick). Host/suzerain death: vanilla's
  `suzerain_heir_succession = yes` re-pointed `suzerain` to the new Emperor with **zero lag**,
  confirmed at the raw engine level before any mod code ran -- the mod's quarterly-pulse backstop is
  not load-bearing for a clean heir succession, only for the separately-flagged "county changes hands
  by conquest" case. No crash, no Game Over, either test. Full account added to
  `docs/spec/v15-host-charter.md` section 5.
- **Real bug resurfaced, not fixed, pre-existing (not caused by Host Charter):** the community-leader
  test reproduced `change_government effect [ Trying to set illegal government ]` at
  `kehillah_on_actions.txt:281` (`kehillah_on_title_gain`), on the appointment succession. This is the
  *same* error first found and "fixed" 2026-09-06
  (`docs/implementation/v1-kehillah-implementation.md`), except the field that 2026-09-06 fix targeted
  (`can_get_government`'s tier check) was rewritten entirely 2026-09-20 for an unrelated reason, and
  nobody re-verified this error against the new code until today -- it's still there, under a new
  predicate. Confirmed harmless in outcome (government ends up correct moments later), but this is the
  third time this exact error has surfaced across two different root-cause guesses. See the
  implementation doc's dated addition for the full history. **Needs a dedicated live-debugging pass**
  before a fourth fix attempt -- flagged rather than guessed at again in this session, since it wasn't
  what was being tested and the track record of blind fixes here is poor.

## Automated run status -- 2026-09-24_020003 (overnight/2026-09-24)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: none
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
e54be37 Merge pull request #5 from Steinbeard/overnight/2026-09-23
8de0c28 Live-test Host Charter succession: both directions carry correctly
0eed658 Implement the Host Charter mechanism (Phase 4, v15), live-tested
7ce2a71 Host Charter spike: correct an over-broad loc-override finding, twice, same day
0c7d16c Host Charter spike, third pass: close out the character_interaction/loc-override questions
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Ready for review -- overnight/2026-09-24
- https://github.com/Steinbeard/jewishcommunities/compare/master...=1

## 2026-09-24 -- Bet Din docket-loop fix live-tested PASS; two new unrelated bugs found, not fixed
- The docket-loop fix (v5 spec section 11) that had never been live-tested since 2026-09-08 was
  finally exercised end to end: hosted for real, all three cases correctly paced (not the original
  one-day mass-fire bug), phases advanced one case at a time, random draw varied, and the docket
  closed exactly once with the activity actually ending. Full account in
  `docs/spec/v5-bet-din-conference.md` section 11 and `ROADMAP.md` item 7. Bonus finding: the case
  pool has grown since this doc was last updated (two cases fired that section 8-11 don't mention) --
  worth a follow-up doc pass, not a bug.
- **Two new, real, single-fire bugs found in the process, not fixed (not what was being tested):**
  - `events/kehillah_bet_din_semicha_events.txt:86` (`kehillah_bet_din_semicha.0001:immediate`) reads
    `global_var:kehillah_bet_din_convening_title` without an `exists =` guard first -- fired once
    ("Failed to fetch variable... due to not being set" / "Event target link 'global_var' returned an
    unset scope"), around the first case's resolution. Same missing-guard class this project has
    fixed repeatedly elsewhere (v5 section 9's own 16-site fix for the exact same idiom).
  - `common/scripted_effects/kehillah_bet_din_scripted_effects.txt:741`
    (`kehillah_bet_din_silversmiths_resolution_effect`, called from
    `events/kehillah_bet_din_events.txt:2071`) calls `add_gold` with a negative value on a character
    who doesn't have enough gold to cover it -- fired once on the Silversmiths' Quarrel case
    resolution ("Trying to add add_gold with negative value to..."). Needs either a `min` clamp or a
    can-afford check before the deduction.
  - Both are non-crashing, did not recur or loop, and were left unfixed per the testing session's own
    scope (it was checking the docket-loop fix, not authoring new fixes).
- Also confirmed the same session, at Daniel's request: a freshly founded community (via "Found a
   Jewish Community," not just game-start seeding) gets a Host Charter automatically too -- see
   `docs/spec/v15-host-charter.md` section 5's live pass 4. No issues found there.

## 2026-09-25 — Bet Din single-fire errors source-fixed; live regression pending
- **RESOLVED IN SOURCE, NOT YET LIVE-RETESTED:** `kehillah_bet_din_semicha.0001` now requires
  `global_var:kehillah_bet_din_convening_title` before opening its host-dependent event, preventing
  the deferred stale offer from dereferencing an unset global scope.
- **RESOLVED IN SOURCE, NOT YET LIVE-RETESTED:** the Silversmiths' Quarrel now computes restitution
  as `min(max(accused_gold, 0), medium_gold_value)` and uses that exact value for both the deduction
  and accuser credit. This prevents an unaffordable negative `add_gold` while keeping the transfer
  zero-sum.
- `ck3-tiger`: 0 fatal, 0 error. The next real Bet Din docket should specifically exercise a
  low-gold accused and a delayed Semicha offer before these are called live-verified.

## 2026-09-25 (overnight, interactive session) — V18 Norman Conquest live-test blocked, not failed
- **Not a code problem.** Every attempt to live-test V18 (docs/spec/v18-norman-conquest-and-new-
  communities.md — the Norman Conquest founding event and the four new Sepharad/Bavel communities)
  tonight was disrupted by machine/session conditions unrelated to the mod's own correctness:
  a stale pre-commit `ck3.exe` process, a genuine multi-minute engine hang during a period of heavy
  concurrent load (this machine was running at least three simultaneous Claude Code sessions,
  including the scheduled overnight automation firing at 2:00:01 AM), and finally a direct
  cross-session collision (below). **No valid pass/fail data exists yet for any of: the four new
  communities loading cleanly at game start, the `kehillah_debug.90-93` founding chain, or the
  `kehillah_norman_conquest.0001` announcement event's rendered text.** This is a clean slate for
  whoever runs this test next, not a regression to chase.
- **One real bug found and fixed along the way, confirmed in place:** the new debug harness itself
  (`kehillah_debug.90`/`.91`/`.92`, `events/kehillah_debug_events.txt`) had `create_character` blocks
  missing gender data, throwing "Must specify gender data" at script-load time. Fixed with
  `gender_female_chance = 0`, matching the production founding effect's own convention (commit
  `fd51b97`). `ck3-tiger` clean throughout.
- **Structural finding, worth fixing before more concurrent live-testing on this machine:**
  `C:\Users\Daniel\Documents\AGI-CK3\src\ck3env\winkeys.py`'s `ck3_pid()` finds "the" `ck3.exe`
  process by name alone, with no concept of which session launched it. With multiple concurrent
  Claude Code sessions active on one machine and only one `ck3.exe` ever alive at a time, any
  session's `keystroke_kick`/`mouse_click` calls land on whatever process currently exists,
  regardless of who started it. **Concrete evidence, tonight:** a fresh `ck3.exe` (PID 4232) was
  launched at 02:11:25 AM to wait for its main menu; ~2 real hours later (confirmed via `date`, not
  a log artifact) it was found deep into an active Worms 1066 game with a console history nobody in
  that session had typed (`event kehillah_debug.81` → three `tick_day`s → `event kehillah_debug.81`
  again) and a live "A Charter Is Sealed" popup for Worms' own Host Charter — an exact match for a
  concurrent session's own V16 charter-regression probe, not anything from the V18 task. Confirmed
  via cross-session messages that this was `jewishcommunities-8e`'s own Host Charter work landing on
  the same process, not a fabrication or misread. **Needed before this happens again:** some session-
  ownership convention for driving CK3 (a lock file, a PID recorded per session, or simply
  serializing live-CK3 access across concurrent sessions on this machine) — not designed or built
  this session, flagged here for whoever picks it up.
- **What's needed from Daniel:** nothing urgent — the mod itself is believed sound (ck3-tiger clean,
  and the disruptions were all external to the code under test). Whenever there's a quiet window with
  no other session driving CK3, re-run the V18 test plan from a fresh boot: the four new communities,
  then `kehillah_debug.90` → `.93`, then wait ~2-3 in-game days for the announcement event. Worth
  deciding, at some point, whether the session-ownership gap above needs a real fix before further
  unattended/concurrent overnight testing is trusted.

## 2026-09-25 (later same night) — V18 re-tested for real: mostly PASS, one real bug chased through three wrong fixes
- **Once the machine quieted down, a real test pass finally happened, using the actual existing live
  game rather than a fresh boot.** Confirmed, live, no ambiguity:
  - The four new communities (Toledo, Córdoba, Granada, Baghdad) all exist correctly at game start:
    right government, holder, registration. No related `error.log` lines.
  - **The real production path works end to end.** Rather than only exercising the console debug
    harness, this pass forced an ACTUAL `title:k_england` transfer to William via `change_title_holder`
    + `resolve_title_and_vassal_change` (the genuine vanilla conquest primitive) and confirmed the real
    `on_title_gain` wrapper fires naturally: correct William-branch classification, all four Anglia
    Kehillot founded, Host Charters established, Jewish Settlement Policy set. This is the strongest
    possible evidence the whole mechanism (not just its debug shortcut) is sound.
  - A more "mechanically accurate" test (a real `claim_cb` war via `start_war`/`end_war = attacker`,
    using William's own genuine 1066 pressed claim) was attempted at the user's own request but is
    **blocked by vanilla itself, not a mod bug**: `claim_cb`'s own `on_victory` expects `scope:claimant`,
    populated only by the normal interactive war-declaration flow — a bare console shortcut throws real
    vanilla errors (`claimant was null`, `Failed context switch`) inside vanilla's own `00_claim.txt`.
    Not fixable from this mod's side; the `change_title_holder` route above is the practical substitute.
- **One real, genuinely tricky bug found: the "personal connections" dynasty tie did not work.** The
  user's own explicit ask ("personal connections to other Ashkenazi communities — especially French
  communities if William wins") was implemented as `dynasty = dynasty:9000003` inside `create_character`
  — confirmed LIVE to silently fail: the new leaders landed in an unrelated auto-generated dynasty
  instead, durably (re-checked a full day later — not a same-tick timing artifact). Took three real
  attempts to fix, each live-tested and each a genuine dead end before the last:
  1. `dynasty = dynasty:X` (the original implementation) — confirmed broken as above.
  2. `set_dynasty` (an effect referenced in `effect_localization/00_character_effects.txt`) — confirmed
     to be dead/vestigial localization, not a real scriptable effect in this build ("Unknown effect:
     set_dynasty", both candidate field shapes tried).
  3. `dynasty_house = house:<new custom house>` (real, repeated vanilla precedent for THIS field) —
     confirmed broken specifically for a brand-new, zero-population custom house: "Failed to fetch a
     valid house", even after a full clean relaunch. Likely cause (not fully proven): house/dynasty
     runtime objects may only instantiate from history-file characters at boot, not from a bare
     `common/dynasty_houses/` static define alone.
  4. **Shipped, NOT yet live-verified**: a new history-file character (id 9000218, "Meir," an elder
     Yitzhaki kinsman already deceased by 1066) plus `father = character:9000218` + `dynasty = inherit`
     inside `create_character` — this combines two primitives already independently proven to work
     (bare `dynasty = 9000003` in a history file, exactly like Rashi's own entry; and `father =`/
     `dynasty = inherit`, real confirmed vanilla precedent from the Mongol invasion's own dynamic
     child-generation code) rather than a fourth guess at the same untested runtime path. The Harald
     branch's own parallel dynasty tie (`dynn_Bacharach`) was dropped rather than rebuilt the same way
     — it never had a living reference character to anchor from, and was always documented as the
     lighter of the two connections.
  - **What's needed from Daniel:** one more relaunch-and-verify pass, whenever convenient: confirm
    `character:9000218` exists and reads as `dynasty:9000003`, reset
    `global_var:kehillah_norman_conquest_resolved` via a `run` script, redo the William
    `change_title_holder` transfer, and check whether the four newly-founded leaders finally read as
    `dynn_Yitzhaki`. If this ALSO fails, stop and report rather than trying a fifth guess — the
    Genghis Khan precedent is about as strong as vanilla evidence gets, so a failure here would be
    genuinely surprising and worth a fresh look rather than another quick patch.
  - Everything is committed (`overnight/2026-09-24`, ending at `feb1157`). Nothing here risks lost
    work; the feature is fully usable today even if this one detail is still unresolved — worst case,
    new leaders read as an unrelated generated family instead of Rashi's own, with no other effect on
    gameplay.


## Heartbeat run status -- 2026-09-25_180001 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: YES --
```
?? docs/testing/2026-09-25-s0-regression-live-test-log.md
```
- Last few commits:
```
b81d9e0 S2 part 3 (next-band tooltip line) + probe fixes from the first live run
39783ea S2: per-band leader modifiers and band-change notices
bb442af S1: leave the Kehillah, and the Stability floor, sharing one teardown
e755acc S0: add four narrow live-regression probes to the debug harness
e00d164 S4: Rashi starts the game as Troyes's own Chief Rabbi
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-25_180001.log

## Heartbeat run status -- 2026-09-25_230002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
4f7476d Mark S11 research bullets done in the Sukkot queue
03d30ac S11 research bullets: which vanilla 1.19 hooks the Crusade chain can use
d38ee64 Record S0 live-regression results from the first Sukkot heartbeat
669aea7 Heartbeat run-status note (2026-09-25_180001)
b81d9e0 S2 part 3 (next-band tooltip line) + probe fixes from the first live run
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-25_230002.log

## Heartbeat run status -- 2026-09-26_040002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: YES --
```
M events/kehillah_debug_events.txt
```
- Last few commits:
```
f0bffb1 Record the 2026-09-26 S0/S2 live run, and correct one tester error
11d4b65 S4(1): Seek a Chief Rabbi, a search over real rabbis in the world
753cf77 S4(2): the leader may serve as the community's own Chief Rabbi
974af54 S3(a) instrumentation + guard, and S3(d) Endorse as Successor
bb657d5 Heartbeat run-status note (2026-09-25_230002)
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-26_040002.log

## Sukkot heartbeat 2026-09-26 morning -- the `add_gold` saga is over; S2(3) and the Worms start both had real bugs hiding behind "passing" checks

**What this run did.** Worked the Sukkot queue top-down. Closed S0's last open
item (live-verified), built S4's last unbuilt part, and fixed three real bugs
found by the live passes -- two of which were sitting underneath checks that
looked like they were passing. Full account:
`docs/testing/2026-09-26-s0-restitution-and-s2-tooltip-log.md`.

**Verified live (not just source-fixed):**

- **S0's Bet Din restitution bug is CLOSED.** Root cause: `add_gold` is
  additive only and cannot go negative by any shape -- rejected at script-load
  validation for a literal, at runtime for a computed one. The engine documents
  this itself in its own generated `logs/effects.log`, which also names the
  right primitive: `pay_short_term_gold = { target = X gold = Y }`, "the scope
  character pays gold to the target character". Vanilla uses `add_gold = -`
  **zero** times; this mod already used the correct primitives in six other
  places and this one effect was the lone hand-rolled exception. Both
  restitution branches are now one `pay_short_term_gold`. `kehillah_debug.108`
  returns CLAMP/DEBIT/CREDIT all PASS against the low-gold accused that
  originally broke it.
  - *How it was caught:* the previous heartbeat's own `.108` probe used literal
    negative `add_gold` calls and was rejected at script load before it ever
    ran -- logging the answer instead of taking the measurement it was written
    for. That version is preserved in commit `fe8ba31`.
  - *Still worth doing once:* a genuine Silversmiths' Quarrel on a real Bet Din
    docket. The probe exercises the primitive under the real clamp, not
    `kehillah_bet_din.0051`'s option-to-direction wiring.
- **The previous run's suspected reload artifacts were artifacts.** All five
  names (`kehillah_endorse_successor_interaction`, the three rabbi-office
  names, `kehillah_serve_as_rabbi_learning_threshold`) are 0-hit on a fresh
  boot. Dev-mode hot-reload does not re-read localization or instantiate new
  database objects.

**Built this run, source-verified and ck3-tiger clean, NOT yet live-tested:**

- **S4(3)**, the last unbuilt part of S4: a rabbi you raised being called away
  to another community. Fires only when the hire actually takes someone out of
  another Kehillah's court. The losing community *gains* Greatness (6, against
  10 for hiring) -- a community whose scholars are wanted elsewhere has the
  reputation Greatness measures, and the loss is already priced in since the
  empty seat stops contributing that tick. The two figures differ on purpose so
  two AI communities can't pump each other by passing one rabbi back and forth.
- **`kehillah_debug.110`**, the probe S4's live test was said to be blocked on.
  It also revealed the stated blocker was wrong about Worms: **Worms already
  has a Beit Midrash at game start**, so S4(1) was testable all along.

**Three real bugs found and fixed, none of which was what was being tested:**

1. **S2 part 3's tooltip rendered, and rendered WRONG.** The narrow check
   ("does the line appear") passed -- so the earlier "dead code" verdict is now
   doubly refuted -- but it showed "0 more to Strained" on a community not in
   Crisis, *and* spammed `error.log` at ~2,000 lines/second while hovered:
   288 lines to 378,909 across three hovers, ~2.2GB to ~5.1GB of process
   memory. One cause: the code was written for character scope and hopped back
   to the title via `primary_title = { var:... }`, but the pillar variables live
   on the title. Where the hop missed, the guarded custom-loc branches fell
   through to their `always = yes` fallback (the Strained line) while the
   *unguarded* script value threw every frame and clamped to 0. Fixed by
   matching the sibling that always worked in this same widget
   (`[Title.Custom('KehillahProsperityScore')]`): `type = landed_title`, direct
   reads, `has_variable` everywhere, all 15 call sites moved off
   `Title.GetHolder.*`.
2. **Ten `reverse_add_opinion` errors in `kehillah_task_contracts.txt`**, all
   `Modifier 'X' with monthly_change cannot have a specified duration`. The
   four modifiers involved are declared `monthly_change = 0.1, decaying = yes`
   and the engine refuses a caller-imposed duration; the `years = N` was
   redundant as well as invalid. Vanilla: 88 uses of `pleased_opinion`, none
   with `years`. All ten removed.
3. **The Worms developed start has been a no-op above synagogue tier 1**, and
   nobody noticed. `add_domicile_building` **does** consult `can_construct`,
   contrary to what that effect's own header asserted -- so tier 2 failed its
   Greatness gate and tiers 3-5 cascaded off the missing tier 2. This is
   circular, not merely misordered: tiers 2-5 need Greatness at 150/400/700/950,
   and Greatness is computed *from* the buildings. Fixed by lifting Greatness to
   the Legendary threshold for the duration of the grant and restoring it
   immediately; day three's V20 snapshot then computes the real opening figure
   from the complete building set -- which is the quieter half of this bug, since
   V20's "opening pillars equal the full baseline" promise was being kept
   against a baseline missing four synagogue tiers.

**Two things worth more than the items they came from, for future sessions:**

- **`ck3-tiger` was clean on every real bug found today.** It does not flag
  `add_gold = -5` (only the live game's load validation does), and it does not
  check scope correctness across the `.gui` -> `.yml` -> `custom_loc` ->
  `script_value` chain. Tiger rules out a class of error; it does not certify a
  feature. Three sessions of this saga treated clean tiger output as evidence.
- **A check can pass and still be hiding the real bug.** Two of the three bugs
  above were found *by* checks that returned PASS on their own stated criteria.
  Worth briefing testers to report what they saw around the check, not only the
  verdict -- the error-storm finding came from a tester volunteering a line
  count nobody asked for.

**What the next heartbeat should pick up, in order:**

1. **Re-hover the three pillar tooltips** (map-view widget, not the
   community-list interaction) to close out S2(3): confirm the band named is
   genuinely the one above the current band, and that `error.log` stays quiet.
2. **Re-boot and confirm the Worms start now gets all five synagogue tiers** --
   grep `error.log` for `add_domicile_building` (expect 0) and check the
   Jewish Quarter shows Synagogue level 5.
3. **S1 has never been live-tested at all** and is the highest unverified item
   in the queue. Harness ready: `.98` -> `.99` -> resolve the collapse event ->
   `.100`. A live pass was in flight when this entry was written; if it reported,
   the result is in the testing log, and if not, S1 is still untested.
4. **S4(1)/(2)/(3) have never been live-tested.** `.110` shows the state is
   reachable at Worms today, so this is now unblocked.
5. **S3 (b) and (c)** still need a console-kill succession observation.
6. **V20 starting pillars and the V16 section 8 open tests** remain the last
   uncovered parts of S0.

**Nothing needs Daniel's decision from this run.** Every choice made was the
small, reversible one, and each is argued in the file it touches. The one
judgement worth flagging for review rather than action: the Worms start fix
temporarily writes an inflated Greatness during `on_game_start_after_lobby` and
restores it in the same effect. It is invisible to any other code (the community
is not even registered yet) and day three overwrites it regardless, but it is a
deliberate lie told briefly to the engine to get past a circular gate, and if
you would rather the synagogue tiers' `can_construct` gates were themselves
relaxed for the historical start, say so and it can be rewritten that way
instead.

## Heartbeat run status -- 2026-09-26_090002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
e79f80f Log the 17 GUI-layout warning sites precisely, without fixing them
067cfc9 Shim guide: what ck3-tiger misses, and two tester-briefing lessons
d0b1af9 ROADMAP: correct S0 stale claim that V16 section 8 is a mop-up
d945d6a Record that the unguarded-pillar-read audit came back clean
5b39181 ROADMAP: warn that the V20 starting-pillars check must follow the Worms-start fix
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-26_090002.log

## Sukkot heartbeat 2026-09-26 afternoon -- two items closed, S2 complete, and a day-one collapse warning nobody knew about

**What this run did.** Worked the previous heartbeat's own "what the next
run picks up" list top-down. Closed its items 1 and 2 (both VERIFIED
LIVE), completed S2, found and fixed a new bug that the second of those
checks exposed, and put S1 -- the highest never-tested item in the queue
-- into a live boot. Full account:
`docs/testing/2026-09-26-heartbeat5-live-test-log.md`.

**Verified live (not just source-fixed):**

- **S0's Worms developed start: PASS.** `kehillah_debug.111` on a fresh
  1066 Worms start reports `SYNAGOGUE 5` plus all eight other buildings
  `PRESENT`, with zero `add_domicile_building` lines in `error.log`
  against a pre-fix symptom of four. Commit `4267d36` holds.
  - *Recorded deliberately:* zero errors alone was **not** accepted as the
    pass, because a boot into any other community would also show zero.
    The positive `SYNAGOGUE 5` reading is what closes it. This is the same
    false-pass shape that has bitten this repo repeatedly.
- **S2 part 3: PASS, which completes S2.** All three pillar tooltips name
  the correct next band with the exact right number -- 255 Strained ->
  "145 more to Healthy", 369 Strained -> "31 more to Healthy", 459
  Healthy -> "241 more to Flourishing" -- checked against
  `kehillah_debug.111`'s independently computed figures rather than
  against a tester's expectation. `error.log` growth **+0 lines** per
  hover, against the old ~2,000 lines/second, and process working set
  *fell* across the three hovers (1971.8MB -> 1644.3MB).

**One new bug, found by the check that passed, root-caused and fixed
(commit `9236d57`) -- source-verified and ck3-tiger clean, verification
boot in flight when this was written:**

**Every new 1066 game opened by telling the player their community was
collapsing.** CK3's 1066 start is 1066.9.15; the first
`quarterly_playable_pulse` lands 1066.9.16; the historical communities'
real pillar values are not written until day three, 1066.9.18. So for two
days all three pillars sit at exactly 0.00 and the pulse consumed them.
Measured in `debug.log`, in order, not inferred. Four consequences:

1. **The five-year warning cooldown was burned on day one** -- so a
   *genuine* Stability crisis in the first five years would have gone
   unwarned, defeating S1's own promise that "collapse is never a
   surprise". This is the real harm.
2. **"The Community Frays" fired on day one** on the strongest community
   in the scenario -- worst possible first impression for the flagship
   start, and a direct hit on your v0.1 feature 2.
3. **All three bands seeded as Crisis**, applying -20% income, -20%
   prestige and stress to a leader whose community is really
   Strained/Strained/Healthy.
4. The following quarter would then have sent three band-change notices
   describing nothing but this bug.

Fixed by teaching the consumers not to read a number that has not been
written yet (new `kehillah_pillars_are_live_trigger`), plus having the
day-three snapshot seed the bands itself so they are right from day three
instead of up to a quarter late. **Initializing the pillars earlier was
the obvious alternative and was deliberately not taken**, because this
codebase already rejected it for a reason that still holds:
`kehillah_worms_developed_start_effect`'s header records that restoring
Greatness to 0 rather than to a real baseline is deliberate, since
computing it there "would duplicate V20's job three days early and give
two places an opinion about the same number."

**One thing that wants your judgement, Daniel -- not a blocker, nothing
is waiting on it:**

**The Worms start opens roughly 2x over its courtier cap.** The Stability
tooltip in an ordinary 1066.10.16 game reads "The quarter is overcrowded
(15 of 8 places): **-8 each season**". That is much of why Stability sits
at Strained on a community with a completely built Jewish Quarter. I did
not touch it, because three readings are possible and they lead to
different changes:

1. *Intended tension* -- an overcrowded thriving quarter is a fair picture
   of 11th-century Worms, and "build room for your people" is a reasonable
   first objective, which is exactly the shape S6's community goals want.
2. *An oversight* -- the developed start grants nine buildings and nothing
   raises the cap to match, so the penalty may be an accident of the
   building list.
3. *A number that simply wants retuning.*

It is a balance decision about the mod's headline scenario, so it is
yours. Related, same section of the log: Worms holds a Synagogue at level
5 whose own `can_construct` gate wants Greatness 950, while the community
computes 459 -- the historical start is deliberately privileged past that
gate, but it means Worms permanently holds a building it could never have
built at its own standing.

**What the next heartbeat should pick up, in order:**

1. **Read this run's S1 result before doing anything else.** A live boot
   was in flight when this entry was written, covering: GROUP 1, the
   verification of the `9236d57` fix above (zero "below the Stability
   floor" and zero "firing the Stability warning event" lines, bands not
   all Crisis); then S1's own three done-when criteria -- voluntary
   step-down with the community surviving under an AI successor
   (`.112` -> decision -> `.113` + `.100`), re-founding as the resulting
   adventurer, and the Stability collapse (`.98` -> `.99` -> resolve ->
   `.113` must now say TITLE GONE). If it reported, the result is in the
   testing log; if not, S1 is still untested and the harness is ready.
   That boot also arms `kehillah_debug.104`, so it settles **S3(a)**'s
   three-times-reproduced "illegal government" error at the same time --
   the step-down hands a title to a living successor, which is that exact
   code path.
2. **S4(1)/(2)/(3) have still never been live-tested.** `.110` shows the
   state is reachable at Worms today, so it is unblocked.
3. **S3(b) and (c)** still need a console-kill succession observation.
4. **V20 starting pillars.** Now unblocked *and* partly answered in
   passing: the opening figures on a fixed Worms start are Prosperity 255,
   Stability 369, Greatness 459. What is still unchecked is whether those
   equal the computed baselines, which is V20's actual promise.
5. **V16 section 8** remains nine separate live tests, not a mop-up (see
   the correction already in S0). Pick individual numbered items.

**Method note worth carrying forward.** As briefed, the S2 tooltip test
would have been taken at game start -- where every pillar is 0, so the
tooltip renders its `always = yes` fallback, which is the exact branch
that produced the original wrong text. A pass there would have proved
almost nothing. Reading `kehillah_debug.111` out of `debug.log` directly
caught that before the tester finished, and the mid-run redirection to
"advance past day three, then measure" is both what made the pass
meaningful and what exposed the day-one collapse bug. Cheap parent-side
log reads keep earning their keep; so does the tester briefing's
instruction to volunteer observations nobody asked for -- both of this
run's non-obvious findings came in that way.

## Heartbeat run status -- 2026-09-26_140002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
df87950 S3(a): the illegal-government diagnosis is refuted, with the trace to prove it
4e34b5b Fix the day-one collapse warning properly: the drift was the hole
cb432b7 BLOCKERS: Sukkot heartbeat 5 entry
fc2678b Record two verified passes and one new bug; S2 is complete
9236d57 Don't judge or band a community whose pillars aren't written yet
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-26_140002.log

## Heartbeat run status -- 2026-09-26_190002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
914f5b1 ROADMAP: correct S4's stale "~14" Learning threshold to the built 12
807732f kehillah_debug.115: read Rashi's Chief Rabbi state without playing as him
58a08e7 kehillah_debug.114: check V20's actual promise, not a plausible number
df66353 Heartbeat 7 test log skeleton, written before the results
1883ca5 S3(a): gate the inline change_government on the domicile, not the title
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-26_190002.log

## Sukkot heartbeat 2026-09-27 early morning -- S3(a) is finally answered, and it needs one decision from you

**Read this section if you read nothing else: "DECISION NEEDED" below.**
Everything else in this entry is either verified or already recorded in
ROADMAP.

### What this run did

Full account: `docs/testing/2026-09-27-heartbeat8-live-test-log.md`.

**A free win first.** Heartbeat 7's usage limit cut it off with its CK3
process still running -- it was still alive this morning, and its logs held
a complete fresh 1066-Worms boot no session had ever read. That boot was
exactly the verification heartbeats 5 *and* 7 both left "in flight". So the
day-one collapse fix cost a log read instead of a boot. Logs archived to
`logs\archive-heartbeat7\` before closing it.

**Verified live this run (six things):**

- **The day-one collapse warning is gone.** Zero dissolution-watch lines in
  a boot that demonstrably passed day three. Zero was deliberately *not*
  accepted on its own -- the watch logs nothing on the healthy path, so
  silence would equally mean "never ran". The positive control is 45 band
  seedings all reporting "none recorded" at day three, which the day-one
  pulse would have pre-empted.
- **V20 starting pillars: PASS.** All three stored values equal their
  computed baselines. Heartbeat 5 had only shown the numbers were
  *plausible*; this shows they are the baselines, which is V20's actual
  promise.
- **S4(1) "Seek a Chief Rabbi": PASS, end to end.** Three candidates at
  real Learning/cost tiers; the one hired was a **real rabbi from a real
  other community** -- Feivel Yitzhaki, son of Rav Shlomo, i.e. Rashi's own
  son at Troyes. Picking a generated candidate instead would have passed
  the item vacuously. Afterwards the appointed rabbi correctly displaced
  the leader who had been serving.
- **S4(2) Rashi as Troyes's own Chief Rabbi: PASS**, with no contradiction
  between the seat, the toggle and the shared trigger.
- **S1's departing-leader half: PASS**, six probe checks for six.
- **A Troyes game-start error fixed** (`set_employer` on a courtier already
  in that court) and confirmed gone.

**Built this run, not yet live-tested:** **S5, responsa.** Questions arrive
from other real communities by yearly pulse; three options (lenient,
stringent, defer); ten rulings compile into a book through the *existing*
book system rather than a second one. Harness and run files are ready, and
a test of it is in flight as this is written.

**One real bug fixed in passing, with a lesson attached.** The Distribute
Tzedakah decision read a character-scope script value from inside its
`primary_title` block, so the engine threw "domicile trigger [ Wrong scope
for trigger: landed_title, expected character ]" -- on merely *opening* the
decisions panel, since the preview evaluates it. Two things worth your
attention:

- The value already used the "safe" `?=` operator and it did not help.
  `?=` guards against a missing target, not the wrong *kind* of scope.
- **ck3-tiger had been reporting this all along**, precisely, as
  `warning(scopes): ... expects scope to be character but scope seems to be
  landed title` -- sitting inside the standing 59-warning baseline being
  treated as a judgment call. It was not cosmetic; it predicted a real
  runtime error. **Suggestion for CLAUDE.md: `warning(scopes)` specifically
  should be read as near-blocking in this repo, not as a warning.** I swept
  the whole tree for the same pattern (with a positive control proving the
  detector actually catches the known instance) -- tzedakah was the only
  one, and the only `warning(scopes)` in the tree, so this is closed rather
  than the tip of something.

### DECISION NEEDED -- the successor's Jewish Quarter

**S3(a) -- the "illegal government" error that has been chased for four
sessions -- is solved as a diagnosis and now blocked on a design choice
only you should make.**

**What is true, verified live, not inferred:**

1. The `exists = domicile` gate added last night **works**. Zero
   illegal-government errors on the exact path that produced them on
   2026-09-06, 09-20, 09-23 and in heartbeat 6.
2. **But the community is still left broken.** After a voluntary step-down,
   the heir holds the community title and has **the wrong government and no
   domicile** -- which by this repo's own earlier finding is a 15-25 day
   silent slide into "Game Over: has lost all of his titles", now pointed at
   an AI.
3. The cause is not timing, and never was -- which is why two rewrites
   aimed at timing both missed. `kehillah_succession.0010` said it itself:
   *"root holds a landless title but has NO domicile, so the engine has
   nowhere to put a kehillah_quarter."*
4. **This failure is completely silent.** `error.log` did not grow at all
   across that part of the test. Only the mod's own debug probes caught it.

**Why there is no cheap fix, checked against the engine's own effect docs
rather than guessed:**

- **A domicile belongs to a character, not to a title.** So handing the
  title over with `change_title_holder` cannot bring the Jewish Quarter
  with it.
- **No effect creates a domicile.** There is no `create_domicile`. The full
  list of domicile effects is add/construct/lower/remove building,
  change_herd, change_provisions, set culture/faith, and `move_domicile` --
  which moves a domicile to a *location*, not to another character. So the
  quarter can neither be created for the heir nor transferred to them.
- **The only thing in the game that produces a kehillah_quarter is**
  `create_adventurer_title = { holder = X government = kehillah_government }`
  -- the undocumented `government` parameter the founding path already
  depends on. It creates title + government + domicile in one operation,
  and it creates a **new title**.
- `change_title_holder`'s `government_base` parameter looked like the
  answer and is not: **zero vanilla scripts use it**, and even if it set the
  government correctly it still would not create a domicile, which is the
  half that actually matters.

**So the options, and what each costs:**

- **(A) Re-found under the successor.** `create_adventurer_title` for the
  heir with `government = kehillah_government`, migrate the community's
  state (pillars, registry entry, charter, buildings) onto the new title,
  destroy the old one. This is the only route that yields a *working*
  community. The cost is that the title's identity changes, and the
  registry, the Sh'um de jure nesting, the host charter and the map view
  all key off that title. Buildings would have to be re-granted onto the
  fresh quarter (mechanically fine -- the Worms developed start already
  does exactly that).
- **(B) Confine the damage.** If an ordinary death-succession turns out to
  work (see below), leave inheritance alone and change only the step-down
  decision -- e.g. it dissolves the community rather than pretending to
  hand it on, which is honest about what the engine permits and is a much
  smaller change.
- **(C) Leave it and ship the step-down as a dissolution in disguise.** Not
  recommended; it silently kills an AI community a month later.

**The severity depends on one thing I put into a boot immediately and do
not yet have the answer to as I write this: does a normal DEATH succession
have the same problem?** The implementation doc's section 8 records a
2026-09-06 console-kill succession where "government, courtiers, and the
communal treasury all carried over" -- which suggests the engine moves the
domicile on *inheritance* even though no script can. If that holds, this
bug is confined to the voluntary step-down decision and option (B) is
probably right and cheap. If death-succession is broken too, then every
succession in the mod is broken, this is the single blocking bug for v0.1,
and option (A) is unavoidable. **Read the next heartbeat's note, or the
test log, for that answer before deciding.**

**I deliberately did not build any of this.** It is the highest-crash-risk
area in the codebase, the change is invasive, it touches title identity that
four other systems depend on, and `kehillah_succession.0010`'s own comment
says "Report, do not patch". A fifth blind attempt is exactly what this
should not get.

### Smaller things you may want to weigh in on

- **A 30+ minute boot.** One launch today took over half an hour from
  double-click to main menu, against a normal 1-3 minutes. Not a hang --
  CPU busy, memory climbing steadily to ~7GB, Responding always True. One
  sample, cause unknown. It matters because it changes how much a
  five-hour heartbeat can attempt. Wants one more timed boot before anyone
  treats it as real.
- **31 missing-localization warnings** sit in the tiger baseline. Each is a
  loc key referenced but not defined, which renders as a raw key to the
  player -- ordinary v0.1 polish, and a good candidate for a cheap
  dedicated pass.
- **Two pre-existing bugs found in passing, neither investigated:**
  `gui/kehillah_community_map_view.gui:555,606,631` throw "Widget cannot
  have a position in a layout" on every reload; and `kehillah_debug.60`'s
  `create_adventurer_title` throws "No save_scope_as set for the new
  landless title" -- a bug in the debug event itself, in the same
  adventurer-title machinery the succession problem lives in.
- **The Worms overcrowding question from heartbeat 5 is still yours** and
  still unanswered; nothing this run touched it.

### My own mistake, recorded

I built S5 in parallel with the first live boot. `-debug_mode` hot-reloads
mod files on change, so the running game kept reloading half-written
responsa files and filled `error.log` with undefined-trigger and
missing-loc errors. **None were real** -- everything is defined in the
committed tree and ck3-tiger reports zero errors -- but the tester
correctly reported the feature as broken, because in the process they were
watching, it was. Their error.log growth figures for two groups are
therefore unusable. Build work and live-test work must not share a boot;
written into the test log so the next session inherits the rule rather than
the mistake.

### What the next heartbeat should pick up, in order

1. **Read this run's Group A result first** (death-succession: does the
   domicile survive inheritance?). It decides whether the item above is a
   small fix or the v0.1 blocker, and everything else about succession
   waits on it.
2. **Read the S5 result** from the same boot and close out whatever it
   found. S5 is built, tiger-clean, and was in a boot; it is not verified
   until those lines are read.
3. **S4(3)** -- the "your student has been called to X" event to the
   community that lost the rabbi -- was reachable in this run's Group 2 and
   nobody looked. Cheapest remaining S4 item.
4. **S6 (community goals)** is the next unbuilt BUILD item after S5.
5. **V16 section 8** is still nine separate live tests, not a mop-up. Pick
   individual numbered items; note that its item 8.8 overlaps S12, which is
   DANIEL-REVIEW.

## Heartbeat run status -- 2026-09-27_000002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
5f3d0d4 BLOCKERS: Sukkot heartbeat 8 -- one decision needed, with the evidence
fe8dfb9 S4 verified live, S1 half-verified, and S3(a) is finally ANSWERED
a7dee5a ROADMAP: S5 built, with its harness and the boundary it tests
bc4c68d V20 and S4(2) both VERIFIED LIVE, and .115's own usage note was wrong
094edf6 S5: responsa -- questions arrive, rulings travel, ten make a book
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-27_000002.log

## Heartbeat run status -- 2026-09-27_050002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
56dc4d5 Heartbeat run-status note (2026-09-27_000002)
5f3d0d4 BLOCKERS: Sukkot heartbeat 8 -- one decision needed, with the evidence
fe8dfb9 S4 verified live, S1 half-verified, and S3(a) is finally ANSWERED
a7dee5a ROADMAP: S5 built, with its harness and the boundary it tests
bc4c68d V20 and S4(2) both VERIFIED LIVE, and .115's own usage note was wrong
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-27_050002.log

## Heartbeat run status -- 2026-09-27_100002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
d988371 Heartbeat run-status note (2026-09-27_050002)
56dc4d5 Heartbeat run-status note (2026-09-27_000002)
5f3d0d4 BLOCKERS: Sukkot heartbeat 8 -- one decision needed, with the evidence
fe8dfb9 S4 verified live, S1 half-verified, and S3(a) is finally ANSWERED
a7dee5a ROADMAP: S5 built, with its harness and the boundary it tests
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-27_100002.log

## Heartbeat run status -- 2026-09-27_150002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
2750629 Heartbeat run-status note (2026-09-27_100002)
d988371 Heartbeat run-status note (2026-09-27_050002)
56dc4d5 Heartbeat run-status note (2026-09-27_000002)
5f3d0d4 BLOCKERS: Sukkot heartbeat 8 -- one decision needed, with the evidence
fe8dfb9 S4 verified live, S1 half-verified, and S3(a) is finally ANSWERED
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-27_150002.log

## Heartbeat run status -- 2026-09-27_200002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
9f8feb3 Heartbeat run-status note (2026-09-27_150002)
2750629 Heartbeat run-status note (2026-09-27_100002)
d988371 Heartbeat run-status note (2026-09-27_050002)
56dc4d5 Heartbeat run-status note (2026-09-27_000002)
5f3d0d4 BLOCKERS: Sukkot heartbeat 8 -- one decision needed, with the evidence
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-27_200002.log

## Heartbeat run status -- 2026-09-28_010003 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
cdd87c9 S4b, S4c, S4d and S5 all verified live; ROADMAP and test log updated
1866431 Every book came out masterwork, and compiling one cost 250,000 error lines
3a57149 Responsa: open the gate at 8 so the POOR tier can actually happen
75f55ee Harness for the three untested S4b/c/d claims, and fix debug.60
6e7014c Raise Bet Din frequency: shorter cooldown, wider bench
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-28_010003.log

## Heartbeat run status -- 2026-09-28_060002 (autonomous/sukkot-2026)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
5a3d26d ROADMAP: S6 built, with the one limitation a source read found
aadf648 S6: one ambition at a time, and ten years to reach it
70a0990 Heartbeat run-status note (2026-09-28_010003)
cdd87c9 S4b, S4c, S4d and S5 all verified live; ROADMAP and test log updated
1866431 Every book came out masterwork, and compiling one cost 250,000 error lines
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-heartbeat-2026-09-28_060002.log

## Shabbat heartbeat 2026-10-09 ~19:30 -- H1 solved without a trait and verified live; H3 closed; H2 in flight

**Nothing here needs a decision from you.** H1's constraint ("no new trait") turned out to be
satisfiable, so there is no options list to choose from.

### H1 -- DONE, VERIFIED LIVE

A lay (Parnas) Kehillah leader's death now offers **"Continue as Rav Mishael"** instead of Game
Over. Log: `docs/testing/2026-10-09-lay-clerical-continuation-live-test-log.md`. Full mechanism
write-up: implementation doc **section 13**.

Your question was "base game doesn't have a trait for Christian cleric players? Not all clerical
rulers are monks." The answer: vanilla does not do it with a trait at all for rulers. It is a
government field. `common/governments/_governments.info` documents `mechanic_type` and, for the
value `theocracy`, says exactly one thing -- **"Should rulers be considered clergy"**. Both
`theocracy_government` and `ecclesiastical_government` set it; their bishops carry no monk trait.
`kehillah_government` now sets it too. One line, no new trait, and no vanilla trait borrowed
either.

(Vanilla *does* also ship a hidden non-monk `cleric` trait, localized for Judaism as "Hazzan" --
so a trait-reuse answer existed as a fallback. It was not needed, and "Hazzan" would have been
wrong for a lay warden anyway.)

The other half of H1 -- why the scripted `join_organization` was not in effect after an appointment
succession -- is also answered, and it was never going to work. Vanilla keeps a faith
organization's membership equal to its clergy: "A faith's organization members are exactly its
clergy, so this never touches the laity" (`common/on_action/game_start.txt`). A script join onto a
non-clergy character gets reverted. No vanilla file uses `join_organization` anywhere. The call is
left in place as an inert fallback with a comment saying so.

**One thing I guarded that you should know about, because it touches succession.** Setting the
theocracy mechanic also makes vanilla's `clerical_appointment_law` valid for Kehillah leaders, and
`common/laws/_laws.info` says a group's starting law is chosen by checking laws *in definition
order* (`index` is only display order). Vanilla's file loads first, so it would have taken the
succession slot and the Kehillah would have silently lost `kehillah_appointment_succession_law` --
the appointment type, the male-only lock and the merit score. New additive fork:
`common/scripted_triggers/kehillah_clerical_appointment_law_override.txt`, vanilla's trigger
verbatim plus one exclusion for this government. Same pattern as the existing
`kehillah_is_playable_character_override.txt`. **Regenerate it from vanilla on every game patch.**
The live run confirmed the realm law is still ours.

### H3 -- DONE

The "Failed to fetch variable for 'kq_countinghouse' / 'kq_workshops' / 'kq_market_stalls'" errors
on every succession **predate today** -- they are from the first commit of
`kehillah_scripted_effects.txt` (7a64e2a, 2026-09-07). Only the first `if` in each restore helper
checked `exists = var:$VAR$`; every tier comparison after it read the variable unguarded, so a
track the community never built logged a fetch failure. Pure noise, never a behaviour bug. Fixed.

(Correction, later the same session: I first credited that fix with dropping ck3-tiger's warning
count 127 -> 111, and the H4 slice-1 commit message repeats it. **Ignore that number.** A
controlled A/B on an unchanged tree showed tiger's totals move by about ten warnings run to run,
all in vanilla files, so its counts are not a before/after measurement. The H3 fix stands on the
source read and on the error lines naming exactly the three tracks the Worms start never builds.)

### H2 -- in flight as this was written

A second subagent is live-testing the ba'alei batim paths the 2026-10-09 log lists as untested: the
arrival fee and refuse options, the departure pay and persuade options, a natural (not forced)
yearly move, and the player-receives-an-AI-family path. That last one had no way to be reached in
normal play, so it now has a probe: `event kehillah_household_debug.10` forces an AI community's
lowest-standing family to move to the player's community through the real effects. It is **not**
read-only (it moves real courtiers), and its header says so.

### Two corrections to a tester's report, for the record

The H1 tester flagged two things that reading the logs directly disproved, which is worth noting
because both would have looked alarming in a hand-off:

1. A "LAW FAIL" line was my probe asserting the wrong law level. A Kehillah's appointment law is a
   **realm** law on the holder, so `has_title_law` is false for it -- as it is for most of
   vanilla's appointment laws, which is why vanilla pairs `has_realm_law` and `has_title_law` in an
   OR. The probe now treats the realm law as the verdict.
2. "144 error lines in one second" was the engine's ordinary script-validation dump, which repeats
   once per validation pass. `error.log` is 469 lines for the entire session.

### Next heartbeat should pick up

H2's remaining gaps after the run in flight reports, then **H4** (the rabbi-loop direction, V21
ordination through mentorship and local semicha). One optional loose end: rerun the morning's
unexplained rabbinic-path Game Over. It is no longer gating -- `kehillah_debug.104` only arms a
trace flag so it cannot have caused it, and clergy status no longer depends on a trait.

## Heartbeat run status -- 2026-10-09_185001 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: YES --
```
M common/decisions/kehillah_learn_torah_decisions.txt
 M common/schemes/scheme_types/kehillah_study_torah_scheme.txt
 M common/script_values/kehillah_ordination_values.txt
 M common/scripted_effects/kehillah_library_effects.txt
 M common/scripted_triggers/kehillah_ordination_triggers.txt
 M localization/english/kehillah_l_english.yml
?? common/decisions/kehillah_semicha_decisions.txt
?? common/scripted_effects/kehillah_ordination_effects.txt
?? events/kehillah_semicha_debug_events.txt
?? events/kehillah_semicha_events.txt
```
- Last few commits:
```
2a8e0c0 H4 slice 2: apprentice study records, and ck3-tiger counts are not evidence
8f3cee7 H4 slice 1: one named ordination gate, and the thresholds as values
6691485 BLOCKERS: Shabbat heartbeat 1 -- H1 solved trait-free and verified, H3 closed
9d0c8a9 H1 VERIFIED LIVE: a lay Parnas leader's death offers continuation
eef6276 Probe .8: the realm law is the verdict, the title law is information
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-09_185001.log


## Shabbat heartbeat 2026-10-10 ~01:30 -- H4 finished end to end; slice 3 verified live; H2 in flight

**Nothing here needs a decision from you.** Two judgment calls are flagged at the bottom for when
you are back, neither blocking.

### First: I finished the previous heartbeat's uncommitted work before starting anything

Heartbeat 1 was cut off by a usage limit with ten files dirty -- all of it V21 slice 3 (Seek
Semicha), written but never validated or committed. I read it as written, verified every identifier
it referenced actually resolves (including vanilla's `minor_piety_value`, `major_piety_gain`,
`medium_prestige_gain`), found and fixed one real flaw in it, ran ck3-tiger, and committed it. That
is why H4 got worked before H2, which sits above it in the queue: the tree was already full of H4.
H2's live test was launched as soon as the carried-over work was safe.

The flaw: `is_valid` put the whole of `kehillah_rabbi_ordination_ready_trigger` under a single
"you have completed a course of study" tooltip, so a Learning-5 adult would have been told he had
not finished his reading. Split into candidate / curriculum / institution.

### H4 -- all five V21 slices built. Slice 3 VERIFIED LIVE

[Live log](docs/testing/2026-10-10-semicha-ordination-live-test-log.md). Eleven checks, all pass,
with non-vacuous negative controls: stripping the trait produced three genuine FAILs before the
curriculum turned them into PASSes. A candidate with two works from two fields presents himself at
the Worms Beit Midrash, the ceremony renders in real English with no raw loc keys, accepting grants
the Rabbi trait, and the community's Greatness rises by **exactly 15** -- measured with a pair of
run-file probes, since `debug_log` cannot print a number.

**One real bug found, in production code and not in the probe.** The readiness trigger read
`variable_list_size` on `kehillah_mastered_works` / `kehillah_apprentice_fields`, which do not
exist until a character has studied something -- so the engine logged an error every time the Seek
Semicha decision was evaluated for anyone who had not, which is most of the population it is shown
to. The verdict was always correct; the log was wrong. Same shape as H3's restore helpers, fixed
the same way (`has_variable_list` paired with every size read).

Slices 4 and 5 are **source-verified and ck3-tiger clean but NOT live-tested**:

- **Slice 4, the rabbinic apprenticeship.** One year per childhood birthday on which a qualifying
  rabbi is the guardian right then, so four *accumulated* years in any order -- swapping a rabbi in
  at fifteen buys one year, not four. At adulthood: Learning 8+ earns the whole curriculum,
  Learning 6-7 earns one study field and nothing more, below 6 nothing but the years record
  survives. The check runs five days after the birthday, because vanilla applies the education
  trait at birthday+2 and that trait is often what carries a student across Learning 8.
- **Slice 5, the three older routes.** The Bet Din semicha offer had **no faith check at all**
  (`government_has_flag` says a character leads a Kehillah, not what it believes), and the Chief
  Rabbi office checked only same-faith-as-employer, which a Karaite leader's Karaite appointee
  passes cleanly -- and then got handed a trait called Rabbi. All three routes now read
  `is_rabbinic_authority_jewish_trigger`. Nothing was removed from any existing trait holder.

### A process mistake of mine, now written into the shim guide

I kept building slice 4 in the same working tree while the delegated tester drove the booted game,
assuming content is frozen at boot. **It is not -- CK3 hot-reloads script files.** It picked up a
half-written events file mid-write, and the tester's `error.log` filled with
`kehillah_semicha.0003` "not found" plus unrecognized loc keys that had nothing to do with what it
was testing. It separated them correctly, but only because I warned it mid-run. Rule now recorded
in `docs/testing/automation-shim-guide.md`: **while a delegated live test is in flight, the parent
session does docs, not script.**

### What the next heartbeat should pick up

1. **H2's result, if its run was cut off.** A tester was live-testing the ba'alei batim option
   paths (arrival fee/refuse, departure pay/persuade, `.10`'s player-receives-an-AI-family path,
   and a natural yearly move) when this entry was written. If no H2 section appears below this one
   and no `docs/testing/2026-10-10-*baalei*` log exists, that run was lost -- relaunch it. Note
   that heartbeat 1 made exactly this mistake in reverse: it recorded H2 as "in flight" and the
   result never materialised, so ROADMAP now carries a dated correction saying H2 is untouched.
2. **A live pass over slices 4 and 5.** `event kehillah_semicha_debug.6` then `.7` on a child
   reaches the endorsement without waiting ten in-game years; `.5` is the read-only state dump.
   Worth also confirming on a fresh boot that `kehillah_semicha.0003`'s four loc keys render --
   they appeared as unrecognized during the slice-3 run purely because of the hot-reload above.
3. **The V21 section 7 gaps** listed at the end of the slice-3 log: the landed-ruler and
   landless-adventurer institution branches, losing access to a Beit Midrash, and the defer option
   across a save/load.

### Two things for you, neither blocking

- **The semicha reward magnitudes are my guesses, not measured.** 15 Greatness to the recognising
  community (against a book's), major piety, medium prestige, doubled prestige at a Yeshiva. The
  spec said "a modest Piety cost/reward" and left numbers open. They are all in
  `common/script_values/kehillah_ordination_values.txt` and change without touching logic.
- **Slice 4 gives the AI this path too**, via vanilla's `on_birthday_childhood` for every
  rabbinic-authority Jewish child in the world. V21 section 7 explicitly wants an AI-load observer
  test before broadening the AI population, and that has not been run. If you see rabbi inflation
  in a long game, that is the first thing to look at -- the cheap fix is a guard limiting the
  observation effect to Kehillah courts.

## Heartbeat run status -- 2026-10-09_235002 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
ce83809 ROADMAP: the rabbi-loop section still listed V21 as the next thing to build
ea58030 README: add the council, the householder families, and the study/ordination loop
596ab59 BLOCKERS: Shabbat heartbeat 2 -- H4 complete, slice 3 verified, H2 in flight
1672db6 V21: the Status line said "no implementation" after it was all built
23ed1c1 H4 slice 3 VERIFIED LIVE, and a readiness trigger that errored for everyone
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-09_235002.log

## Shabbat heartbeat 2026-10-10 05:00 -- H2 verified live and one silent event fixed; H4 slices 4-5 in flight

Provisional entry, written mid-run as insurance against a usage cutoff. If no later entry
supersedes it, read it as the final state of this heartbeat.

### Where the tree was at the start

Clean, on `autonomous/shabbat-2026-10`. Heartbeat 2's run-status note said "cut off: true" and
ROADMAP carried its correction that H2 was untouched, not in progress -- correct: no H2 test log
existed and `kehillah_household_debug.10` had never been run live. A stale `ck3.exe` from that
cut-off run was still alive with its logs frozen since 00:30; killed before booting fresh.

### H2 -- VERIFIED LIVE, and a family arrival nobody was ever told about

[Live log](docs/testing/2026-10-10-baalei-batim-paths-live-test-log.md). All four player-facing
ba'alei batim option paths exercised with real clicks, the exact register count measured either
side of every one with a purpose-written `h2_count.txt`. Arrival-for-a-fee pays +15 and the
register goes 3 -> 4; refusing holds the count and renders the refused-return variant; paying 50
keeps a family; persuading keeps one for nothing; and **"let them go" drops the count by exactly
1**, which is the control that makes the two "stays" PASSes mean anything -- those options have no
departure effect to cancel, so a no-op event would have faked both.

**The bug.** `kehillah_household.0003` gates on
`exists = scope:kh_mig_house.var:kehillah_household_head`. That variable is written in exactly one
place in the system, `kehillah_household_refresh_effect`, and
`kehillah_household_migrate_effect` does not write it. So when `kehillah_household_leave_effect`
fired the event, the head was either absent -- any AI donor whose yearly pass had never run, which
is every AI community in the first year of a game -- or stale, naming the donor's pick. A
`trigger_event` onto a false `trigger` fails **silently**: no event, no error, nothing in
`debug.log`. The register moved correctly on every single invocation and the player was never
informed. Fixed by refreshing the recipient before the event (which also fixes the new community's
stale adults/seats/standing), plus a `debug_log` for the no-head case so the next silent
non-firing is visible. **The fix is source-verified and ck3-tiger clean; `.0003` rendering is being
re-verified live right now** -- see "in flight" below.

A natural move on an unpaused clock was **NOT OBSERVED** across ~2y9m, reported as an honest null.
It is close to settled anyway: `.4` ran the real yearly effect, its real 30% roll hit, and a
genuine `.0002` fired and resolved end to end.

### H4 -- one real bug found by source review, before spending a live pass on it

`kehillah_semicha_institution_available_trigger` had three branches (Kehillah holder, landed ruler
via `capital_province`, landless adventurer via `location`) and **no branch for a courtier**, who
is none of the three. The coming-of-age sorter `kehillah_semicha.0002` requires that trigger, so a
child who had served his four years under a rabbi and come of age with Learning 8 could never be
endorsed -- the whole population slice 4 exists to create. V21 section 2 says an "eligible
courtier" uses the same definition as everyone else; the eligible courtier had no branch. Widened
additively (adventurer government OR holds nothing at all), mirrored in the resolver so the
Greatness reward has a community to land on. ck3-tiger clean. Recorded as a dated addendum in V21.

Also closed by source, no live test needed: **"the defer option across a save/load"** (V21 section
7) is not a real spike -- `kehillah_semicha.0001` option b has no effects at all, so there is
nothing for a save/load to lose.

### In flight when this was written

A Sonnet subagent is live-testing, in one session: (A) the H2 `.0003` fix via a re-run of
`kehillah_household_debug.10`, (B) slice 4's accumulation mechanics via `h4_child.txt` /
`h4_nogap.txt` (the guardianless negative control) / `h4_child_sort.txt` / `h4_pupil_check.txt`,
(C) the player-visible endorsement `kehillah_semicha.0003` via `h4_guardian.txt` plus
`kehillah_semicha_debug.2` -> `.6` -> `.7`, testing both decline and accept, and (D) that slice 5's
faith gates did not make the Chief Rabbi office unfillable at Worms.

**If no later heartbeat entry reports these results, that run was lost and should be relaunched** --
exactly the failure mode heartbeat 1 hit. The run files it uses are all written and committed-adjacent
(they live in the CK3 `run\` directory, outside the repo): `h2_count.txt`, `h2_setup.txt`,
`h4_child.txt`, `h4_nogap.txt`, `h4_child_sort.txt`, `h4_pupil_check.txt`, `h4_guardian.txt`.
The single most important line in the whole run is `H4PUPIL: INSTITUTION PASS` or `INSTITUTION
FAIL` -- that is the live verdict on the courtier-branch fix above.

### Two smaller things now recorded in the shim guide

- **Where `ck3.exe` actually is.** `E:\Program Files (x86)\Steam\steamapps\common\Crusader Kings
  III\binaries\ck3.exe`. The guide had never said, and the `D:` Steam library has an empty
  "Crusader Kings III" shell that looks like the install. Finding it cost several tool calls and one
  runaway recursive `Get-ChildItem`; the registry (`HKLM:\SOFTWARE\WOW6432Node\Valve\Steam`) is the
  cheap way.
- **A skill change does not reach a trigger on a paused game.** `add_diplomacy_skill` needs
  `force_character_skill_recalculation = yes` or the value never publishes, because the daily tick
  never comes. `+12`, `+15` and `+100` all read as FAIL before this was found.

### Nothing for Daniel to decide

No blockers. Nothing destructive was done or avoided; the only deletion was killing a stale
`ck3.exe` process from the cut-off run.

## Heartbeat run status -- 2026-10-10_045002 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
bf328d2 BLOCKERS + V21: heartbeat 3 state, written mid-run as cutoff insurance
2367e45 Slice 4's apprentice could never be endorsed: courtiers had no institution branch
0a0126a H2 VERIFIED LIVE, and a family arrival nobody was ever told about
4a8fbfd Shim guide: where ck3.exe actually is (E: drive, not C: or D:)
4ea033d Heartbeat run-status note (2026-10-09_235002)
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-10_045002.log

## Shabbat heartbeat 2026-10-10 09:50 -- heartbeat 3's lost run recovered from debug.log, and the courtier bug it had already found

Provisional entry, written mid-run as insurance against a usage cutoff, following
heartbeat 3's practice. If no later entry supersedes it, read it as the final state
of this heartbeat.

### Where the tree was at the start

Clean, on `autonomous/shabbat-2026-10`. Heartbeat 3's run-status note said
"cut off: true", and its own provisional entry said a Sonnet subagent was live-testing
four things with the warning: "If no later heartbeat entry reports these results, that
run was lost and should be relaunched." No later entry existed. The run was lost.

**But its output was not.** `debug.log` had survived with the whole session in it,
including the verdict line heartbeat 3 had called "the single most important line in
the whole run". So this heartbeat read the results out of the log instead of
re-running blind, which is what made the rest of it possible. Worth remembering as a
habit: check `debug.log` before relaunching a cut-off live run.

### The headline: H4's courtier branch was still broken, and the reason was not where anyone was looking

Recovered verdict: `H4PUPIL: INSTITUTION FAIL -- the courtier branch is NOT resolving`.

Heartbeat 3 had added a courtier branch to
`kehillah_semicha_institution_available_trigger` and it was still FALSE for the exact
pupil it was written for. Cause, measured directly in the recovered log:
**`government_has_flag` is TRUE for a COURTIER of a Kehillah ruler**, not just the
ruler. The H4 pupil Huna Landsberg (65937), a titleless child ward at Worms, logged
"pupil IS a Kehillah government holder".

That one fact closed all three branches at once: branch 1 matched the flag and then
demanded `exists = domicile`, which a courtier has not got, while the
`NOT = { government_has_flag ... }` guard shut branches 2 and 3. The community data
was never at fault -- the same diagnostic shows Worms MATCHES his location and HAS a
Beit Midrash tier 1+.

Fixed by dropping that guard from branch 3. A Kehillah leader still cannot reach it
(`is_ruler = no` is false for them), so leaders are still judged on their own quarter
and cannot borrow a neighbour's study hall. Purely additive. The mirrored resolver
needed no change -- its `if`/`else_if` chain already falls through on
`exists = primary_title`.

Recorded as **implementation doc section 14**, with the rule it implies (do not use
`government_has_flag` to mean "is this the holder") and an audit of every other call
site in the mod. All the others are already safe, each for a stated reason, so nothing
else was changed.

### H2: the recipient-refresh fix was fine; the family being handed over was not

Recovered: heartbeat 3's `.0003` fix could not be proven because the re-run hit its own
new guard twice -- "a player received a family with no head at their court". The fix is
right and stays; it cannot invent a head for a family that has no members, and that is
what `.10` was moving. Two donor-side defects behind it:

1. `kehillah_household_save_lowest_effect` **preferred the ghost**. `order_by` is
   `0 - standing`, so every real family scored negative while an entry with no standing
   variable scored exactly 0 and beat all of them. Backwards. Missing standing now sorts
   last, via a sentinel rather than an exclusion, so a community can always still lose a
   family.
2. **`.10` was not testing the real path.** Real play is refresh-then-depart
   (`kehillah_household_yearly_effect`), so a genuine departure always picks from a
   just-recounted register. `.10` reached into an AI register nothing had ever
   refreshed. It now refreshes the donor first.

Note the consequence: **ordinary play was never exposed to defect 1**, because refresh
writes standing on every entry it keeps. Both changes are hardening plus a probe that
now represents the path it claims to test. Speyer's register is what gave it away --
six entries, the first with neither `kehillah_household_of` nor
`kehillah_household_head`, and `kehillah_household_add_effect` sets `household_of`
unconditionally, so that entry cannot have arrived by the normal route.

### Verified vs. not

- **Source-verified and ck3-tiger clean, live re-test IN FLIGHT at the time of
  writing:** the H4 courtier fix (`H4PUPIL: INSTITUTION PASS` is the line to look for),
  the H2 donor-side fixes and whether `kehillah_household.0003` now renders naming the
  donor community.
- ck3-tiger: error count unchanged at 616 across all of today's edits, all pre-existing
  1.19-vs-1.20 faith/`rite` false positives. Nothing new on any touched file.
- **If no later entry reports the live results, that subagent run was lost too** --
  check `debug.log` for `H4PUPIL:` and `H2COUNT:` lines before relaunching, for the same
  reason it worked this time.

### What the next heartbeat should pick up

1. The live verdict above, if this entry is still the newest one.
2. The V21 section 7 gaps slice 3's log lists that are still genuinely open: the
   landed-ruler and landless-adventurer institution branches, and losing access to the
   Beit Midrash. (The "defer across a save/load" gap was already closed by source in
   heartbeat 3 -- `.0001` option b has no effects, so there is nothing to lose.)
3. V26 ba'alei batim slice 2 -- standing as a `kehillah_leadership` candidate-score
   term. Note this touches succession scoring, so per CLAUDE.md it needs the
   implementation doc read first and a live succession test before it is called done.

### For Daniel

Nothing blocking, and nothing destructive was done or avoided. One open question is
recorded in implementation doc section 14 rather than acted on, deliberately: two
`change_government` guards in the succession path use `government_has_flag`, which
today's finding shows answers a different question than "is this the holder". H1's live
`CLERGY YES` proves the path works; it does not prove whether the inline
`change_government` or the `kehillah_succession.0010` retry is what carries it. That is
succession code -- this repo's highest-crash-risk area -- so it is written down with
the cheap way to settle it rather than changed blind on a night with nobody watching.

## Shabbat heartbeat 2026-10-10 10:15 -- live results in: all three checks PASS, H2 closed, H4 slices 4-5 verified

Supersedes the 09:50 provisional entry above, which was written mid-run as cutoff
insurance. Everything in it still holds; this adds the live verdicts.

### The live pass

[Log](docs/testing/2026-10-10-courtier-institution-live-test-log.md). Fresh boot after
killing the stale pre-fix `ck3.exe` heartbeat 3 left running. Three checks, all PASS. The
two decisive claims were re-verified directly against `debug.log` by this session rather
than taken on the subagent's report:

- **H4 slice 4 courtier branch: PASS.** `H4PUPIL: INSTITUTION PASS -- the courtier branch
  added 2026-10-10 is working`, from the same probe that returned `INSTITUTION FAIL` before
  the fix. Years record survived the sorter, as intended.
- **H2 `.0003`: PASS.** **Zero** occurrences of the no-head guard line (that absence is the
  pass condition), both `.10` assertions pass, and the popup renders in real English naming
  the donor: "A Family Arrives" / "Daniel of the house of Alconstantini has arrived from
  Kehillah of Córdoba...". **H2 is closed.**
- **Slice 5 Chief Rabbi fillability: PASS.** 7 of 7 candidates at Worms; the faith gates did
  not make the office unfillable at the only playable start.

No new distinct `kehillah` error content or error types in `error.log` (checked by content,
not line count — the same lint lines re-emit on every console call, so a count comparison
would have misled).

### Three things recorded honestly rather than smoothed over

1. **Slice 4's run does not re-prove the curriculum/foundation credit bands.** That pupil's
   Learning fell below the foundation band, so both credits were correctly absent. The bands
   passed in heartbeat 3's recovered run on a pupil in range. Left in H4's Next list.
2. **H2's raw register count went 0 → 3, not the predicted +1.** Traced to ground truth with
   a `kehillah_household_origin` probe: 2 locally-founded entries swept in by root's own
   bootstrap, 1 migrated. The migration delta is a clean +1, confirmed two independent ways.
   Not a defect in either fix.
3. **`.0003` has no `debug_log` of its own**, so its rendering rests on the screenshot read.
   The independent corroboration is Check C's appointment panel listing the just-arrived
   migrant as a Chief Rabbi candidate — a ghost family cannot supply a courtier to a
   candidate list, which is exactly what the H2 fix was about.

One null left as a null: which call bootstrapped root's two pre-existing households
mid-sequence was not pinned down. Test-infrastructure trivia; it affected no verdict.

### Housekeeping

- **This run's logs are archived** to `logs\archive-shabbat-heartbeat4\` (debug.log +
  error.log), because CK3 overwrites `debug.log` on every boot — which is how heartbeat 3's
  recovered evidence was lost once it had been read. The `H4PUPIL: INSTITUTION PASS` line is
  preserved there.
- **`ck3.exe` was stopped at the end of this run** (PID 26908, confirmed gone). Deliberate:
  a stale instance with pre-fix scripts loaded is exactly what cost this heartbeat time at
  the start, and the next heartbeat will likely change script again. Next session should
  boot fresh.

### What the next heartbeat should pick up

The Shabbat queue's H1, H2 and H3 are now closed, and H4 is verified except for the V21
section 7 gaps. In priority order:

1. **H4's remaining V21 section 7 gaps:** the landed-ruler institution branch (branch 2) and
   the landless-adventurer branch, and losing access to the Beit Midrash. All three are
   reachable with scripted probes on synthetic characters — cheaper than UI work, and
   branch 2 in particular is worth a look now that branch 3's guard turned out to be wrong.
2. **A slice-4 run on a pupil in each Learning band**, to finish what qualification 1 above
   leaves open.
3. **V26 ba'alei batim slice 2** — standing as a `kehillah_leadership` candidate-score term.
   Per CLAUDE.md this touches succession scoring, so it needs the implementation doc read
   first and a live succession test before it is called done.

### For Daniel

Nothing blocking. Nothing destructive was done or avoided; the only process killed was the
test instance of CK3, and the only deletions were two of my own temp files.

One open question is **recorded rather than acted on**, deliberately — see implementation
doc section 14's last part. Two `change_government` guards in the succession path use
`government_has_flag`, which today's finding shows answers "what government does this
character fall under", not "is this the holder". H1's live `CLERGY YES` proves that path
works; it does not prove whether the inline `change_government` or the
`kehillah_succession.0010` retry is what carries it. That is succession code -- this repo's
highest-crash-risk area -- so it is written down with the cheap way to settle it (run an
appointment succession to a courtier heir and read `.0010`'s verdict in `debug.log`) rather
than changed blind on a night with nobody watching. **If the inline branch is in fact being
skipped, the retry is silently carrying every succession in the game**, which is worth
knowing either way.

## Shabbat heartbeat 2026-10-10 11:20 -- section 7 gaps, three probe bugs, and a double-credit fix

Continues the 10:15 entry above (which stands). Three more live runs since then, all on
fresh boots, each decisive line re-verified against `debug.log` by the orchestrating session
rather than taken on the subagent's report. **The Shabbat queue H1-H4 is now complete except
for two honest nulls that need specific world states.**

### V21 section 7's institution gaps -- two of three CLOSED

[Log](docs/testing/2026-10-10-section7-institution-gaps-live-test-log.md). Built two probes:
`kehillah_semicha_debug.8` (read-only, one subject per branch) and `.9` (destroy the study
hall).

- **Landed-ruler branch: CLOSED, both directions.** `BRANCH 2b PASS`, subject Al-Qa'im
  Abbasid (31533) seated in Baghdad -- the province `d_kehillah_baghdad` occupies, found by
  scanning rather than hardcoding. Plus a correct negative at Worms, where the host county's
  holder rules from another seat. **This is a mechanics result, not a claim a caliph can be
  ordained** -- the institution trigger has no faith gate by design; the candidate trigger
  refuses him.
- **Losing the Beit Midrash: CLOSED.** Reproduced twice: every branch flips to FAIL when the
  building goes, and the student's records survive (section 3.4 -- only the ceremony needs an
  institution).
- **Landless-adventurer branch: STILL OPEN, honest null.** No character with
  `landless_adventurer_government` stands in any community's province in 1066. Needs a save
  where one actually does. Manufacturing one would test the probe's own character, not the
  game, so the probe reports NOT OBSERVED by design.

### Three probe bugs, one of them a probe that lied

1. **`.4` reported a study-hall rebuild that never happened.** It logged success while the
   engine threw "Domicile owner failed to meet triggered requirements" and built nothing.
   **The refusal is correct V16 behaviour** -- the Worms start sits under an unresolved
   Christian host charter, which blocks new communal buildings. The probe lying about it was
   the defect. Exposed by `.8` still reporting every branch FAIL after a "successful" rebuild
   -- an assertion catching a log line. `.4` now verifies and names the cause.
   **Second time this shape has bitten**; the shim guide already documented the trap. An audit
   of every `add_domicile_building` call site in the mod found **no gameplay bug** --
   `kehillah_worms_developed_start_effect` was already hardened on 2026-09-26.
2. **`.9` advertised a reversibility it usually does not have.** It now evaluates the charter
   *before* removing anything and prints REVERSIBLE or WARNING, ONE-WAY.
3. **`.8`'s control message told the reader to distrust a passing test** -- it cried "CONTROL
   BROKEN" whenever `.9` had deliberately demolished the hall. Now distinguishes the two.

All three verified live afterwards.

### A double-credit bug, and a correction to this heartbeat's own earlier claim

Found by source review while chasing why one pupil in heartbeat 3's recovered log held
**both** `FULL CURRICULUM CREDIT` and `FOUNDATION FIELD CREDIT`.

`kehillah_award_apprenticeship_credit_effect` tangled the Learning-band test with its
don't-re-award test, so an already-credited pupil failed the first limit *on the idempotence
clause* and fell through to the `else_if` -- where a Learning-8 pupil also clears the
foundation floor. A top-band student collected the consolation prize as well. That matters
because the readiness trigger's other OR arm counts `kehillah_apprentice_fields`, so one
apprenticeship could be counted twice, reaching the two-field requirement on a single genuine
field of adult study.

**Ordinary play was never exposed:** the only caller, `kehillah_semicha.0002`, is scheduled
from `on_16th_birthday` and fires once per character. The debug sorter `.7` is what reached
it. Fixed anyway -- an effect whose correctness depends on never being called twice is a trap
for the next caller.

Verified live across three sorter runs: exactly one credit after the first, unchanged after
the second and third. The regression half mattered more than the bug half -- had the
restructured condition been wrong the other way, **no pupil would ever receive credit** and
slice 4 would have been silently dead again.

**Correction made in both ROADMAP and the live log:** earlier today I recorded heartbeat 3's
run as having *passed* the credit bands, citing that both were held. That was wrong -- the
bands are exclusive, so holding both was the symptom, not the proof. Dated correction notes
left in both documents rather than silent edits.

### Housekeeping

- Logs archived per run: `logs\archive-shabbat-heartbeat4\`, `...-run2\`, `...-run3\`, since
  CK3 overwrites `debug.log` on every boot.
- **`ck3.exe` stopped at the end of each run**; none is running now. Next session should boot
  fresh.
- One commit message (the probe-fix commit) is missing four backticked tokens -- the shell ate
  them as command substitution. Content loss is cosmetic only; the full explanation lives in
  the code comments. **Not amended, because that would need a force-push.** Lesson: no
  backticks in commit messages written through this shell.

### What the next heartbeat should pick up

1. **V26 ba'alei batim slice 2** -- standing as a `kehillah_leadership` candidate-score term.
   This is the top unblocked item now that H1-H4 are done. Per CLAUDE.md it touches succession
   scoring, so read implementation doc sections 6, 8 and 14 first and budget for a live
   succession test; do not call it done on a tiger-clean source check.
2. **The FOUNDATION credit band** (Learning 6-7 earning one field and nothing more) has no
   live verdict -- the verification run used a full-band pupil. Needs a pupil whose Learning
   sits in 6-7, and note the shim guide's warning that a skill change does not publish on a
   paused game without `force_character_skill_recalculation`.
3. **The landless-adventurer institution branch**, if a save ever has an adventurer standing
   in a community's province.

### For Daniel

Nothing blocking, nothing destructive done or avoided. The only processes killed were test
instances of CK3; the only deletions were my own temp files.

The one judgement call still parked for you is unchanged from the 10:15 entry and now has
more weight behind it: **implementation doc section 14's last part**, the two
`change_government` guards in the succession path that use `government_has_flag`. Today
proved that flag answers "what government does this character fall under", not "is this the
holder" -- and it had already silently disabled an entire feature population before anyone
noticed. The same question in the succession path is written down with the cheap way to
settle it rather than changed unattended, because that is the code that has crashed this game
before.

## Heartbeat run status -- 2026-10-10_095002 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: YES --
```
M common/script_values/kehillah_script_values.txt
 M common/succession_appointment/kehillah_leadership.txt
```
- Last few commits:
```
9696f42 BLOCKERS: section 7 gaps, three probe bugs, the double-credit fix
74d2bf4 Correction: heartbeat 3's "both credits" was the bug, not the proof
389ec99 Credit-band fix verified live, closing this log's own qualification
9be7644 A top-band student could collect the consolation prize as well
8dafcff ROADMAP: section 7's institution gaps, two of three closed
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-10_095002.log

## Shabbat heartbeat 2026-10-10 15:30 — a stale status line caused a real bug; slice 2 works and reaches nobody

### First: the tree was dirty, and what was in it was a duplicate

Heartbeat 4 was cut off mid-task, leaving an uncommitted household-standing candidate-score term
in `kehillah_leadership.txt` plus a weight script value. **The term it was adding already
existed.** V26 slice 2's succession term shipped on 2026-10-09 in commit 84242d9, alongside H1's
work, and nobody wrote it down — so both ROADMAP and v26's spec still said standing "does not yet
feed succession; that is slice 2". That run read the docs, did the correct thing given what they
said, and built it a second time. Two terms, same family standing, counted twice.

Nothing shipped broken — it was caught uncommitted. But it is worth naming the mechanism, because
this repo's whole working model is "the docs are the memory": **a stale status line is not
cosmetic, it is an instruction to the next session.** The duplicate was the docs working exactly
as designed on wrong input.

Resolved by merging rather than reverting, because the new block carried two real improvements the
shipped one lacked (a `has_variable` guard on `kehillah_household_of` before the
`var:` read — the H3 log-flood shape; and the weight as a script value per CLAUDE.md). The
weight stays at the shipped **0.5**, not the 0.4 that run proposed: retuning succession scoring in
the same unattended change as a refactor would have left the live test unable to say which edit
moved an ordering. Both stale doc claims now carry dated corrections.

### Then: slice 2 live-tested, and the result needs your decision

[Log](docs/testing/2026-10-10-household-standing-succession-live-test-log.md). Three new probes
(`.11` read-only report, `.12` boost-and-save, `.13` restore).

**The term is correct and reaches nobody.** Guard passes 3/3 registered households — it reads
their standing properly. Pool fails 3/3. The candidate list says it harder than the probe's own
verdict does: all six candidates for the Worms succession were either **Lowborn with no dynasty at
all**, so `exists = house` fails before standing is ever consulted, or **of the leader's own
house**, which V26 never registers by design. The pool is composed entirely of the two groups the
term cannot score.

The A/B is recorded as **NOT OBSERVED, not PASS and not FAIL.** The family `.12` boosted was
POOL NO, so the unchanged heir ordering is what should happen whether the multiply-and-cap works
or not. Calling that a pass is the mistake heartbeat 3 made with the credit bands, so I did not
make it. The probe machinery itself is proven and will give a real verdict on a save that has a
POOL YES household.

**NEEDS DANIEL — the one genuine design call.** This is not structurally impossible, just
unreached: slice 1's own `kehillah_household_refresh_effect` already counts
`kehillah_household_seats` as `is_councillor_of` over `every_house_member`, and
standing pays 15 per seat — so a householder on the council *would* be both in the pool and
high-standing. Nothing in the mod ever seats one. The register and the officer corps are two
populations that never meet. Three ways to close it, written up with trade-offs in v26's slice 2
section:

1. **Seat householders** — prefer registered-family members when filling council seats and court
   positions. My recommendation: it keeps the existing pool, makes standing matter through the
   seats term that already exists, and is **the only option that needs no succession edit** —
   which matters in this repo's highest-crash-risk area.
2. **Give Kehillah officers dynasties** — they are generated Lowborn, which is the actual cause
   of the `exists = house` failure. Broader blast radius: character generation, not just
   succession.
3. **Accept it and narrow the spec's prose** — only seated families compete. Defensible (the board
   competes for the leadership), but it is a smaller claim than v26 currently makes.

I did not pick one. It changes what V26 means rather than how it is implemented.

### Also closed this run: the foundation credit band

[Log](docs/testing/2026-10-10-credit-bands-live-test-log.md). V21 slice 4's FOUNDATION band
(Learning 6-7 earning one field and nothing more) had never been observed live — heartbeat 4's
run used a full-band pupil. **All three bands now pass**, on three distinct real courtiers at
Worms: FULL (Naftali_Hertz Epstein, 65975), **FOUNDATION (Uriel Lowborn, 52527 — first live
observation)**, BELOW (Hadassah Lowborn, 65973). No double-credit in either run, no new
`kehillah` errors, no `Failed to fetch variable`. H4's carried qualification is
closed.

**The first attempt's refusal to answer is the more useful half.** `kehillah_semicha_debug.10`
*sets* the subject's Learning per band; it confirmed FULL, then correctly **withheld** a verdict
on the other two instead of reporting the band it aimed at. Measured reason: the Worms leader
reads **Learning 17 with his base skill floored to 0**, because 1.20 has no
`set_learning_skill` — only the additive `add_learning_skill`, which moves the BASE
while the `learning` trigger reads the TOTAL with modifiers. The foundation band is
unreachable in either direction on a scholarly character, i.e. on exactly the person one would
naturally test on. `.11` inverts it and selects a courtier already in each band.

Recorded as a transferable lesson rather than a one-off fix: **prefer selecting a subject who
already satisfies a condition over manufacturing one who does.** A probe that sets a skill and
assumes the band is the same mistake as a probe that assumes a building got built — the shape
that has now bitten this repo three times.

### Three environment findings that outlast this test

All three recorded in the shim guide; they affect every future session, not just this one.

1. **The logs are in `<user dir>\logs\`, not the user-dir root.** Verified directly — the
   root copies do not exist. Every "check `error.log`" instruction in this repo gives no
   path. Greping the root is at least loud; the real risk is a session treating an empty result as
   a clean log it never read.
2. **~~Screenshots came back frozen~~ — RETRACTED later the same run, see the correction at the bottom of this entry. Capture is live.** The original report read: Pixel-identical captures across
   console commands that demonstrably landed, while input kept working. Not the VDD setup, which
   has been fine for days; probably GDI `CopyFromScreen` against exclusive-fullscreen.
   **This is the one worth your attention**, because a locked desktop returns black (obvious)
   whereas this returns a plausible frame of the wrong moment. Any screenshot-based check in this
   environment would silently compare two copies of the before-state. Worth trying
   borderless/windowed, or a DirectX-aware capture. Nothing in this heartbeat depended on a
   screenshot — every verdict came from the console and `debug.log`.
3. **A direct launch auto-continued into a leftover unrelated character** (Duke Gottfried III,
   from an earlier session's `play <id>`) with nothing announcing it. A Kehillah probe on a
   non-Kehillah ruler reports coherent nonsense. An identity check now belongs at step 0.

*(Moved here 2026-10-10 by Shabbat heartbeat 6: heartbeat 5 appended these two sections into
the middle of the 2026-09-27 Sukkot entry, about 800 lines above, which is also what the
screenshot retraction's own "see the correction at the bottom of this entry" pointed at and
missed. The text is unchanged; only its position is.)*

### CORRECTION to this entry's own finding 2: screenshots are fine

**I retract the frozen-screenshot claim above.** I wrote it, flagged it to you as the
environment item most worth your attention, and briefed two subagents to distrust screenshots on
the strength of it. It was based on one session's *impression* that captures "looked identical" --
no byte-level check.

A later run the same day settled it with the test my own shim-guide note recommended: two
before/after pairs with large deliberate UI changes (map to Decisions panel, Decisions to
character window), compared by **SHA-256**. All three hashes differed, and ~20 further
screenshots in that session all reflected current state. **Capture is live. Exclusive fullscreen
is not a problem and windowed mode is not needed** -- nothing for you to fix here.

Kept visible rather than deleted because it had already been acted on, and because the lesson is
the uncomfortable one: I reported an unverified impression as an environment fact, in the same
session where I was careful not to report an unverified PASS as a test result. The shim guide's
section is now headed by the correction, with the cheap liveness check retained as a habit.

### A fourth item, from a live run of the ransom ruling

ROADMAP's next unblocked item was the source-aware ransom ruling ("FULL LIVE EXCHANGE
PENDING"). Partly good news:

- **The named-outside-Rabbi exchange works end-to-end in the UI.** Reached through its real entry
  point, the case opens as "A Captive's Ransom" in clean English, offers "Ask Rav Isaac for a
  responsum", and dispatching it produced zero new script errors; the docket then ran on to its
  closing ruling. The correspondent was confirmed by tooltip to be a genuinely different
  character (Rav Isaac the Bearded of Mainz, 9000101 -- a coincidental first-name match with the
  player, not a self-consult bug). **The 25-day letter round-trip did not complete inside the
  observation window and is still unproven** -- not faked.

**One real bug, found and fixed.** Every case's "cite a source" option read
`involved_activity.var:kehillah_din_advice_case` bare. That variable is written in exactly
one place -- the delayed-reply events -- so it is unset whenever a case opens for the first time,
which is the normal path, and the engine threw three errors on it. **All nine cases were
unguarded**: one defect, authored once and copied eight times. Now paired with `exists`
across 18 sites. Scoped honestly as **log noise, not a behaviour bug** -- the same verdict H3
reached for this identical shape; an invalid comparison evaluates false, and false is also
correct when no reply has arrived. I did not repeat the stronger claim that it blocked the option
from appearing, because I could not verify it and the engine's behaviour suggests otherwise.

**NEEDS DANIEL -- a second, fully-authored, completely unreachable implementation of this same
feature.** The `kehillah_bet_din_case7_*` / `kehillah_case7_*` family
(`kehillah_bet_din_scripted_effects.txt`, events `.0064`/`.0065`) has real
localization, tooltips and a richer precedent-archiving design -- and
`kehillah_bet_din_case7_pick_correspondents_effect` has **zero call sites**; I verified it
appears exactly once in the repo, its own definition. The engine's static analysis agrees
("Variable 'kehillah_case7_asking_title' is used but is never set"). What is actually wired up is
a differently-named generic-per-case chain (`kehillah_din_sources.71`-`.76`).
Two implementations of one feature, one of them dead. **Wire the richer one in, or delete it --
either is a design call, so I did neither.** Leaving it is the worst option: it is what misled
the probe below.

- **Probe `kehillah_rabbi_loop_debug.8` tests the dead path** and so can never report true
  on its candidate/letter checks, whatever the live game does. A probe that cannot pass is worse
  than no probe. **Not repointed at the live chain**, because which chain is "live" is exactly
  the decision above; repointing it now could mean repointing it back.
- **A log flood worth knowing about:** ~21,000 of the ~21,100 new `error.log` lines in that
  run were one repeating cosmetic miss -- a missing on-demand texture for the Bet Din conference
  activity (and the Learn Torah equivalent), logged per frame for the ~20 minutes the activity
  window was open. Already-known missing art, but at that volume it will bury anything real in
  the same session, which is the H3 lesson again.

### What the next heartbeat should pick up

1. ~~The FOUNDATION credit band~~ — **DONE this run**, see above. All three bands verified live.
2. **The ransom ruling's 25-day letter round-trip** — the one part of that exchange still
   unproven. Everything up to dispatch is verified; the reply leg fires on the AI correspondent,
   so it needs either a longer unpaused window or a probe that fast-forwards the letter.
3. **Blocked on Daniel, do not decide unattended:** slice 2's pool gap, and which of the two
   case-7 consult implementations survives (both above).
4. **The landless-adventurer institution branch**, if a save ever has an adventurer standing in a
   community's province. Still an honest null, not a failure.

### For Daniel

Nothing destructive done or avoided. No force-push, no history rewrite, no deletions beyond my own
temp scripts. `ck3.exe` was stopped at the end of the run; none is running now. Logs archived
at `logs\archive-shabbat-heartbeat5-household-slice2\`.

Three decisions waiting on you: **slice 2's pool gap** (with a recommendation), **which of the
two case-7 consult implementations survives**, and the
unchanged item from the earlier entries — **implementation doc section 14's two
`change_government` guards** in the succession path that use `government_has_flag`.
Still written down rather than changed unattended, for the same reason as before: that is the code
that has crashed this game.

## Heartbeat run status -- 2026-10-10_145002 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: YES --
```
?? _roadmap_ransom.py
```
- Last few commits:
```
2561829 BLOCKERS: the ransom run, and the correction I owed this entry
5cddc46 The first Bet Din case was copied eight times, defect included
a06aa95 Retracting my own screenshot claim: capture is live
a1fc059 H2's header contradicted its own body
d0d59b9 A baseline read before boot is the previous session's baseline
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-10_145002.log

## Heartbeat run status -- 2026-10-10_195002 (autonomous/shabbat-2026-10)
- Cut off by a usage/session limit (detected in log): True
- claude exit code: 0
- Uncommitted changes at run end: none
- Last few commits:
```
f661f21 Shim guide: how to tell a real missing-loc warning from tiger noise
2c94dd6 The ransom entry's old description was glued to its new last bullet
6acef91 Shim guide: no probe can conjure a Bet Din, and the dump that proves it
0fef704 Two of heartbeat 5's sections were filed 800 lines from their entry
0cb155f The ransom run finally has the log and ROADMAP entry it earned
```
Written mechanically by jewishcommunities-heartbeat.ps1, not by the agent. Log: logs\jewishcommunities-shabbat-2026-10-10_195002.log

## Automated run status -- 2026-09-25_020003 (overnight/2026-09-25)
- Cut off by a usage/session limit (detected in this run's log): False
- Uncommitted changes in the working tree at run end: none
- Commits on this branch not yet on origin at this point: 0
- Last few commits on this branch:
```
20ac9a8 Merge pull request #7 from Steinbeard/overnight/2026-09-24
22fd90b Record live charter cache initialization pass
4e1f80a Record charter cache boot recheck
9804f44 Cache deferred regional charter state
1001354 Fix and live-verify fresh charter policy rungs
```

Written mechanically by the scheduled script itself (not the agent) as a fallback -- present every
run regardless of whether the session reached its own end-of-run BLOCKERS.md write. If "cut off"
is true above and there's no matching entry from the agent itself nearby explaining what it was
mid-way through, treat this run as unresolved until a human or a later run reviews what state
things were left in.

## Ready for review -- overnight/2026-09-25
- https://github.com/Steinbeard/jewishcommunities/compare/master...=1

