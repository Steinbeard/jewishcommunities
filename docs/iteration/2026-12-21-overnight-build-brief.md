# Overnight build brief: ways of reading and the systems that read study

**Status:** BRIEF for one build agent, 2026-12-21, at Daniel's request. **Done 2026-12-21**, all eleven stages. The design it
builds is in the documents below; this file is the order of work and the rules for the run. Record
what was actually built in ROADMAP.md and an implementation note, not here.

## Read first, in this order

1. `CLAUDE.md`, then ROADMAP.md's top entries.
2. [Ways of reading addendum](../spec/2026-12-20-ways-of-reading-addendum.md). **Section 12 is
   Daniel's decisions and wins over everything else,** including the addendum's own earlier
   sections and the two proposals below.
3. [Citations and sermons](../spec/2026-12-20-citations-and-sermons-read-depth.md).
4. [Sefer writing](../spec/2026-12-20-sefer-writing-and-study-depth.md).
5. [Bet Din topics](../spec/2026-12-14-bet-din-topics.md).
6. [The study rework](../spec/2026-12-14-study-rework.md), for what is built today.
7. Memory notes on generators: catalog regeneration procedure, compute before truncating shared
   files, GUI text volume costs memory, no effects or odds in loc, pillar changes as sizes, link
   concepts in UI tooltips, durations and option tooltips.

## Rules for the run

- **Step 0, before any edit.** The checkout holds a large uncommitted state (about 124 modified and
  91 untracked files on 2026-12-21, including the study generators and their output). Back it up
  with `tar --force-local` outside the repo, run xTiger for a baseline and save its report, then
  commit that state as one checkpoint commit, unchanged. Do not discard, reformat or "tidy" any of
  it. If a file in it looks half-finished, leave it and note it in BLOCKERS.md.
- **Work on `master`,** small commits, one per finished piece, pushed.
- **Change generators, not generated files.** Regenerate in the documented order and diff the
  output before committing. Regeneration reverts some hand-edited localization; check for that.
- **xTiger after every stage.** New `fatal` or `error` on touched files blocks the stage. Compare
  against the step 0 baseline.
- **Do not launch CK3 between stages.** Daniel wants everything built first.
- **Every stage ships** a console-only debug event that sets and reports its state, and a section
  in one live-test checklist file, `docs/testing/2026-12-21-ways-of-reading-test-checklist.md`.
- **Player-facing text:** no numbers for pillar changes (sizes only), no odds or effects in prose
  (use the game's tooltip systems), every named reading, book, tenet or tier linked, options in
  the world's voice, real selected characters in events.
- **Open points:** build to the recommendation recorded in the addendum, and list each assumption
  in the implementation note under "Assumed, for Daniel to overturn". Do not stop to ask.
- **Stop and write to BLOCKERS.md** only for something destructive or a change that would need
  redesign if wrong.
- **Hands off.** Daniel wants no check-ins. Do not message the session that started you or ask it
  anything; it will not answer. Decide, record the assumption, continue. Your only report is the
  final one, when every stage you can build is committed.
- **There is no time limit.** Work through every stage. If you must stop early, finish and commit
  the current stage cleanly first: a half-built stage is worse than a missing one. Say in ROADMAP
  which stages are done.
- **Stage 8 (writing) is settled and moves earlier (changed 2026-12-21, Daniel).** Its design is
  addendum section 13, "Writing, settled". Build it right after topics and before the stages that
  consume books, so sermons and citations are written against the final shape of a written book.
  If you have already built a consuming stage, do not redo it; check that it reads books only
  through their generic fields, as section 13's "Decoupling" rule requires, and fix it if not.

## Stages

Each stage names its source of truth. "A12" is addendum section 12. Build in the order 1, 2, 3,
4, 6, 8, 5, 7, 9, 10, 11.

| # | Stage | Source | Done when |
|---|---|---|---|
| 1 | **Homiletics removed.** Nevi'im: Peshat, Remez, Midrash, Sod. Ketuvim: Peshat, Midrash, Devotion, Sod. Books, bonuses, rewards and study moments moved as the table in addendum section 4 says, with A12's answers. Earned Homiletics depth becomes Midrash depth on that text, keeping the higher. New breakthrough passages for the three new tracks. | Addendum 4, A12 | no reader of the `homiletics` id remains; a debug event shows a migrated character |
| 2 | **The grid.** Six ways in rows, named by kind of text, as the grouping, name and colour in the library and study views. No ids merged. | Addendum 2 | the views group by row; tooltips name the way and link it |
| 3 | **Opening rules.** The six philosophy books teach Philosophy, not Remez. Reasoned Theology and Esotericism open the Scripture cell. Covenant Community favours Aggadah. The Kuzari as in A12. Craft bonus removed, chance and speed. | Addendum 3, A12 | a Rabbanite without the tenet who reads the Guide has Philosophy and not Remez |
| 4 | **Torah Tradition.** The Halakha Authority group and its four doctrines renamed in localization. A new Orit Tradition doctrine for Haymanot, added to the game's not-learnable list. The existing Kohenimic id becomes Temple Priesthood. | Addendum 7 | Haymanot holds the new doctrine; the Kohen-only headship no longer applies to it |
| 5 | **Sermons.** Base strength from Midrash depth on the subject's text (Peshat where Derash is forbidden). Scripture only. Wider citable books. | Addendum 5, A12; sermon proposal section 2 for the rest | the subject screen shows the depth used; a debug event prints the base for depths 0 to 5 |
| 6 | **Topics.** The topics proposal as written: every case gets one or two topics, every source its topics. | Topics proposal | all cases and citable books carry topics; a generator test fails on a case with none |
| 7 | **Citations and ruling styles.** The A12 formula, direct rulings through Iyyun or Pesak, the three styles, analogy by the best four orders, the code floor, the obscure-book conditions, responsa books without a penalty. She'elot are not touched. | A12; citations proposal for structure | a debug event prints hold chance and style for a fixed judge across six cases, including a tax case |
| 8 | **Writing.** Inspirations for niches with a visible checklist, up to two per discipline; a complete checklist unlocks Write a Sefer; no lesser tiers or lesser books. Niche limits. Courtier inspirations as the same object. Names: titled works, works known by their author, and three title offers. Slots raised after measuring boot cost. The Ledger tab of niches with room. Custom books get a form, a size and topics, and count for study, citations and sermons like historical ones. | Addendum section 13; it wins over A12 and the writing proposal | a debug event writes a custom commentary and shows a second character studying with its bonus |
| 9 | **Forbidden and discouraged.** The persuaded option shown for a forbidden way, with its costs. The Guarded Study doctrine with three options and a Synod motion that reuses the existing rite-doctrine motion. | Addendum 6 | a Karaite can accept Midrash and pays for it; a rite with Wary of Philosophy shows Remez as Discouraged |
| 10 | **One Canon slot.** Scripture Alone, Samaritan and Orit canons restored, shown by branch with `is_shown`. | Addendum 8 | each branch's rite holds a canon; the standing hover names it |
| 11 | **Contracts prototype.** One short chain each for the Scholar, the Courtier and the Merchant of the paper playthroughs: two or three steps, ending in a favour owed, reachable by debug event only. Read `docs/spec/v8-task-contracts.md` and `v11-task-contract-event-chains.md` first and confirm the existing contract system can carry it. Write a proposal document beside the prototype. This is for Daniel's evaluation, not a shipped feature. | Paper playthroughs | three chains run from debug events; the proposal says what was learned |

Stages 9 and 10 depend on game behaviour that has not been tried (hiding a rite doctrine, changing
branch during a reform). Build them, and put those two checks first in the live-test checklist.

## The automated live pass, last

Only after every stage that will be built is committed. Follow
`docs/testing/xtiger-mcp-guide.md`. Delegate it to a Sonnet subagent with a clear pass or fail:

1. Boot to `bm_1066_kehillah_worms`; confirm no crash and no new `kehillah` lines in `error.log`
   against a clean baseline.
2. Fire each stage's debug event and collect its `debug_log` lines.
3. Open the library, the study view, a sermon and a Bet Din case once each, and check `error.log`
   for tooltip floods after each.
4. Close only the game it launched, by PID.

Its job is bugs. Whether the features feel right is Daniel's guided testing afterwards. Record the
pass in `docs/testing/2026-12-21-live-playtest-log.md`. Fix what it finds only if the fix is
small and certain; otherwise list it.

## At the end

- ROADMAP.md: one dated entry per stage built, with its test status, and the Near-term TODO
  corrected.
- One implementation note, `docs/implementation/2026-12-21-ways-of-reading.md`: what was built,
  every departure from the documents, and "Assumed, for Daniel to overturn".
- The walkthrough page (`docs/study-walkthrough/index.html`) revised to the built design.
- The live-test checklist complete, most uncertain checks first.
