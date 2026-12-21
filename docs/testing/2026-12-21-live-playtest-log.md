# 2026-12-21 live playtest: ways of reading, all eleven stages

**Status: DONE, 2026-12-21.** Three short sessions after every stage was committed, Worms 1066, game
1.21, only this mod loaded. No crash. What still needs a person is in the
[checklist](2026-12-21-ways-of-reading-test-checklist.md); the build is described in the
[implementation note](../implementation/2026-12-21-ways-of-reading.md).

Method: the xTiger MCP tools (`ck3_run_start`, `ck3_script`, clicks and scaled screenshots). Debug
events first, screens second. Session 1 was run by a subagent, sessions 2 and 3 by the build session.

## Boot cost, for the number of slots for written books

| | Session 1 | Session 2 |
|---|---|---|
| Boot to a playable Worms | about 113 s | 92 s |
| Peak working set while loading | 8.1 GB | not read |
| Working set / private memory at the end | 12.0 / 14.8 GB | 12.0 / 14.9 GB |

The 100 slots stay. Nothing here compares 100 slots with 200; that needs its own measurement.

## What passed

| Stage | Seen |
|---|---|
| 1 to 4 | Debug events .1 to .4 with no `FAIL`. The grid prints Worms correctly: plain sense 4, Iyyun and Midrash 2, Devotion 2, nothing at 3. "Rabbinic (Written and Oral Torah)" fits its box in the rite window. |
| 6 | 88 of 114 cases can be cited by a judge with only Nezikin; 26 cannot, including every one the checklist names. The case text ends "The case turns on ..." with working links. |
| 8 | A written book spreads to its reader. The inspiration toast opens the Learning window on Inspirations, and the cards draw: checklist, historical work, empty places, Write live or greyed. They match the log. |
| 5 | Base rewards 10, 14, 18, 22, 26, 30. All four sermon screens open. |
| 7 | Two real sittings. One line for each cause, the limit line, the style's reward by size, each judge's style in the panel summary, AI judges citing. |
| 9 | Guarded Study lists its three doctrines. A Karaite's defiance opens Midrash and closes again. |
| 10 | A Rabbinic rite is offered the Chariot, Babylonian and Land of Israel canons only. After Torah Tradition is changed to Scripturalist in the same window, the slot offers Scripture Alone, the old canons go grey, and Create Rite is live once it is picked. |
| 11 | Scholar: all three scenes, contract completed, favor held. Merchant: all three scenes, the other ending. Courtier: all three scenes, the "not enough" ending; contract and tally both cleared. |

No tooltip floods, and no error from the religion, contract, reading, book or sermon files.

## Found and fixed

1. **The favour contracts stopped after they were accepted.** Saved scopes do not survive
   `accept_task_contract`. The people are now kept as variables on the contract.
2. **Debug events printed blanks.** `ROOT.Char` is empty in `debug_log`; `THIS.Char` works.
3. **A style with no source was hidden, not greyed.** All 114 citation screens now show it greyed.
4. **The greyed reason was a missing string.** A failed `custom_description` looks for a `NOT_` text.
   The same fault was already in the 14 older "cite a source" options; both are fixed. xTiger does not
   report it.
5. **Two favour chains at once shared one tally.** A second now refuses and logs `UNRUN`.
6. Favour text read "the synagogue at Kehillah of Tudela"; it now names the town. Not seen again in
   the game since the change.

## Found and left

**Balance, for Daniel**
- **A very learned judge gains nothing from depth.** The specified chance that a citation holds stops
  at 95. The Worms leader in session 2 (Learning 32) was at 95 for every citation, however deep.
- **Both sittings ended as failed dockets, though the player argued well in several cases.** A ruling
  counts as good only when at least two judges on the winning side argue well; a weak one takes a
  point away. These numbers are older than this work and were not changed.
- The Merchant's debug cast picked a patron in Spain for a story about a boat on the Rhine.

**Errors that were there before**
- `kehillah_revival_events.txt:63` and `kehillah_revival_effects.txt:11`: `add_opinion` with both a
  monthly change and a duration.
- `kehillah_resident_work_debug_events.txt:43, 48, 80`: `create_character` with no gender.
- About 20 mod files without a UTF-8 BOM.
- `gui/window_county_view.gui` and `gui/window_military.gui` are older than the 1.21 originals and use
  names the game no longer has.
- 406 lines at boot of "Object of type 'character' is not valid for 'KehillahFutureTitle_...'".
- A data error in `game_concept_kehillah_torah_desc`.
- The sermon toast shows its respect opinion lasting "126 years".

## Not tested

Old saves; Karaite, Malabar, Samaritan and Beta Israel players; a Synod's new motions; the event when
an AI author takes a niche; the title choice at the end of the writing scheme; the restored Kohen
Gadol; a story of the sages told in court (nobody at Worms had studied Aggadah in the Talmud).
