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
