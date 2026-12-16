# Eldad traveller story: isolated boot attempt, 2026-12-16

**Status:** BLOCKED; the story and challenge were not live-tested.

A Terra tester launched the Eldad worktree in its isolated profile (PID 24616). The mod bookmark selector appeared. The tester selected 1066, where Eldad is not alive, and intended to return and select 867. The 1066 game stalled at 100% loading and became unresponsive, so the tester could not switch; only the identified isolated PID was stopped. The debug-events file was edited during startup, so this was not a frozen-source boot and cannot establish a regression. The startup error log had 4,794 lines, including orphan notices for the five console-only Eldad debug events; no post-boot baseline or individual challenge result was obtained. None of the duel odds, three outcomes, payment, progress, or UI were verified. Retry on an unchanged build with 867 selected, using the checklist in [the implementation note](../implementation/2026-12-16-eldad-traveller.md).

## Opening scene attempt, 2026-12-16

A Terra tester started isolated PID 20224 using the `eldad-opening` userdir and this worktree's registration. The process remained responsive while loading, and its startup log reported GUI loading errors. The tester could not establish a playable 867 state or safely verify the fallback UI interaction. No opening, choice, rite creation, or reload assertion was made. The tester rechecked ownership and stopped only that PID; no mod files were changed. The game log was not established as a post-boot baseline.
