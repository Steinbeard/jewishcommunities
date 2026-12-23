**Status:** proposal, 2026-12-22. Nothing here is built but samples. **Layouts A, B and C and the closing screen below were
rejected by Daniel the same day; the current proposal is "The verdict screen".** Daniel asked for a few layouts of the ruling screen and a
matching closing screen. It would replace the text of `kehillah_din_argument_panel_*` and `kehillah_bet_din_close_*`.
Builds on `docs/implementation/2026-12-22-bet-din-ruling-rework-plan.md`.

# The ruling screen and the closing screen

## The verdict screen (current, 2026-12-22, Daniel's design)

The title is the ruling: "Verdict: Let Her Marry". Then what the court decided and how the judges divided, one
paragraph for each judge, and one line for the benches. Each judge's case is described by how it went (persuasive in green,
exceptional in purple, unpersuasive in red) and by its kind (traditional or innovative), each with a tooltip.

- "The court followed X's argument" only when all three judges differ. Otherwise the majority decides.
- An answer is quoted once. A second judge who gave it argued "for the same ruling".
- The passage from the book is the tooltip of "ideas" (innovative) or "precedent" (traditional), where there is one.
- After what the court decided, the ruling's strength: "A strong ruling: two of the three judges agreed." Strong is green,
  sound yellow and weak red. Its tooltip says why, and how the docket stands.
- A passage is a real glossary term with its own name: "applying *the voice on the hill* from Talmud Bavli: Nashim". Its
  entry holds the passage and where it stands, and never the judge's own words, so several cases can share one.
- A passage is named only when the judge cited the volume it stands in. Otherwise the text says "ideas" or "precedent", as
  plain words. Today the ruling screen checks only that some volume of the Bavli was cited, so it can quote Bava Batra
  under Nashim. Of the 72 passages, 44 belong to cases whose topics cover more than one order, and 8 stand in a volume that
  cannot be cited for their case at all (cases 14 twice, 15, 76, 100, 114, 116 twice): those need another passage.
- The book's name has its own tooltip: what the book is, and its standing in the rite.
- "But many are now curious to study the Tosefta" ends the benches line, only for a lesser book that persuaded. Its standing
  is in the book's tooltip.
- The benches line only reports what the guests thought, since they do not affect the ruling.

**Daniel chose the full wording in the usual window** (2026-12-22, from screenshots). The short wording is too dense, and
vanilla's wide window holds less text, not more. What is left is the length of the longest rulings: the usual window holds
about 17 lines with two options and 19 with one, and the real screen has one unless an ordinance is offered. Estimates for
all 26 cases, in the worst mix of books and answers, run from 18 to 23 lines, blank ones included. Two ways to fit them:

1. Cut what the court decided to one sentence, and accept a short scroll in the longest cases.
2. A taller copy of the usual window, `gui/event_windows/kehillah_verdict_event.gui` (690 high, against 585), which holds
   about 23. It must be copied again from vanilla's `character_event.gui` after a game patch.

**To see them** (samples, console only; the taller window needs a restart of the game): `event kehillah_din_argument_debug.10`
the Agunah, `.11` the longest ruling with the cut, `.12` and `.13` the same two in the taller window, uncut.
`.14` and `.15` are a shorter text in the usual window: the same sentences and paragraphs with fewer words, and no named
passages. The book is the only link, and its tooltip holds the passage too. Estimated for all 26 cases in the
worst mix, it runs from 15 to 19 lines with nothing cut from the ruling, so it should fit the usual window with one option.

Building it needs a short verdict title for each answer of the 26 rewritten cases (78), and plain counts for the benches.

# Rejected layouts (2026-12-22)

Kept for the record. Their debug events are gone.

## What is wrong now

The event's text area shows about 13 lines of 50 characters before it scrolls. The ruling on the Agunah
(`docs/testing/screenshots/2026-12-22-ruling-rework/23-case2-ruling.png`) already fills it, and the text has five parts
that all look equally important: the ruling, a quotation, the judges, two lines on why, and the benches. A sixth, "How
it counts", can follow.

## Rules for every layout

- At most 10 lines, whatever the case. The ruling comes first.
- First person, as in vanilla's event descriptions.
- A quotation is never in the text. It is the tooltip of the book it comes from.
- A judge's own answer is the tooltip of the judge's line, so long answers never wrap.
- Why the ruling won, and what it adds to the docket, are the tooltip of the ruling's strength ("a sound ruling").
- The benches get one line: how many watched, and how they leaned.

Slots are in braces. The examples are the Agunah ruling from the live test, with invented numbers for the benches.

## Layout A: the bench record (recommended)

```
{Outcome: one or two sentences}

{Strength}, {votes for} to {votes against}.          hover: why it won, and the docket
{Judge 1}: {agreed or dissented}, {how it was argued} hover: this judge's own answer
{Judge 2}: ...                                        hover on the book: the quotation
{Judge 3}: ...

{Benches: one line}
```

> The court accepts the boatman's word, and declares Ada a widow.
>
> **A sound ruling, two to one.**
> Isaac carried it, from *Nashim*.
> I agreed, but persuaded no one.
> Bezalel dissented, and persuaded no one.
>
> Nine guests watched. Four favored this ruling, and two another.

Eight lines. Each judge's line is one of a few fixed sentences:

| | Persuaded, with a book | Persuaded, no book | Did not persuade |
|---|---|---|---|
| For the ruling | {Name} carried it, from {book}. | {Name} carried it, on {his or her} own judgment. | {Name} agreed, but persuaded no one. |
| Against it | {Name} dissented, from {book}. The opinion is recorded. | {Name} dissented. The opinion is recorded. | {Name} dissented, and persuaded no one. |

An exceptional argument says "{Name} carried the whole court, from {book}."

## Layout B: the story

The same facts as two short paragraphs, with nothing set out in rows.

```
{Outcome}

{Who carried it, and from what book}. {Who agreed}. {Who dissented}. It is {strength}.
{Benches: one line}
```

> The court accepts the boatman's word, and declares Ada a widow.
>
> Isaac carried it, from *Nashim*, and I agreed with him. Bezalel dissented. It is a sound ruling.
>
> Nine guests watched. Four favored this ruling, and two another.

The shortest and the most like vanilla. It is harder to see at a glance who persuaded, and there are more sentence
patterns to write and test.

## Layout C: the verdict and nothing else

```
{Outcome}

{Strength}, {votes for} to {votes against}.          hover: the three judges, the quotation, the docket
{Benches: one line}
```

> The court accepts the boatman's word, and declares Ada a widow.
>
> **A sound ruling, two to one.**
> Nine guests watched. Four favored this ruling, and two another.

The calmest, but the judges' arguments are the heart of the sitting, and here a player has to hover to see them.

**Recommendation: A.** The judges keep their place, every line is short, and the eye can run down it.

## The closing screen

Title: **The Bet Din of {Kehillah} Adjourns**.

```
{One sentence on how the sitting went}

{Case 1}: {strength}
{Case 2}: {strength}
{Case 3}: {strength}

{The court's standing}. {When it may sit again}.
```

> The rulings are entered in the record, and Isaac and Bezalel take their leave.
>
> The Agunah's Plea: a sound ruling
> The Brother and His Half-Sisters: a weak ruling
> The Priest's Bride: a strong ruling
>
> The Bet Din is still Respected, and has gained some ground. It may sit again in three years.

It drops "An adequate docket" from the first line, the separate heading "The court", the sentence on settled cases and
the count of waiting cases. Those move to the closing button's tooltip, which already covers the first and third.

## What the build needs

- The layout itself is text and custom localization. The judges' votes, books, styles and results are already stored.
- The benches' tally needs plain counts. The game now keeps a weight for each answer (4 for each guest who was heard) and
  the number of guests following the docket, but not how many spoke for each answer or how many are present.
- The closing screen needs each case's number and strength kept until the sitting ends. Only the total is kept now.
- Every case shares the ruling text, so all 117 cases change at once.
