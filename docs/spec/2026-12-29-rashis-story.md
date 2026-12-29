**Status:** proposal, not implemented, 2026-12-29. Daniel asked for the spec; the build waits for his yes. Only the opening scene exists.

**Depends on:** [how a story opens](../implementation/2026-12-27-how-stories-open.md) (the opening scene), [writing sparks](2026-11-24-writing-sparks-v2.md). **Pattern:** [the Rambam's story](2026-12-26-the-rambams-story.md).

# Rashi's story

## The problem

His game opens with a promise: "I want to write both books." After that the game never mentions it again. In the campaign played for the wiki he finished the Torah commentary in 1077 and the Talmud commentary in 1090, and died in 1109. Each book got the same window as any other book, and the promise was never closed.

## The idea

A story in the journal that counts his two commentaries. About a month after each one is finished, one scene shows what it changed for somebody at home. When both are written, a last scene closes the story. The books are written in the ordinary way. No new system.

## How it plays

The two books may come in either order.

**1. What I Brought Home from Worms (built).** The story now starts here and appears in the journal, showing 0 of 2 commentaries. It remembers which choice he made.

**2. The Torah commentary is finished: "Yocheved's Question".** As a child she asked why a book of commandments begins with the making of the world. Now she is grown. I hand her the first page, and her question is the first thing on it, with an answer.

- *Read it aloud in the synagogue, a portion each week.* Piety, and a small gain in Stability.
- *Send the first copy to my teacher in Worms.* The library of Worms gets the book, and its leader thinks better of me. Prestige.

**3. The Talmud commentary is finished: "The Old Notebooks".** Yehuda ben Natan, who studies with me, has found a student learning from an old copy of my notes. In two places it says the opposite of the finished book. If I lent my notebooks out in the first scene, the text says that this is where the copy came from.

- *Call the old copies in and correct them.* It costs gold and some stress, and gives Talmudics experience.
- *Leave them. A boy with a poor copy still has something to learn from.* Prestige, and Yehuda, who is stubborn, thinks less of me.

**4. The last scene: "If I Had the Time".** Both books are written, and at least two years have passed since the second. A grandchild of ten or older has read the Torah commentary, and says that some of my answers are lovely stories but not what the verse says.

- *You are right. If I had the time I would write it again.* The grandchild gains Parshanut experience and a good opinion of me. I gain Piety.
- *Those stories are why people read it.* Prestige.

The story then ends. If no grandchild is old enough five years after the second book, Yehuda says it instead; if he is gone too, Rashi thinks it alone.

## Rules

- Only the great commentary of each kind counts, the one under his own name. If he writes a lesser one first and loses the idea, the idea comes back to him, as it does for the Rambam.
- If somebody else writes one of the two before him, it counts as closed, without a scene. If he wrote neither, the story ends without the last scene.
- If his teacher no longer leads Worms, the first copy goes to whoever does. If Worms has no community or already has the book, that choice is not offered.
- A scene waits while he is in prison. If its second person is dead or has left, the text does without them.
- The played campaign married his daughters to other men than history did, so no scene calls anyone a son-in-law.
- The story ends at his death.
- New games only.

## Smallest playable version

All of the above: three new scenes, one story, one debug file. Amounts use the game's own sizes (minor, medium).

Left out at first: his wine business; the letters from Worms in 1096; weddings for his daughters; his commentaries on the Prophets and the Writings.

## What history says, and what is invented

- **Documented:** his comment on the first verse asks why the Torah begins with creation. His grandson Shmuel (the Rashbam) writes that they argued about the plain meaning, and that Rashi admitted he would write new commentaries if he had the time. Yehuda ben Natan was his student and son-in-law, and finished his commentary on tractate Makkot after his death.
- **Debated:** whether he issued corrected versions of his Talmud commentary.
- **Invented:** that Yocheved asked the question, the student with the old copy, and sending the first copy to Worms. In play the grandchild can be a girl or a boy, and is rarely named Shmuel.

## The choice for Daniel

**What happens if he dies before both are written?** In history he did: the page in Makkot where he stopped still says so, and Yehuda ben Natan goes on from there. That could be a second ending, shown to the player's next leader: "Our teacher explained no more."

Recommended: leave it out of the first version, so the story simply ends. It is a scene for a different character, and needs its own test. The other way costs one more scene, and gives an early death a proper close.

## Files it would touch

- **New:** `kehillah_rashi_story_cycle.txt`, `kehillah_rashi_story_events.txt`, its debug events, localization.
- **Changed:** `kehillah_rashi_events.txt` (the opening starts the story and remembers the choice).
