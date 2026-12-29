# CLAUDE.md

Guidance for Claude Code sessions working in this repository.

## Project

Focus on **jewishcommunities** — this repo. If a session's working directories also include
other mods (`SoJ2`, or anything else under `mod/`) or the `AGI-CK3` checkout, treat those as
tools/context only, not as the project, unless a session explicitly says otherwise. `AGI-CK3` in
particular is a separate, external harness (see Testing below) — never edit mod content there.

## What this mod is

**Jewish Communities** ("Kehillah") is a CK3 mod centered on a new playable government type: a
**non-landed Jewish diaspora community** inside a host realm, rather than a landed title. The
player leads a Kehillah — appointing officers, growing a communal Jewish Quarter (synagogue,
yeshiva, countinghouse, hekdesh, mikvah, sofer's workshop, and more), taking community decisions,
and living through succession as the community's leadership changes.

The design is organized around three long-term pillars, tracked as variables on the community's
title: **Prosperity** (population, economy, buildings, income), **Stability** (cohesion, dispute
resolution, protection), and **Greatness** (learning, piety, prestige, scholarship). The concrete
playable start is the **Kehillah of Worms, 1066**, using vanilla's own `judaism_religion` /
`rabbinism` faith and `heritage_israelite` / `ashkenazi` culture — no custom faith or culture
build-out.

The project has two tracks: **Track A (Diaspora Communities)** — the non-landed government type,
current and primary focus, proceeding in numbered phases — and **Track B (Landed Realms)** —
playable Jewish-majority landed polities, lower priority, picked up once Track A's baseline is
proven. Almost all current and near-term work is Track A.

## Documentation map — read before changing anything

This repo documents design and status obsessively; the docs are the source of truth, not
tribal knowledge. Every doc opens with a bold **Status:** line — always read that line first, it
tells you whether what follows is shipped, proposed, or abandoned.

- **[README.md](README.md)** — current feature list, install, version. Quick orientation only.
- **[ROADMAP.md](ROADMAP.md)** — **read this first, every session.** Current phase, what's
  verified live vs. not, and the single most current account of what's actually true right now
  (it is kept more current than README's feature list). Phases are sequential; don't build ahead
  of the current phase without a reason recorded in a doc.
- **`docs/spec/v1-kehillah-community.md`, `v2-pillar-economy-and-lifecycle.md`,
  `v3-meritocratic-succession.md`, `v4-regional-communities-and-batei-din.md`** — design specs,
  in version order. A later spec **supersedes
  a named section** of an earlier one in content, not in the repo — both stay, read the newest
  first and follow its cross-references backward only as needed. Check each one's Status line:
  some are "proposal, not implemented" — do not treat spec prose as a description of the current
  build.
- **`docs/implementation/v1-kehillah-implementation.md`** — records where the actual build
  **departs** from spec, and why. This is the authoritative account of what the code really does,
  including the history of past fixes. Read the section on the area you're touching before
  changing it.
- **[Forty Bet Din cases](https://claude.ai/artifact/ThnG3EoEaZ25U8mrF5UGob)** (a shared Claude doc,
  not a repo file) — **the canonical spec for the sefarim study system** (Daniel, 2026-12-22). Read it
  before changing how books, depth of study, standing or breadth count, or how a ruling uses them.
  Where any spec in `docs/spec/` disagrees with it, the Claude doc wins. What it does not cover (how
  a book is read, the odds of a reading, the interpretation tracks) stays in
  [the study rework](docs/spec/2026-12-14-study-rework.md) and
  [ways of reading](docs/spec/2026-12-20-ways-of-reading-addendum.md). Daniel edits the doc
  directly, so read it fresh each time, and propose changes to it as suggestions. If you cannot open
  it, say so and do not guess at its contents. What is built from it is recorded in
  [the ruling rework plan](docs/implementation/2026-12-22-bet-din-ruling-rework-plan.md).
- **[docs/implementation/vanilla-overrides.md](docs/implementation/vanilla-overrides.md)** — every
  vanilla file, definition and text this mod replaces: the checklist for each CK3 update. Generated;
  after adding or removing an override, rerun `python scripts/kehillah_vanilla_overrides.py`.
- **`docs/scenarios/worms-1066.md`** — the concrete playable start: setting, dates, IDs, verified
  against installed game files.
- **`docs/iteration/v1-iteration-notes.md`** — captured review notes, not decisions. Nothing here
  is approved for building until pulled into ROADMAP.md's phase list.
- **`docs/testing/`** — see Testing below.

When a spec, the implementation doc, and ROADMAP disagree on current state, **ROADMAP wins** —
it's the one deliberately kept current. ROADMAP says what is
built; for how the sefarim study system should work, the Claude doc above wins.

## Repository conventions

- Mod-specific files are prefixed `kehillah_` (e.g. `common/decisions/kehillah_decisions.txt`)
  to stay distinguishable from vanilla and from this mod's other content families (holiday
  content is `jewish_holiday_*`, separately). Follow this for new files.
- `common/` is organized by vanilla category (`decisions/`, `governments/`, `domiciles/`,
  `court_positions/`, `scripted_effects/`, `scripted_triggers/`, `script_values/`, etc.) — put new
  content in the matching vanilla folder, don't invent new top-level structure.
- New design docs should follow the existing convention: a bold **Status:** line at the top,
  dated, cross-referenced to the docs it supersedes or depends on. Don't silently edit an old
  spec to match a new decision — add a new doc or a dated addendum and say explicitly what it
  supersedes, the way `v2` and `v3` do to `v1`.
- Single branch (`master`), direct commits — this repo has no feature-branch workflow today.
  Don't introduce one unless asked. **The one standing exception is the scheduled overnight
  runs** (see "Overnight automation" below), which branch and push a PR-link instead of
  committing to `master` directly — that's deliberate, not a mistake to "fix" back to direct
  commits.

## Temporary files: keep them off C: (Daniel, 2026-12-29)

A full copy of this mod is 1.1 GB, and agents had left more than 40 GB of them in `%TEMP%`.

- Test copies, exports, save backups, screenshots and other bulky temporary files go to
  `E:\agent-scratch\<task-name>\`, not to the session scratchpad, `%TEMP%` or `/tmp`, which are on
  C:. New worktrees go to `E:\agent-scratch\worktrees\<name>`, never next to this folder in `mod\`.
- Copy the mod without its pictures and art sources (about 410 MB):
  `git archive HEAD -- . ':(exclude)docs/testing' ':(exclude)docs/images' ':(exclude,glob)scripts/*_sources/**' | tar -xf - -C /e/agent-scratch/<task-name>`
  Leave out `gfx` as well if the check doesn't need it. Reuse one copy instead of making another.
- Delete your own copies when the check is done, before your final answer. Never delete another
  session's folder without asking Daniel.

## Implementation approach

1. Check ROADMAP.md for current phase and status before starting anything.
2. Check the implementation doc for whether the area you're touching has an already-recorded
   departure from spec. Succession and government-law code is ordinary game code: build it the way
   the feature calls for (a real law on the laws tab, vanilla mechanisms), not around it. Its old
   crashes (implementation doc sections 6 and 8) were fixed long ago; they are not a reason to
   avoid laws or engine features. (Daniel, 2026-12-16: the old "highest-risk area" warning had led
   agents to bad design decisions.)
3. Prefer extending existing patterns (scripted triggers/effects, script_values for tunable
   numbers, the pillar-variable system) over inventing new mechanisms for something an existing
   one already almost does.
4. When a change is a real design decision and not just an implementation detail the docs already
   settle, write it down (a new doc or an addition to ROADMAP's backlog) rather than deciding
   silently — future sessions (including yourself) rely on the docs being the memory.

## Testing approach

See **[docs/testing/automation-shim-guide.md](docs/testing/automation-shim-guide.md)** for the
full mechanics and philosophy; summary:

- **Run `ck3-tiger` before anything else, on every session that touches script/loc/gui.** Use
  **xTiger** (the CK3 1.20 fork), installed 2026-10-21 at
  `D:\Documents_D\xTiger-1.6.10-portable\xTiger\ck3-tiger.exe`. Invoke as:
  `ck3-tiger.exe "C:\Users\Daniel\Documents\Paradox Interactive\Crusader Kings III\mod\jewishcommunities\descriptor.mod" --no-color`
  (add `--json` for machine-readable output), or through the `xtiger_validate` MCP tool (below).
  The old 1.19 tiger in `C:\Users\Daniel\Documents\ck3-tiger\` is superseded: on 1.20 it reported
  ~1,200 errors, almost all false positives on 1.20 tokens, against xTiger's 16. It catches
  duplicate IDs, malformed script, dangling
  references, and — critically — things that are silent in script but **crash the live game**
  (e.g. a bookmark referencing a portrait that doesn't exist). This is seconds, not minutes; there
  is no reason to hand-verify anything it already checks, and no reason to boot the live game to
  find a bug this would have caught standing still. Treat any `fatal`/`error` it reports on files
  you touched as blocking; `warning`/`tips` are judgment calls, same as a human linter. It doesn't
  know this mod's own custom logic (pillar thresholds, band gates, etc.) — that's still
  source-reading or a debug-event probe, below. **Its results can include false positives** — it's
  a generic linter, not one written for this mod's own scripted triggers/effects/values, so a
  flagged line is a strong lead to go verify against the actual vanilla/mod definition, not an
  automatic truth to patch around. Confirm what it's actually complaining about before changing
  anything on its say-so alone.
- **Prefer reading source over live-testing when the question is about logic**, not rendering —
  e.g. "does this gate check the right pillar" is answered faster and more reliably by reading
  the trigger than by playing to that state. Live-test only what source-reading can't settle.
- **When you do need the live game, script it before you screenshot it.** Source-reading first, a
  `debug_log`/`run <file>.txt` probe second (see below), and mouse+screenshot only for questions
  that are genuinely about *rendering* — does a tooltip show real text, does an option's wording
  match, does something a script already confirms exists actually show up where the player would
  see it. That includes confirming a boot didn't crash: check the process is still alive and
  `error.log` stayed clean, don't spend a screenshot on it — a screenshot is for "does this look
  right," not "did this happen." See the shim guide's "Testing philosophy" section for the full
  version of this split; it's worth reading in full before a live-test session, not just this
  summary.
- **When you do take a screenshot, downscale it before reading it back** (roughly a
  1024px-longest-side copy) — a raw native-resolution capture costs several thousand vision tokens
  *every time it's read*, and once it's in context that's every subsequent turn, not a one-time
  cost. See the
  shim guide's screenshot section for the exact snippet. Skip the downscale only when the check
  needs fine detail a smaller copy would blur.
- **Delegate a self-contained live-game check to a subagent (the `Task` tool) instead of doing it
  inline**, whenever the check has a clear pass/fail and doesn't need the running session's
  context to judge — "boot CK3, confirm it reaches the bookmark without crashing" is the canonical
  example. A subagent's tool calls and screenshots stay in its own isolated context; only its
  final report re-enters yours. This matters most for anything that relaunches the game, since a
  relaunch-and-verify cycle run inline drags every earlier cycle's context along with it — see the
  shim guide's "Delegate self-contained live-game checks to a subagent" section, written after the
  2026-09-08 overnight run burned a full 5-hour session budget in 50 minutes largely from 17
  in-line relaunch cycles.
- **Ship a hidden, console-only debug-events file per non-trivial feature** (the existing pattern:
  `events/kehillah_debug_events.txt`) — `event <mod_namespace>.<n>` entries that set state directly
  and/or report it via the `debug_log` effect into `debug.log`. This is the cheap, repeatable way
  to reach and inspect a state that's otherwise hard to get to in normal play (a specific pillar
  band, a specific loan/cooldown state, etc.), and it's reviewable in a diff like any other script.
- **For anything that needs the live game, prefer the `xtiger` MCP server** (registered for this
  project 2026-10-21 at local scope; `xtiger-mcp.exe` sits next to the validator above).
  `ck3_run` / `ck3_run_start` + `ck3_job` boot CK3 in debug mode to a bookmark, type console
  commands and report new `error.log` lines; `ck3_script` / `ck3_cases` run effect scripts through
  the `run` folder and return their `debug_log` lines; `ck3_events` fires events by id with
  per-event verdicts; `ck3_logs` reads logs (`since` returns only new lines); `ck3_keys` /
  `ck3_click` are for real UI checks. These return text rather than screenshots, so they are the
  cheap path. "Take over the screen" is enabled (`game_tests_background: false` in the app's
  `data\settings.json`); without it no console commands can be typed. `ck3_events` and character
  fixtures change the open game, so use a test save. **Read
  [docs/testing/xtiger-mcp-guide.md](docs/testing/xtiger-mcp-guide.md) before a live test.** It has
  the exact arguments for this mod (bookmark `bm_1066_kehillah_worms`, `play` = `d_kehillah_worms`),
  and the lessons from the first run (V49, 2026-10-21):
  - `ck3_run` refuses while any CK3 runs; never close a game another agent launched;
  - close the game you launched, by the PID in the job report;
  - do setup through `ck3_script`, not boot `commands`;
  - after any UI step, check `error.log` for tooltip-only error floods, which tiger cannot see.
- **Fallback when the MCP server is unavailable** (does a tooltip actually render, does a decision
  resolve correctly, does a UI panel show the right thing): CK3 is driven via
  `C:\Users\Daniel\Documents\AGI-CK3\src\ck3env\winkeys.py`'s keyboard and mouse `SendInput` shims
  plus screenshot readback — see the shim guide for exact usage, coordinate gotchas, and the
  `run <file>.txt` + `debug_log` probe mechanism for scripted state checks against a running game
  without touching the UI at all.
- Before live-testing, check `error.log` for a clean `kehillah`-tagged baseline so new errors are
  distinguishable from pre-existing ones (both playtest logs in `docs/testing/` do this).
- Record live-test sessions in `docs/testing/` following the existing dated-log convention
  (`YYYY-MM-DD-live-playtest-log.md`): what was tested, method, actual result, bugs found vs.
  known pre-existing ones. New files in `docs/testing/` are ignored by Git (Daniel, 2026-12-24: pictures bloat the
  repo). Don't force-add them; put what others need to know in the implementation note.

## Working autonomously

**If the task is open-ended** — "continue working on the mod", "what's next", or no specific task
given at all — go to **ROADMAP.md's "Near-term TODO" section** and work it top-down. It's kept in
priority order for exactly this situation. Before starting the top item, sanity-check it's still
accurate (the list is a snapshot from whenever it was last updated — it may already be done, or a
dependency it names may have landed since); if it's stale, correct the list as part of the work,
the same dated-correction-note way this repo handles every other stale claim, don't just silently
skip it. Only move to the next item if the current one is genuinely blocked on something outside
your control (most commonly: needs the user to live-test something first, or needs a judgment call
this doc's own "Working autonomously" guidance below doesn't resolve). Don't invent unlisted work
while an actionable, unblocked TODO item is still open.

**Don't stop mid-session to ask questions.** Infer the answer from ROADMAP.md, the specs, and the
implementation doc; if a genuine judgment call remains, make the more conservative or more
reversible choice, note the assumption in your commit message or in a doc, and continue. The docs
in this repo exist specifically so that decisions don't need to be re-litigated by asking — use
them.

The exception is anything genuinely destructive or hard to reverse (force-pushing, discarding
uncommitted work, deleting content, a change that would need real re-design if wrong) — pause for
those, same as normal. Everything else: decide, document, proceed.

**Commit (and push) at each natural stop point** — when a mini-feature is complete and its tests
(source-check and/or debug-event/log verification, per Testing above) pass. Small, frequent,
descriptive commits over one large one; this is how the existing history in this repo reads
(`git log --oneline`), match that granularity. Don't leave a working tree with a passing,
complete piece of work sitting uncommitted at the end of a session.

**If you skip an item in the Near-term TODO order, say so explicitly** — a line in the commit
message or a ROADMAP note ("skipping 1-2, they need a live playtest session rather than an
unattended pass; did 6 instead"). Working top-down doesn't mean rigidly refusing to skip a
genuinely-blocked item, it means never skipping *silently*.

## Overnight automation

**2026-09-25 correction — the nightly wrapper never actually ran an agent from 2026-09-09 through
2026-09-25.** Its launch line piped to `Tee-Object -Encoding utf8`; Windows PowerShell 5.1's
`Tee-Object` has no `-Encoding` parameter, so the pipeline failed to bind and the agent (Claude,
later Codex) never started. Each "overnight" branch got only the wrapper's mechanical status note;
all real work on those branches came from interactive sessions. Fixed in the script (now
`Out-File`). The wrapper also switched to Codex (reading `AGENTS.md`) around 2026-09-20.

**Shabbat heartbeat (2026-10-09 18:50 → 2026-10-11 ~06:00):** the task
`JewishCommunities-ShabbatHeartbeat` runs
`C:\Users\Daniel\Documents\claude-automation\jewishcommunities-shabbat-heartbeat.ps1` every 5 hours
on the shared branch `autonomous/shabbat-2026-10`, working ROADMAP's "Shabbat autonomous queue".
It is the Sukkot wrapper with a new branch, prompt (`jewishcommunities-shabbat-prompt.md`) and lock.
CK3 runs on a virtual display (VirtualDrivers VDD, installed 2026-10-09, duplicating the
2560×1440 desktop), so the physical monitor can be off.

**Sukkot 2026 heartbeat (2026-09-25 18:00 → 2026-09-28 morning):** a separate task,
`JewishCommunities-SukkotHeartbeat`, runs
`C:\Users\Daniel\Documents\claude-automation\jewishcommunities-heartbeat.ps1` every 5 hours. All
its runs share ONE branch, `autonomous/sukkot-2026` (not per-date), take a lock so they never
overlap, and work the "v0.1 milestone — Sukkot autonomous queue" in ROADMAP.md. The nightly
`JewishCommunities-OvernightDev` task is **disabled** for this window so it can't switch branches
under a running heartbeat; re-enable it after (`schtasks /Change /TN JewishCommunities-OvernightDev
/ENABLE`). The rest of this section describes the nightly task.

A Windows Scheduled Task (`JewishCommunities-OvernightDev`, on Daniel's machine) runs an
unattended instance of this same "Working autonomously" workflow at **2:00 AM America/New_York,
once a night**. (Was twice nightly at 1AM/5AM; cut to a single run 2026-09-08 to bound token
spend per night while token-efficiency work — screenshot downscaling, subagent delegation, see
Testing above — is still being iterated on. Fine to go back to multiple runs a night once that
lands.) Script: `C:\Users\Daniel\Documents\claude-automation\jewishcommunities-overnight.ps1`
(logs alongside it in `logs\`). It launches `claude -p ... --dangerously-skip-permissions` — no
one is present to approve tool calls, so these runs lean entirely on this doc's judgment rules.
If you're an interactive session picking up work after an overnight run, or you *are* one of
these scheduled runs, know the following:

- **These runs branch, they don't commit to master.** The wrapper script itself checks out (or
  creates) `overnight/<YYYY-MM-DD>` *before* Claude starts — this isn't a judgment call the
  session makes, the branch is just already checked out when the session begins. Everything
  scheduled runs commit goes there, never to `master` directly, and the branch gets pushed at the
  end of the run. This is the one deliberate exception to this repo's normal single-branch/
  direct-commit convention (see Repository conventions above).
- **No `gh` CLI / API token is configured on this machine**, so a scheduled run can't open the PR
  itself. Instead it writes a one-click GitHub compare link
  (`https://github.com/Steinbeard/jewishcommunities/compare/master...overnight/<date>?expand=1`)
  into `BLOCKERS.md`. **Check `BLOCKERS.md` and `git branch -a` for an open `overnight/*` branch
  before starting new work** — there may be a night's work sitting there un-merged and unseen.
- **`BLOCKERS.md`** (repo root, created on first use) is a running, dated log — newest entries on
  top — of anything a session (scheduled or not) would normally have paused to ask about but
  couldn't, or anything it's genuinely unsure is safe to do unattended. Format per entry:
  date/time, what was being worked on, what's blocking or uncertain, what's needed from Daniel.
  Mark an old entry `RESOLVED` with a one-line note once a later session addresses it — don't
  delete it.
- **Live-testing is best-effort on these runs.** If CK3 isn't reachable (not running, screen
  locked, etc.), a scheduled run doesn't block on it — it notes in `BLOCKERS.md` that the change
  is source-verified and `ck3-tiger`-clean but not live-tested, same as the Testing section's
  normal "prefer reading source" guidance, just with a lower bar for when live-testing gets
  deferred instead of attempted.
- **A run hitting its usage limit mid-task doesn't lose the record.** The full session transcript
  is always safe regardless — Claude Code logs every session incrementally to
  `~/.claude/projects/...`, not just at the end, so a hard cutoff never loses the conversation.
  What used to depend on the agent's own cooperation was the *human-readable* account: if a run got
  cut off before it reached its own end-of-session `BLOCKERS.md` write, nothing explained what it
  was mid-way through. The wrapper script now writes a mechanical "Automated run status" note to
  `BLOCKERS.md` itself after every run (branch, whether a usage/session-limit cutoff was detected
  in the log, any uncommitted files left in the tree, commits not yet pushed) and commits+pushes
  just that note — this doesn't depend on the agent ever getting there. Treat a run whose note says
  "cut off: true" with no matching explanation from the agent nearby as unresolved, and check
  `git status`/`git diff` on that branch before trusting it's in a clean state.
