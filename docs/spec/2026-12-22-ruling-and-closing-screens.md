**Status:** proposal, 2026-12-22. Nothing here is built. Daniel asked for a few layouts of the ruling screen and a
matching closing screen. It would replace the text of `kehillah_din_argument_panel_*` and `kehillah_bet_din_close_*`.
Builds on `docs/implementation/2026-12-22-bet-din-ruling-rework-plan.md`.

# The ruling screen and the closing screen

**To see them in the game** (samples, console only, no sitting needed): `event kehillah_din_argument_debug.10` shows layout A,
`.11` B, `.12` C and `.13` the closing screen. `.20` to `.23` show the same with the longest ruling and a failed sitting.
The first option goes on to the next one.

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
