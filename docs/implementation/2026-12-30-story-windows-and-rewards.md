**Status: built 2026-12-30 at Daniel's request. Unit tests pass, no new xTiger reports. Not played.** Follows the same change to [David's story](2026-12-16-david-exilarch-story.md#the-window-and-the-reward-2026-12-30). Adds to [Eldad](2026-12-16-eldad-traveller.md), [Petahiah](2026-12-16-petahiah-travels.md) and [the Rambam's story](../spec/2026-12-26-the-rambams-story.md).

# Story windows that say what to do, and a reward at the end

| Story | What the window lacked | What finishing gave |
|---|---|---|
| Eldad | How to persuade a community, and what comes after three | Prestige, a book or a rite |
| Petahiah | How to record a community; that the notes must be arranged and then written | Nothing for the story |
| The Rambam | Everything: a bar "Chapters", 0 to 3 | Some prestige and piety |

## The windows

- **Eldad** has one text, since his story is one task done three times. The bar stays: it counts real communities.
- **Petahiah** has three steps: record ten communities, arrange the notes, write the account. Both bars stay.
- **The Rambam** has three steps: write the code, answer its critics, see how it is received. His bar is gone. If somebody else writes the code first, the window says so and names no reward.
- Which step is current: `common/customizable_localization/kehillah_story_steps_custom_loc.txt`.

## The rewards

For life, given by `kehillah_story_reward_effect`, defined in `common/modifiers/kehillah_story_reward_modifiers.txt`.

| Story | Modifier | Effects | Given |
|---|---|---|---|
| Eldad | *The Man from Dan* | +2 Diplomacy, +1 Intrigue, +1 Prestige a month, +5 opinion among Jews | With any ending of "Three Communities" |
| Petahiah | *Traveler to Far Communities* | +2 Learning, +1 Prestige a month, 15% faster travel | "The Circuit Complete" |
| The Rambam | *The Great Eagle*, his byname in history | +3 Learning, +1 Prestige a month, +10 opinion among Jews | The last scene, also if the Raavad banned the book; not if somebody else wrote the code |

A story already under way in a save gets both. One that was finished before this gets no reward afterwards; only David has that.

Not Daniel's: the names, the numbers, and that Eldad's reward is the same whichever ending he chooses.

`scripts/test_kehillah_story_windows.py` checks, for all four, that the window names the reward and that the reward is given.

## Rashi

He already had rewards (*Parshandata*, *House of Rashi* and copies for his rite), so only his window changed, the same day. It ticks off each commentary, or says that someone else wrote it first, says how to write the next one, and warns that another author can come first. It does not name the rewards: Daniel wants Parshandata to stay a surprise. The bar stays, since it counts real books.

## To look at

1. Each window: does the text fit, and does the reward's name show its effects on hover?
2. Petahiah after ten communities and fifteen notes: the second step, and the third once the decision is taken.
3. The Rambam once the code is written: the second step; and the third after the Raavad is answered.
4. The last event of each story: the reward in the option's tooltip.
5. Rashi: the window before and after the first commentary.
