# Yeshiva academies and reach live check — 2026-12-05

**Status: LIVE PART NOT RUN (blocked); lint PASS.** A CK3 process owned by another test run was already
alive, so per the repo rules no game was launched or touched. Only the xTiger validator ran. Checks 1-7
are pending a free machine. Spec: [yeshiva-academies-and-reach](../spec/2026-12-05-yeshiva-academies-and-reach.md), section 9.

## Method

- Commits under test: fd207f54 and d1a6d20e (master, clean working tree at start).
- Process check (`Get-CimInstance Win32_Process -Filter "name='ck3.exe'"`): PID 9368, started 2026-12-05
  20:12:53, command line `-debug_mode -develop -userdir=C:/Users/Daniel/.codex/ck3-test/treasury-standalone-profile-20261205
  -window_title=Kehillah_Treasury_Standalone`. That is another agent's Treasury test game, in an isolated profile.
  It was not launched by this run, so it was left running and nothing was attached to it.
- xTiger 1.6.10 `ck3-tiger.exe descriptor.mod --no-color`.

## Results

| # | Check | Verdict |
|---|---|---|
| lint | xTiger on the mod | PASS: fatal 0, error 1037, warning 2107, untidy 37, tips 166. No finding mentions any `kehillah_academy*` file (grep on the full report). The totals are the usual pre-existing 1.21 false positives. |
| 1 | 867 bookmark, `.1` and `.5`, Gaon flags, Mattithiah and courtiers, no crash from the new title holder | NOT RUN (game already running) |
| 2 | 1066 bookmark, `.1` | NOT RUN |
| 3 | Scattering (`.2`, or `.3` then `.4`) | NOT RUN |
| 4 | Restore (`.6`, option a, decision visibility) | NOT RUN |
| 5 | Reach counts per tier (`.5`) | NOT RUN |
| 6 | UI heading and renown tooltip reach line | NOT RUN |
| 7 | error.log | NOT RUN (no new run to read; the other agent's profile is not ours) |

## Bugs

None found, none fixed. No code changed. The 867 start (a new holder added to `d_kehillah_pumbedita` in history)
has still not been booted, so the start-crash question stays open.

## To do

Rerun checks 1-7 when no `ck3.exe` is running, one launch per bookmark (867 first, then 1066).
