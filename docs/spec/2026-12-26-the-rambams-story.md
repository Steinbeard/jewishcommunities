**Status:** approved by Daniel 2026-12-26; the smallest version (chapters 1 and 2, the Raavad's letter, a last scene) is written and validated in a copy of the mod, and was subsequently copied into the shared main worktree before the session ended. Its six source tests pass; it is not committed or live-tested yet. As written it differs from the text below in three ways: "he leaves it alone" is shown as notes in the margins of the book; the copy sent to Provence brings the letter after one year instead of three and makes him easier to persuade; taking a salary makes him harder to persuade. His face, name, family and traits are a separate change.

**Depends on:** [writing sparks](2026-11-24-writing-sparks-v2.md), [reviews and cherem](2026-11-11-reviews-and-cherem.md), [the Nagid](2026-10-30-the-nagid.md). **Pattern:** `story_kehillah_david_exile`.

# The Rambam's story

## The problem

The 1178 card says "Finish the code, and defend it." Nothing in the game follows that up. He starts without an idea for a book, nobody mentions David, and no critic writes.

## The idea

A story in three chapters, seen in the journal like David ben Hezekiah's. Each chapter opens with one scene and is closed by something the player does in the ordinary game: writing the book, answering the critics, becoming Nagid. The story adds people and reasons. It adds no new system.

## How it plays

**1. The year in bed (October 1178, the first day).** David drowned in the Indian Ocean with the family's money. I was ill for most of a year. His widow and small daughter are at my table, in portraits. How will we live?

- *I will practise medicine.* Physician experience, and a yearly income for my own purse.
- *Let the community pay its judge.* More income, but it goes against my own ruling that nobody may live off the Torah: stress, and the pious think less of me.

Either way I go back to my papers, and the idea for the code is mine: a Great Work in Talmudics.

**2. The code.** I write it with the ordinary writing scheme. When it is finished, one scene: to whom do I send the first copies? Baghdad, Provence, or Yemen. Those communities receive the book.

**3. The critics.** Over the next years two letters come, each from the real man if he is alive and has read the book:

- *Avraham ben David of Posquières:* why do you name no sources?
- *Shmuel ben Eli, Gaon in Baghdad:* you leave no need for an academy.

I answer patiently, answer sharply, or let the book speak. The answer decides whether he gives the book his approval, bans it, or leaves it alone, through the mod's own reviews. The chance and its reasons show on hover.

**The end.** The story closes when both have been answered, or at his death. If I am Nagid by then, the last scene says so.

## Smallest playable version

Chapters 1 and 2, and the Raavad's letter: four events, one story, one debug file.

Left out at first: the Gaon's letter; the call to the Sultan's sickbed; Yosef ben Yehuda, the student for whom he wrote the Guide; the quarrel with Sar Shalom over the headship.

## What history says, and what is invented

- Documented: David's death, the year of illness, the widow and daughter, the ruling against living off the Torah, the Raavad's glosses, the quarrel with Shmuel ben Eli.
- Moved or invented: the glosses came in the 1190s and may come earlier here. He never answered the Raavad, as far as we know. The choice to take a salary is the player's, not his.

## The choice for Daniel

**Decided 2026-12-26: yes.** Daniel asked for the story to be built with the recommendation in front of him.

**Does the first scene give him the idea for the code?** On 2026-11-24 you decided that a game starts with no sparks. Without one he must study until an idea comes, and it may be for another book. Recommended: yes, for him alone, as part of the story. The other way keeps the rule and lets the story wait until he finds the idea.

## Files it would touch

- **New:** `kehillah_rambam_story_cycle.txt`, `kehillah_rambam_story_events.txt`, its debug events, localization.
- **Changed:** `kehillah_rambam_effects.txt` (starts the story).
## Added 2026-12-27, from Daniel's notes

- **He can't write the code on the first day.** The idea for the Mishneh Torah now needs two orders of the Palestinian Talmud learned
  first, and the opening scene says so.
- **His family.** The son "Matityahu Laredi" was the engine's: it invents children for a married couple who have none in the history
  files. A daughter who died as a baby is now in the history, which stops that. Avraham is born in June 1186 in play, in his father's house.
- **The student from Ceuta.** Yosef ben Yehuda arrives in about three and a half years. His questions give the idea for the Guide.
- **The language of the book.** Any writer chooses it when he begins. Hebrew gives more Prestige and is read everywhere. His own tongue is
  easier to write, gives Piety, and sends copies to three communities that speak it, but only its readers can open it.
- **The right names.** An author who takes up his own historical book writes it under its own name.

Rashi has the same two ideas of his own: the commentary on the Talmud (after four orders of the Babylonian Talmud) and on the Torah
(`events/kehillah_rashi_events.txt`).
