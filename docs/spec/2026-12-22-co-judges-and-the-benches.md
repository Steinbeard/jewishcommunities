**Status:** proposal, 2026-12-22. **Part 1, and decisions 1 and 3, are superseded** by
[the guest judge, and who is Av Beit Din](2026-12-24-guest-judge-and-av-beit-din.md) (2026-12-24). Parts 2 and 3 are still open.
Nothing here is built; Daniel asked for a spec before any building. It would revise "THE
PANEL" in `common/activities/activity_types/kehillah_bet_din_conference.txt` (2026-09-17) and the design in the header of
`common/scripted_triggers/kehillah_bet_din_benches_triggers.txt` (2026-11-25). Related:
[the conference](v5-bet-din-conference.md), [the ruling screens](2026-12-22-ruling-and-closing-screens.md).

# Choosing your co-judges, and what visitors do

## How it works now

**Judges.** The host presides. Everyone else is invited as an ordinary guest: up to six qualified sages nearby, and the
community's own learned household. When the docket opens, the two best of those present take the other seats: the
community's own rabbi first, then leaders of fellow communities, then a visiting player, then the most learned. If too
few are qualified, learned laymen sit at a penalty. If three still cannot be seated, there is no sitting.

So the host never chooses a judge, and does not learn who is judging until the court is open.

**Visitors.** Guests who are not seated pick one of four intents: Follow the Docket, Study in the Library, Make Friends,
or Bring a Complaint. (Seek Semicha was removed on 2026-12-22, at Daniel's request: semicha is earned at a yeshiva.)

**A problem to fix either way.** Following the docket used to add weight to a ruling. Since the majority rule went in
(2026-12-22), the benches change nothing, but the text still promises that they do: "A voice that carries can tip a close
court", and "The court gives my view weight in its ruling".

## Part 1: two seats to fill

The planning window gets two optional slots, **Second Judge** and **Third Judge**, beside the ordinary guest list.

- **Who can be picked:** anyone who may sit now (`kehillah_bet_din_eligible_judge_trigger`), in range, and not already in
  the other slot. The community's own rabbi can be picked.
- **What the host weighs:** Learning, which books the candidate knows, the road they must travel, and how they feel about
  the host. A bold judge or a rival is a real choice, because two co-judges can outvote the host.
- **Will they come?** They answer like any guest. Being asked to judge is an honor, so it adds to their chance to accept.
- **An empty slot is fine.** That seat is filled when the court opens, as it is today.

### The backup

A chosen judge who declines, dies, or has not arrived when the court opens loses the seat, and the sitting goes ahead.
The seat then goes, in order, to:

1. the community's own rabbi, if not already seated;
2. the best qualified guest present;
3. a learned layman, at the penalty that applies today.

This is today's seating order. The new step is the one in front of it: a chosen judge who has arrived is seated first.
The host gets a toast: "Isaac has not come. Bezalel takes the seat." A chosen judge who arrives later sits on the benches.

### Why this will not break as it did in September

Co-judges were special guests once before, and it failed twice. The two causes:

| What went wrong | Why it should not now |
|---|---|
| The slots were required, so one refusal cancelled the sitting. | The slots are optional (`is_required = no`). Vanilla's feast, hike and tournament have slots like this. |
| Both slots chose the same character by script (`select_character`). | There is no `select_character`. The player picks by hand, and `can_pick` refuses anyone already in a slot. |

If optional slots still misbehave, the fallback is to keep ordinary invitations and let the host mark two invited guests
as judges by a character interaction. The seating order would be the same.

### AI hosts

An AI host fills the slots by the score that seats judges today (`kehillah_bet_din_judge_score_value`), so AI courts
should look the same. Sittings hosted through a stand-in must use the community's own leader for every check, as the
guest rules already do.

## Part 2: the benches

The majority of the judges decides, and that should not change. The benches should decide **how the town takes the
ruling**. The Talmud has the principle for decrees: a court does not impose one that most of the public cannot bear
(Avodah Zarah 36a).

When a case is ruled, count the guests who spoke:

- **Most favored this ruling:** its cost is one size smaller.
- **Most favored another:** those who spoke for it think a little worse of the court.
- **Few or none spoke, or they were evenly split:** nothing changes.

The ruling screen shows this as one line, "Nine guests watched. Four favored this ruling, and two another."

## Part 3: what a visiting player does

| Intent | Now | Proposed |
|---|---|---|
| Follow the Docket | Says which ruling they favor, in each case. | The same, and it now counts (part 2). Once in the sitting, they may also **pass a source to a judge**: if they have read a book on the case's topic, one judge argues a little better. |
| Study in the Library | Reads a book from the host's shelves. | No change. |
| Make Friends | Meets one of the guests. | No change. |
| Bring a Complaint | Lays a grievance before the judges. | No change. |

Passing a source is the riskiest piece to build. AI judges argue as soon as a case is called, so a visiting player may
answer too late. It would need a short wait before the first judge argues.

## An idea for later: name the first case in advance

If the host knew when planning that the docket opens with a divorce, inviting a judge who knows *Nashim* would be a real
decision. This needs the first case to be drawn before the sitting begins, which touches how every case is cast. It is
worth doing only after the slots have proved themselves in play.

## Build order

1. The two slots, the seating step, the toast, and the invitation text.
2. The benches' tally and its effect, with the false promises removed. It shares its counts with the ruling screen.
3. Passing a source to a judge.

A Synod or a Sanhedrin keeps its own delegates and rules. Its first two cases would use the same slots.

## To check in the game after step 1

- Both slots appear, and the same person cannot be in both.
- A refusal leaves the sitting standing, and someone else takes the seat.
- A chosen judge who arrives late, or dies on the road, does not cancel the sitting.
- An AI host's sitting, and one hosted through a stand-in, still seat three judges.

## Decisions for Daniel

1. **The backup:** automatic, with the community's own rabbi first (recommended), or a third slot where the host names an
   alternate?
2. **The benches:** let them shape how the town takes a ruling (recommended), or make them color only?
3. **Outvoting the host:** may the host pick two members of their own household, who are likely to be friendlier?
   Recommended: yes. They tend to be less learned than a famous guest, and that is price enough.
