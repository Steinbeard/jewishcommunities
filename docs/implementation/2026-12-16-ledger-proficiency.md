**Status:** Source implemented 2026-12-16; visual and runtime checks pending.

# Ledger layout and track preparation

Daniel requested a wider ledger, compact set spines, explicit unread status, clearer mastery
labels, per-depth chance forecasts and a separate indication of method proficiency.

The window is 1320 by 830, allowing for its toolbar, the fixed list/card widths and margins.
Set spines use a fixed-width strip and fixed-width buttons. Seek a copy uses the existing
trait unlock in both list rows and the ledger card. Standing actions are separate lines.
The shared book card states whether the player has read the work, independently of tracks.

Method names use neutral, bronze, silver and gold text. These indicate current support for
that method **on this work**, not a new persistent skill or mastery award. They reuse the
existing track-help total: tenet/rite support, teachers, read or shelved commentaries,
family books, written guides and received instruction. Existing help thresholds give bronze
above zero, silver at 8 points, gold at 15. Hovering gives the total, thresholds and source
breakdown. Books and instructors can change this support even without gaining track depth.
The support total remains available after completing the track.

Unreached, accessible pips show a forecast with today's preparation. The generated chance
graph fixes the method, the student's target depth and the cost of preceding steps. It
retains actual teacher depth, frontier checks, all other chance factors and existing clamps.
Forecasts neither unlock tracks nor alter study resolution. Later pips assume preceding
depths have been completed; the tooltip explains this and the first-read requirement.

Validation: generator regression checks preserve teacher depth while fixing student target
and depth cost; all forecast references and pip targets resolve. xTiger baseline before the
change: 0 fatal, 1061 errors, 3261 warnings (existing reports). The post-change xTiger run reports the same counts: no new errors or warnings. Live checks remain pending.
Console `event kehillah_ledger_debug.1` logs the Torah/Peshat state, preparation and pip
encodings without modifying the character. Check a fresh and read work, a completed track,
bronze/silver/gold support, and all three sets, including expanded volumes. The project
requires a Terra tester for live control; no live control was used in this session.

## Addendum 2026-12-23: medal names removed, colours kept

Daniel found the Bronze, Silver and Gold wording in the track tooltip unclear and asked for it
to go, keeping the colouring. This supersedes "Hovering gives the total, thresholds and source
breakdown" above. The tooltip no longer has the support paragraph or the "Method proficiency"
line and its breakdown. The method's name on the card still takes its colour from
`kehillah_lib_help_size_<work>_<slot>`, with the same thresholds. The bonuses themselves are
unchanged; when a next step is open they are listed under "You" and "Help" in its chance.

Still to do, when no debug game is open (a loc save under a running game can crash it): delete
the unused `KEHILLAH_LEDGER_PROFICIENCY_*` keys from `kehillah_ledger_proficiency_l_english.yml`.
The `KEHILLAH_LEDGER_READ`, `KEHILLAH_LEDGER_UNREAD` and `KEHILLAH_LEDGER_PIP_*` keys in that
file are separate and stay.
