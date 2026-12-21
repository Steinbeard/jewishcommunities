# 2026-12-21 live log: the fix pass

**Status: both sessions done; the fixes in "After session 2" have not been seen in the game.** Two automated sessions, Worms 1066, game 1.21, only this mod loaded. The
checks are in the [checklist](2026-12-21-ways-of-reading-test-checklist.md), from "Fix pass after the first playtest".

## Session 1, after items 1 to 10

Boot 131 s. One real sitting of three cases.

| Item | Result |
|---|---|
| 1 | No doctrine notice in the first days. The ruling shows its "How it counts" line. |
| 3, 4 | Argument 73 / 11 / 16, citation 86 / 6 / 8 and 70 / 12 / 18. The factors add up to the chance each time. Nothing above 86. |
| 5 | "A sound traditional ruling", "a sound innovative ruling", and no gap where there is no style. |
| 6 | A tax case has the same four options in the same order. |
| 7 | The openings seen read cleanly, with their links. |
| 8 | Three columns, two rows, no scroll bar. "Could become ..." opens its list. The Torah Derash inspiration names no Midrash Lekach Tov. |
| 9 | The householder's reason was true in both cases. The newcomer's text and options agreed (posts open, none that fits). |
| 10 | An offered contract has a pin. An accepted one showed none. |

**Found, and fixed with item 11**
1. Hovering a citation option ran the whole inspiration measure on every frame: 85,000 script errors in one sitting. An
   option's tooltip runs hidden effects too. The deed is now recorded by a hidden event.
2. The Inspirations tab widened the window by some 25 pixels, so the tabs moved.
3. The favour contract window showed three raw text keys.
4. The citation screen was still headed "On Whose Authority?".

**Not run:** a failed docket; the recording option's tooltip; a philosophy inspiration; a newcomer who fits an open post.

## Session 2, commit `ae44f754`

Boot 106 s. One real sitting of three cases.

| Check | Result |
|---|---|
| Learning window | Title, close button and tabs stay in place on Books, Readings and Inspirations. Four cards seen, whole. Never seen with all six places filled. |
| Citation tooltips | Three options hovered for 5 to 7 seconds each: no error from the mod. |
| Citation title | "A Source for the Argument". |
| Why the ruling has its style | Right in all three rulings. Only the line for one sourced argument was seen; the lines for a majority, a tie broken by the player, and the first winning judge were not. |
| Tenet and warning (`kehillah_ways_debug.12`) | The warning went with the tenet, and the message names both. The tenet was added by script, not by a Synod. |
| Iyyun on the Talmud (`.11`) | Closed at depth 0, then open to depth 3, for 250 Piety and 20 Fulfillment; a step counts as forbidden study. The event and its costs show. The player's rite was made Karaite by script. |
| Restored priesthood (`.13`) | "No Canon Yet" is set. The slot was not looked at on screen. |
| Favour contract window | No raw keys. Potential Failures not opened. |
| Accepted contract | No marker seen at the patron's capital, as in session 1. The camera was still moving, so not certain. |

The inspiration errors in this session's log all lead back to the test's own setup script.

**After session 2, fixed and not seen in the game**
1. The sermon's closing option and the options that answer a letter carried the same error as the citation tooltip. They
   now use hidden events too, and a script test forbids the direct call.
2. The event that offers Iyyun on the Talmud spoke of trying the method "elsewhere". It has its own opening now.

**Superseded the same day.** Daniel ruled that the Talmud needs no exception, so the event, its costs and the depth that
`.11` tested above are removed. Karaites now read it by the general rule. That is not live-tested.

**Not run in either session:** the "It is little known" line; the festival choice in the sermon; the recording option's
tooltip; a failed docket; a philosophy inspiration; a newcomer who fits an open post; a tie or a majority of styles.

## Third live pass: the docket bar

One sitting of three sound rulings at Worms, on commit b699b9b8. New mod errors during the sitting: none seen.

- **The bar fills.** Empty with "Docket: no rulings yet", then about a fifth, two fifths and three fifths full at scores 1, 2
  and 3, labeled adequate, adequate and strong. It moves as soon as the ruling is shown. The third ruling's own line gave the
  same score. Set by script: -1 is empty and "failing"; 5 is full and "landmark".
- **The close gives one Stability line:** "The court settled waiting cases and won more respect. Stability: Major bonus from
  next season".
- **Not seen:** a docket that really failed. Setting the score to -1 after three sound rulings showed "The docket failed, but
  it settled some waiting cases. Stability: Major bonus", because the sound rulings' gains were already counted.
