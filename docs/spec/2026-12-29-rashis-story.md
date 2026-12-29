**Status:** built 2026-12-29, not yet seen in game. Daniel cut the first draft down ("just have one scene for finishing each commentary and a cool bonus you get for finishing both") and found the writing too sweet, so the last scene with a grandchild is gone and the opening was rewritten too.

**Depends on:** [how a story opens](../implementation/2026-12-27-how-stories-open.md), [writing sparks](2026-11-24-writing-sparks-v2.md). **Pattern:** [the Rambam's story](2026-12-26-the-rambams-story.md).

# Rashi's story

A story in the journal counts his two commentaries, which may come in either order. Three to seven weeks after each is finished, one scene. Writing both earns a reward. The books are written in the ordinary way.

## The scenes

**The Torah: "I Do Not Know."** Meir, checking the first copy, wants a line taken out: on one verse I wrote "I do not know what this teaches us."

- *Leave it in.* Piety.
- *Take it out.* Prestige; stress if he is honest or humble, and he is humble.
- *Then you find the reason.* Meir's Learning decides: much Prestige and a point of Learning for Meir, or a little Prestige lost.

**The Talmud: "Quoted Against Myself."** Yehuda interrupts a lesson with an old copy of my own notebooks, which says the opposite of the book. The text remembers whether I lent the notebooks out in the opening.

- *I was wrong then.* Piety.
- *Both are right.* My Learning against his: much Prestige, or stress and a little Prestige lost.
- *Buy up the old copies.* Gold, for Prestige and Talmudics experience.

If Meir or Yehuda has gone, the most learned person at home takes the part.

## The reward for both

Given with whichever scene comes second, whatever he chooses.

- **His books travel.** Every community of his rite that lacks them gets both commentaries for its library.
- **Parshandata**, for life: Learning +3, Prestige +1 a month, 20% more Learning experience. The students' joke: the name can be read "he who explains the Law", and belongs to a son of Haman.
- **House of Rashi**, for good: everyone of his house has Learning +1 and 10% more Learning experience. In history his grandsons led the next generation of scholars.

The amounts are not Daniel's.

## Rules

- Only the great commentary of each kind counts. If he spends the idea on a lesser book or loses it, it comes back within about half a year.
- If somebody else writes one of the two first, it is counted without a scene, and there is no reward.
- A scene waits while he is in prison. The story ends when both are counted, or at his death.
- New games only.

## What history says

- **Documented:** the line "I do not know what this teaches us" on Genesis 28:5. Many early manuscripts lack it, so it may not be his. Also a letter to the rabbis of Auxerre in which he owns to a mistake in his commentary on Ezekiel.
- **Traditional:** the name Parshandata for Rashi. When it was first used was not checked.
- **Invented:** that Meir objected, and the old copy.

## To look at in game

`event kehillah_rashi_debug.3` shows the Torah scene and `.4` the Talmud scene, in any game as Rashi; the second of the two carries the reward. They mark the books as written without making them, so use a save you can throw away. `.5` logs which communities of his rite have both.

1. A new 1066 game: the story in the journal at 0 of 2, and the opening on the second day.
2. Both scenes: portraits, the text fits, every tooltip.
3. After the second: both modifiers, and the books in another community's library.
