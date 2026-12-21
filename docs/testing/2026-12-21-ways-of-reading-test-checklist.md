# Ways of reading: live-test checklist

**Status: BUILDING, 2026-12-21.** One section per stage of the
[overnight build brief](../iteration/2026-12-21-overnight-build-brief.md). Nothing here has been
checked in the game unless a line says so.

How to use it: load a game as the Kehillah of Worms, open the console, and type the event named in
each section. The lines it writes to `debug.log` start with `WAYS` and the stage number. The checks
marked **eye** need you to look at the screen.

## Stage 1: Homiletics folded into Midrash

- `event kehillah_ways_debug.1` gives you an old save's Homiletics and folds it. Every line should
  say `ok`, and Midrash on the Prophets should be at least 3.
- **eye** The Prophets' card lists Peshat, Remez, Midrash and Sod; the Writings' card lists Peshat,
  Midrash, Devotion and Sod. No card, tooltip or option says Homiletics.
- **eye** Sod on the Prophets or the Writings shows the line "Sod beyond the Torah" in its chance.
- **eye** Finish a step of Devotion on the Writings. The result shows its own passage (Psalm 51 at
  the first step), not a general line. `event kehillah_study_gallery.200` and `.300` page through
  every passage on the Prophets and the Writings.
- Load a save made before 2026-12-21 and let one January pass. Anyone who had Homiletics has at
  least that depth in Midrash on the same book, and no reward named for Homiletics is left.
