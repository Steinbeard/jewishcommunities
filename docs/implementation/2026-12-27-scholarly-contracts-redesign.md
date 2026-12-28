**Status:** built 2026-12-27 by reading only. **Not linted, not unit-tested, not played.** Run xTiger and `scripts/test_kehillah_jobs.py` before anything else.

**Changes** three kinds of work in [The contracts, rebuilt](2026-12-27-contracts-rebuilt.md): translating a book or Scripture, Hebrew lessons, and a child's lessons. Their scenes there (`kehillah_job.1411`-`.1791`) are superseded. Everything else in that note stands.

# Translations and lessons, redesigned

## Why

A review found these three still bad: three skill quizzes in a row, every roll with the same win and loss, costs told but not charged, a translation made at home, and people who were deleted when the job ended. Daniel kept translation ("Those are a cool part of real history") and asked for the reviewer's ideas to be built.

## What all three share

- The road, the stay at the court and "who goes?" are those of every other job. Whoever is **sent** still makes one roll; the windows below are for a leader who goes.
- `kehillah_sc_part` counts the windows. The contract and every scene say how much is done ("Half of the book is translated").
- What the text says I pay is taken from the treasury.
- The computer's communities keep their one roll.
- Nobody is deleted. If a lord has no scholar who fits, one is created and stays at his court.

## A translation

**Offer.** For a player it names a book of the catalog that some community owns, in a language the lord cannot read, or the Torah or the Prophets. It says how well I have studied it and whether we have a copy. A lord who reads now prefers a book to a letter more often than not, even at one star.

| Window | What I decide | What each choice costs |
|---|---|---|
| `.0101` The book has to be found (only without a copy) | Go to the nearest community that has it; pay for a copy; use the lord's bad copy; refuse | Weeks; gold and weeks (the copy stays ours); worse odds; the contract |
| `.0103` In that library | Copy it all; leave a pledge; insist on a free loan; read it for one evening | Weeks (our library gains it); gold; the owner's opinion; a poor text |
| `.0110` The first page | Weigh every word; keep to the day; pay a scholar to help | Weeks, and a roll; no gain in quality; gold |
| `.0120` A passage that the partner does not like | Write what it says; soften it; give both readings (needs more than one reading) | A roll on the partner's and lord's opinion, and a weapon for later; piety, and discovery later; weeks |
| `.0130` "Tell me why" | Teach the reasons openly; only the words; teach in secret | Stability; the partner's opinion; a roll, and more Stability if it comes out |
| `.0140` The lord wants to see it | Let him wait; work at night; leave chapters out | Weeks and his opinion; stress; quality |
| `.0150` What is owed | Fee, a favour, protection for the Jews, or a book | One instead of the others. After two delays the fee is halved |

The passage depends on the book and the lord's faith: "Let us make man" or Isaac and Ishmael in the Torah, the young woman in Isaiah, the author's case against the lord's faith, the war against Rome, and a general text for the rest.

**Odds.** `kehillah_sc_depth` is the library system's `kehillah_lib_best_depth_<work>`. Having read the book and each level of depth count for as much as they do for a citation in the Bet Din (`kehillah_din_cite_reliability_book_read`, `_per_depth`). Never having opened it, a poor copy, a paid scholar and a fond partner are lines of the same breakdown. A book's *standing* is not used.

**What it leaves.** A good translation is a book among the lord's artifacts, made by our leader.

**Later,** one of three:

- `.0210` The plain passage is read against us. Explain it before the lord, blame a scribe (a lie), pay to replace the page, or stand by it. Until it is settled it counts against us in the odds of a disputation, for ten years at most.
- `.0220` A scholar of ours finds the softened word. Correct it, argue, or admit it.
- `.0230` The partner writes with a question, and may send a book that we lack.

## Hebrew lessons

The pupil's traits make him proud, idle, devout, quick or curious.

| Window | What I decide | What each choice costs |
|---|---|---|
| `.0310` The first lesson | Grammar, stories, or a page a day | His opinion; progress, with most pupils; his opinion, badly |
| `.0320` What he is like (five texts) | Be strict, be kind, be clever | His opinion; no progress; a roll that can lose ground |
| `.0330` A dangerous question about our faith | The truth, no answer, a lie | It may reach the lord; his opinion; stress, and his friendship later |
| `.0340` "Does it go well?" | The truth, flattery, another month | The lord's opinion if it goes badly; he finds out; Stability at home |
| `.0350` The last lesson | Fee, a favour, or letters | One instead of the others |

## A child's lessons

There is a guardian (the real one, or the lord's spouse, or the lord), who wants other things than the child does.

| Window | What I decide | What each choice costs |
|---|---|---|
| `.0410` What to teach | Letters, sums, or speech: the skill the child gains | The child's opinion; gold; progress and the lord's opinion |
| `.0420` The guardian wants a punishment (five texts) | Punish, refuse, or have the child make it good | The child's opinion; the guardian's; a roll |
| `.0430` "Why don't you eat with us?" | Explain, send the child to the guardian, a lie | The guardian's opinion; the child's; stress |
| `.0440` The lord asks | The truth, flattery, another month | As above |
| `.0450` The end | Fee, favour, letters, or stay on if the child asks | Staying costs Stability, and teaches more |

**The pupil, grown** (`.0500`, `.0510`). Two and a half to four years later, or once a child is of age, the pupil remembers whoever leads our community then. A fond one offers help. One who disliked the lessons, or was lied to, speaks against us.

## Old saves

A job of the old shape that has not begun its first scene starts the new windows. One further along goes straight to what is owed. The old scene ids are stubs that pass on.

## Left out

- **The translation as a book of the library system.** A written book there needs an author's niche, a reading and a style, and gentile lords keep no library. It is an artifact instead.
- **A householder's child.** Offers come only from lords.
- **A disputation started by the quoted page.** The page only changes the odds of one that comes by itself.
- **Teaching a player's child, or a player as the grown pupil.**

## Debug events

`event kehillah_learned_debug.<n>`

- `.1` the Kuzari, `.2` the Torah, `.3` Hebrew, `.4` a child: offered now, taken up the next day.
- `.21`-`.25` the job in hand goes to that window; `.26` the library.
- `.31` / `.32` the book is deeply studied / never opened.
- `.33` / `.34` the Torah, the Prophets and the Kuzari are / are not in our library. Use it before `.1` or `.2`.
- `.41` `.42` `.43` the three things that come of a translation; `.44` / `.45` a grown pupil, fond / hostile.
- `.50` writes the job in hand to debug.log.

## What to look at in the game

1. `.34`, then `.1`: is a library offered, and does the journey go on from there to the lord? **This is the least certain part.**
2. `.31` against `.32` in `.21`: does the breakdown of the odds change?
3. Copy a book at the library: is it in our library afterwards?
4. Finish a good translation: is the book among the lord's artifacts, with the right name?
5. `.44` and `.45`: do the texts name the right person?
6. Never more than four options, and no window where one choice is always best.
