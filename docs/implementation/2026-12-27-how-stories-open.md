# How a story opens

**Status:** David's and Petahiah's openings rebuilt 2026-12-27 at Daniel's word; checked in source, not yet seen in game. Eldad's and the Rambam's are left as they were, also at his word. Changes the opening described in [David's story](2026-12-16-david-exilarch-story.md) and [Petahiah of Regensburg](2026-12-16-petahiah-travels.md).

Daniel found David's first event awkward and its picture wrong. Both openings had copied the look of vanilla's El Cid opening: a fullscreen event with the stock picture for becoming an adventurer (a blond European, a horse, a church), one button, and no effect.

## What vanilla does

| Story | Window | Portraits | Choices |
|---|---|---|---|
| Hasan Sabbah (`hasan_sabbah.1000`) | normal | himself and the preacher | 2 |
| Violet Poet (`ep3_story_cycle_violet_poet.0001`) | normal | the poet | 2: stay, or leave for Toledo |
| El Cid (`cid.0001`) | fullscreen | none drawn | 3, one of which declines the story |

`gui/event_windows/fullscreen_event.gui` has no portrait slots: portraits in the script of a fullscreen event are never shown. Vanilla mostly keeps that window for large turns, such as a struggle, a plague or the loss of one's land. El Cid is exiled in the event itself.

## The pattern

1. A normal window. Fullscreen only when the event itself changes the player's situation.
2. One scene, here and now, with a second real person in a portrait where there is one.
3. A background that fits the place.
4. Two or three choices that differ in effect, one of which declines the story.
5. The goal stands in the option's tooltip.

## What was built

**David** (`kehillah_david_story.0001`). Supper at Yosef ha-Nagid's house, with his brother Yitzhak. He goes back to Baghdad now (the travel planner opens with Baghdad set, his camp with him), goes later with some of Yosef's gold (`medium_gold_value`), or stays (no story; Yosef's opinion +20; he keeps his claims).

**Petahiah** (`kehillah_petahiah.1`). After morning prayers in our synagogue picture, with the leader of Regensburg. He leaves for Prague, the first stop of his book (the planner again), records Regensburg as the first community in his notes, or stays (no story; the leader's opinion +20).

- The options now begin the story, not the start hook. Declining sets the finished marker, so David's yearly backfill does not bring it back.
- The planner is skipped when he is already travelling, in an activity or in prison: a player can plan an activity before the event arrives on the second day. The story still begins.
- Closing the planner is allowed. The story has begun and he can leave whenever he likes.
- If Yosef or Yitzhak is dead (an old save), David's story begins without the scene.

## To look at in game

1. A new 1066 game as David: the room, the three portraits, the tooltips of all three options.
2. The first option: the planner opens on Baghdad and the camp moves with him. Then again with an activity planned before the event: the story begins and no planner opens.
3. The third option: no story in the list, and none after the new year.
4. A new 1178 game as Petahiah: the synagogue and both portraits; the second option shows one community and its notes in the story, and Regensburg cannot be recorded again on a visit.

## Added 2026-12-29: Rashi

**Status:** built at Daniel's word ("more of a story moment that happens earlier"). The files load without errors in an open game; the scene has not been seen from a new start. The full linter run ran out of memory beside that game, so only this scene and the files it needs were linted, without errors.

"What I Brought Home from Worms" (`kehillah_rashi.0001`) came 75 days in, and its two choices differed only in which track gained 5 experience. It now opens his game on the second day, as Eldad's and the Rambam's scenes do.

- **The scene:** ten hungry years on the Rhine, his wife's death, his notebooks, and his daughter's question about the first verse of the Torah. Yocheved and his mother Sarah are in portraits. If either is gone the text does without her.
- **The Talmud first:** 5 Talmudics experience, and *Notebooks Lent Out* for ten years (+0.5 Prestige a month).
- **The Torah first:** 5 Parshanut experience, and *Questions at Supper* for ten years (20% more stress loss).
- Both still give him the ideas for his two commentaries, and what he must study first has not changed.

The amounts and the ten years are not Daniel's. Later the same day the text was made drier, and the scene now begins [a story in the journal](../spec/2026-12-29-rashis-story.md), with one scene for each commentary and a reward for both.

To look at in game: a new 1066 game as Rashi, the event on the second day; three portraits; the text fits the window; both options' tooltips; then both ideas in the Learning window. `event kehillah_rashi_debug.1` shows the scene in any game as Rashi, `.2` logs the ideas.
