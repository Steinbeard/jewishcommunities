# Eldad traveller story: isolated boot attempt, 2026-12-16

**Status:** BLOCKED; the story and challenge were not live-tested.

A Terra tester launched the Eldad worktree in its isolated profile (PID 24616). The mod bookmark selector appeared. The tester selected 1066, where Eldad is not alive, and intended to return and select 867. The 1066 game stalled at 100% loading and became unresponsive, so the tester could not switch; only the identified isolated PID was stopped. The debug-events file was edited during startup, so this was not a frozen-source boot and cannot establish a regression. The startup error log had 4,794 lines, including orphan notices for the five console-only Eldad debug events; no post-boot baseline or individual challenge result was obtained. None of the duel odds, three outcomes, payment, progress, or UI were verified. Retry on an unchanged build with 867 selected, using the checklist in [the implementation note](../implementation/2026-12-16-eldad-traveller.md).
