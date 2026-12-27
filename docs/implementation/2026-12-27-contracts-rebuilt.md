**Status:** built 2026-12-27 and played the same night ([test record](../testing/2026-12-27-contracts-live-test.md)): every scene that was tried works. The faults it found are fixed (section "After the live test"); **the fixes have not been seen in the game yet**.

**Builds** [Contracts as real work](../spec/2026-12-27-contracts-as-real-work.md), in full and for every kind of work at once, on Daniel's order of 2026-12-27:
"Please rebuild all the contracts they're so horrible!" **Supersedes** the chains described in the notes of 2026-12-24 and 2026-12-25 on kinds of work, and
[Work that travels](2026-12-25-travel-work.md) for Rare Goods.

# The contracts, rebuilt

## What was wrong

- You never did the work. It happened off screen, or before the event began.
- There was no place, no journey, and nobody you got to know.
- There was nothing to aim for: every choice moved one hidden number.
- The choices were different wordings of the same thing. None cost anything, and none came back later.
- Each kind had two texts, so the second time you had read it all.
- The fee was the same whatever you did, and nothing led to anything.

**Rare Goods never came** through bad luck, not a bug: it was one of eleven kinds, drawn at even odds unless your style is commercial.

## How a job goes now

1. **Who goes?** You, or somebody you send. If you send someone, it is one roll on that person's skill, and a report.
2. **Three parts, played where they happen.** Each has two or three different scenes, 92 in all, and a scene does not return for fifteen years.
   Most choices roll a skill, one costs gold, time or goodwill instead, and how you behave (hard, soft, sly) makes later rolls easier or harder.
3. **A failed roll can bring trouble,** a harder scene of its own, once in a job.
4. **Every scene and the contract window say** which part this is, and whether it goes well or badly.
5. **What Is Owed:** the fee, a favor, or something only that work gives.

| Work | Where | Only this work gives |
|---|---|---|
| Rare Goods | The town of another community, then the lord's hall | One piece kept, as an artifact |
| The Taxes | Three towns, then the lord's hall | Lighter dues for some years |
| A Hebrew letter | His court; a merchant's life hangs on it | Every Hebrew letter that comes to his gate |
| Scripture; a book | His court; at home | (the fee, a favor or a book) |
| Hebrew, or a child's lessons | His court | A pupil who writes to you |
| Physician; accounts | His court | A name as healers; the tolls of a gate |
| News; Envoy | The other ruler's town | A seal that opens gates |
| A poem | His court | Your name |
| An empty post | That community | (its thanks, or a favor) |
| A debt | The debtor's court | |

**He remembers.** A lord you served well says so in his next offer, and the offer is likelier to be large. The third good job brings him to your door.

## Loans

The base game's loan is unchanged underneath. On top of it: what the money is for, a look at what he already owes, and what stands behind it (his word at interest, his silver
plate, a bridge toll in place of interest, a favor, or half the sum). About a year later you learn where the money went, and can act on it. On the day it is due
he pays, asks for time or refuses, and you choose what to do about it.

## Decisions made without asking Daniel

- **All kinds at once,** not the Taxes first as the proposal had it.
- **Fewer offers:** Normal about 1.6 a year (was 3), Rare under 1, Often about 5.
- **Smaller fees:** 15, 40 and 100 gold (were 20, 50 and 120).
- **Fair work still earns part of the fee.** Money is lost only when choices that cost gold end in bad work.
- **A kind you never had comes four times as easily,** and the last kind seldom comes twice running.
- **Players only.** Communities led by the computer still settle work in one roll.
- **No news of their work** (Daniel, 2026-12-27: "remove the notifications that you get every time another community fulfils a contract").
  One message stays: when their messenger is caught asking about you.
- **Old saves:** work in hand starts again under the new rules; Rare Goods and Taxes in hand, and their open offers, are withdrawn at no cost.

## Not rebuilt

Appeals from other communities, book orders, and the old favor contracts work as before.

## After the live test (2026-12-27)

| Found | Now |
|---|---|
| A delay from the base game ended his stay, and he went home with the work undone | He waits by a delay, not a pause, so another delay is only added to it |
| An envoy's return took away the job he was on the road for | Only the journey of that contract ends |
| Turning back ended the work | He is asked "Who Goes?" again when he is home |
| Two questions open at once: the second answer did nothing | One at a time, and the second says why he can't go |
| A job that nobody is on the road for stayed in hand for ever | Every quarter such a job asks again; jobs stuck in older saves too |
| "What Is Owed" about a letter somebody else read showed raw text | A text of its own |
| No heading over the third reward; an empty heading for a favor he owes already | Both right |
| "There will be trouble" for a debt or an empty post, where none comes | Not said |
| Script errors when a courtier is picked for goods and debts | Gone |
| "Nothing happens" when somebody is sent; one text for every good report | What the work is worth; three texts for each outcome |

Left as they are: loan scenes in the lord's hall while the leader travels, and long result titles that the notice cuts.

The second round of the same day saw three of these fixes work: a delay at a stop, Go Home, and two jobs on one day. It found three more faults, fixed and
not yet seen in the game:

- "The Post in Worms" for a post in Prague: when somebody else is sent, the place is now where they went.
- "Will have to wait until I am back" asked again on the road, and cost 5 opinion each time. It now asks at home, and costs that once.
- "Who Goes?" said that the goods must still be bought when they were.

## Where it is

`events/kehillah_job_events.txt`, `localization/english/kehillah_job_l_english.yml`, and `kehillah_job_*` in `common/` (effects, which scene is drawn, triggers, values, modifiers).
The old scenes that nothing reaches any more are gone from `events/kehillah_work_events.txt` and `kehillah_work_more_events.txt`.
The naming of a post, the envoy's audience and the recovery of a debt keep their old last scenes. `scripts/test_kehillah_jobs.py` checks that no part of any kind is missing.

## To look at in the game

Console: `event kehillah_work_debug.<n>`.

1. **.32** offers and accepts Rare Goods. Go yourself. Does the journey stop in the town, does the first scene come within a few days, and does it go on to his hall and then home?
2. **.37** the same for the Taxes: three towns, one after another.
3. **.33** and **.34** a translation and lessons. Do three different scenes come at his court, and does the contract window name the part you are at?
4. **.35**, and send somebody instead. Does the report come, and is that person home again?
5. **.31** lend, then **.65** (where the money went) and **.66** (the day it is due).
6. Turn back on the road. "Who Goes?" should come again when you are home.
7. If a job seems stuck: **.64** writes to debug.log where it stands, and **.63** plays the next part at once.

## The text, rewritten 2026-12-27

Daniel: "Some of the new event writing seems pretty weak with 'AI smell' like 'clever' paragraph endings that don't really make sense."
The contracts, the older texts shown in the same windows, the favors and the weak lines of the Jewish quarter and of Eldad were rewritten
(about 1,100 lines). The rules used:

- A description says who the people are, what happened and what has to be decided. It ends on a fact or on that decision, never on a joke.
- An outcome line (`.win`, `.lose`) is read twice, in the tooltip of the choice and as the title of the notice. It says what happened, in one
  plain clause or two, with "you".
- A choice says what is done. A lie or a bluff is named as one.
- Titles are plain.
- The payment scenes do not all end with "What do I owe you?".

Somebody who had not seen the text read it cold afterward, and about 95 more lines were corrected. A failed escape from the ransom
(`kehillah_work.0208`) has two wordings now, one for the leader and one for his envoy. Not yet seen in the game.
