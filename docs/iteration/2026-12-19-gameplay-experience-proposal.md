# Making a Kehillah better to play: a proposal

**Status:** proposal, 2026-12-19, for Daniel; nothing here is built or approved. **Superseded in part, 2026-12-19**, after Daniel's review: sections 2 and 4 and the build order are
replaced by [Ambitions and agency](2026-12-19-ambitions-and-agency-direction.md). Read that first.  Written after the
Shabbat playtest run (19 completed passes on six starts, logged in
`docs/testing/2026-12-18-shabbat-opus-playtest-log.md`). It builds on, and does not replace,
`2026-12-19-long-game-analysis.md` (whose six proposals are folded in below and marked "LG n").
Evidence is cited by pass and finding number. Where I did not check something in source, it says so.

## What the testers kept saying

Nineteen testers played with no knowledge of the design docs. Five complaints came back from
nearly all of them, in different words:

1. **The opening is crowded and then the player waits.** Pass 1: six busy weeks, then "the player
   waits on timers" and "nothing saying what to aim for once the opening is done". Silences of
   four to six months appear in every start (Toledo five, Oria four and a half, Worms six and a
   half after a succession).
2. **Nothing to spend.** The purse sits at 20-30 for decades. Piety went from 650 to 6,252 in
   eighteen years at Worms and prestige from 1,200 to 3,897 (pass 18). The only regular sinks are
   the Bet Din (100 piety) and Learn Torah (10).
3. **The pillars move and the player does not know why, or cannot act on it.** Stability's
   baseline fell for a decade because of a court backlog no toast announced; Greatness's shown
   value sat between 780 and 845 for twenty years while its baseline reached 1,008; Affluence fell
   240 when posts emptied and nothing pointed at the posts.
4. **The start does not deliver its premise.** Granada's leader is Nagid and vizier and the office
   is one modifier (pass 15). Oria's bookmark goal is the emperor's decree and there is no Basil
   content (pass 17). Worms never builds toward 1096. Sura's Gaon runs a poor, capped academy.
5. **When something does happen it is good.** The 1078 accusation and assault at Worms, the ghiyar
   decree, Granada's verses, the aftermath scenes ("The Survivors"), the Bet Din docket (27
   cases, none repeated) and the book dealer were praised by name. The engine for good play
   exists; it runs too rarely and is not tied to what the player wants.

So the proposal is not new systems. It is: give the player an aim, a calendar, things to pay for,
and warnings, using what is already built.

## Proposals, in the order I would build them

### 1. Tell the player before, not after (small; mostly toasts and tooltips)

The cheapest change with the widest effect. Every one of these was a surprise in play:

| Surprise | Evidence | Warning to add |
|---|---|---|
| Stability baseline sliding with the backlog | pass 18, LG 3 | A toast when the cushion grows by 30 in a year, naming the cause; an alert when cases are "mounting" and a sitting is available |
| Overcrowding | pass 18, LG 7 | An alert one step before "Ask Families to Leave" appears, with the number of idle adults and the posts that would absorb them |
| Posts emptied after a crisis | pass 18 | An alert listing vacant posts whenever Affluence is below its baseline because of them |
| Recovery ending in collapse | pass 19 #202 | A warning event when Collapse passes about 60 and leads, with one action that costs no gold |
| The only rabbi sent away | pass 14 #140 | The option's tooltip says the Bet Din and sermons will stop |
| Chest lumps and dues | passes 15-17 #133, #182 | Ledger lines for the Exilarch's dues, relief coin and periodic dues |
| Why the ruling went the other way | pass 20 | The close contradicts the judges' marks ("poorly argued" after three well-argued cases); make the close read from the same record |

Use vanilla alerts (the mod already has a Bet Din alert trigger) so they sit where players look.

### 2. The year as the pulse (small to medium; content exists)

Holiday scenes fired once in two to three years (#143, #158): a 60% yearly roll picks one scene of
thirteen. A Jewish community's year is its most reliable source of events, and the scenes are
already written.

- Fire one short scene at **each** of the main festivals every year (New Year or Atonement,
  Booths, Hanukkah, Purim, Passover, Weeks), rotating texts so none repeats within about four
  years. That is six dated beats a year and closes most silences without new mechanics.
- Give two or three of them a small recurring choice with a cost: who is honoured, what the chest
  gives the poor before Passover, whether to keep a fast in a hard year. These are natural piety
  and gold sinks.
- Keep the growing-gap rule from `docs/spec/2026-12-19-everyday-events-growing-gap.md` for
  everyday events; the calendar carries the rhythm, the everyday events carry the variety.

Not checked: whether thirteen scenes are enough for a four-year rotation at six a year (they are
not; about ten more short texts would be needed, or a second text per scene).

### 3. Things to pay for: ordinances and petitions (medium)

**Ordinances (takkanot) of the community, bought with piety.** Takkanot exist today only as synod
motions (`kehillah_synod_effects.txt`), and synods did not occur in any pass (LG 5-6). Let a
leader enact a local ordinance himself: a lasting community modifier with a real trade-off, one
per leader at first, more with standing. Historical and local: Rabbenu Gershom's ordinances were
Rhineland ordinances. Examples, each a modifier pair in the vanilla tooltip, not prose:

- A fixed share of every dowry to the hekdesh (Affluence down a little, Stability up).
- No one may rent a house from under another (fewer arrivals, fewer disputes before the court).
- Sumptuary limits at weddings (host outlook up, householders' opinion down).
- A second study session after the evening prayer (Greatness up, the leader's stress up).

A later leader may repeal one at a cost to his standing. This gives piety a use every few years,
gives each leader's tenure a mark, and gives a successor something to inherit or undo.

**Petitions at the ruler's court, bought with prestige.** Charter petitions exist. Extend the same
interaction to smaller asks that prestige pays for: a market day, a watchman's licence for a
year, the release of a prisoner, a reduced tribute after an attack, protection for a neighbouring
community. Each uses the existing acceptance tooltip. Prestige then means what it should for a
court Jew: credit with the ruler that is spent and rebuilt.

**Late building tiers in piety and prestige** (LG 5) fit here too, and would unfreeze Greatness.
I would raise the Greatness limit with the Beit Midrash's upper tiers rather than hide the gap.

### 4. An aim for each leader (medium)

The panel already says "No style chosen" for leadership style. Tie a chosen style to one stated
aim with a visible tracker and a reward at the end, the way vanilla's lifestyle focuses and
legends give a direction:

- Scholarly: bring the academy to a named standing; write or acquire a named work.
- Political: win a better charter term; place a man at the ruler's court.
- Communal: fill every post; found a daughter community that survives ten years.

One aim at a time, chosen at accession and after each completion. On completion: a chronicle line
on the community's history (V50's place memory) and a lasting small modifier. This answers "what
do I do now" at year 3 and again at year 15, and it makes succession a real change of direction.

### 5. Make the office a job (medium; Nagid, vizier, court Jew)

Granada showed the gap most clearly (#151, #167) but it is the same at Worms and Toledo, where the
office cannot be reached because the realm's capital has no community (#139, LG 4).

- **Reach:** when the capital holds no community, the ruler may name the head of the richest or
  nearest community in his realm (LG 4).
- **Work:** about once a year the ruler asks something of his Nagid: raise a sum by a date, find a
  physician, quiet a quarrel between two communities, carry a message to another court. Each is
  an existing mechanism (a contract, a loan through vanilla's 1.21 loans, an aid appeal, a
  journey) with the ruler as the other party.
- **Price:** doing it well raises the ruler's outlook and the office's protection; refusing or
  failing lowers them, and the office can be lost. The jizya or tribute rise at appointment
  (20% to 25% at Granada) then has something to set against it.
- **In a crisis** the office-holder gets his own situation action (the crisis agent's "The
  Vizier's Measures"), so that a decree issued by one's own master is answered as his minister.

### 6. One dated story per start (large; content)

Each start should have the thing its bookmark text promises, built on the crisis-as-situation
machinery that Granada already uses.

| Start | The story | State |
|---|---|---|
| Granada 1066 | The verses and the night | Built; needs the night's choices (v39 section 9) and a decision on its date |
| Worms 1066 | The road to 1096: preaching from about 1094, the bishop's protection, the choice at the gate | Crisis parts exist; no build-up (#195) |
| Oria 867 | Basil's decree of baptism, and Shefatiah's journey to the emperor | Nothing exists (#179) |
| Sura 867 | The Gaonate between the Exilarch and Pumbedita; a starting academy worth leading | Needs the starting-buildings decision first |
| Fustat 1178 | The Nagid's seat and the arrival of scholars from the west | Not assessed in play as a story |
| Toledo 1178 | The translators and the court; the Almohad refugees | Not assessed |

I would do Worms first: it is the main start, most of the pieces exist, and a slow rise in danger
through the 1090s also fixes the flat years the 25-year run found.

### 7. Smaller things worth doing along the way

- **Let danger rise with success** (LG 1) so a rich, famous community is not at 1% for years.
- **A second early accusation text** (#201); every pre-1144 accusation is the same story.
- **Period-true names:** the Italki list carries Renaissance families in 867 (#180). A "from
  year" tag on family names needs a script check at character creation; not investigated.
- **Art:** the Bet Din decision shows a Chinese court; Oria's quarter shows half-timbered houses.
- **Rebuild by script** after an attack, not only a pointer (#189); needs a table over buildings.

## What I would not do

- **More everyday events as the main answer.** Twenty-three were added this weekend. They help
  the texture; they do not give the player an aim, and by year fifteen any pool repeats.
- **New currencies or a new pillar.** The three pillars and vanilla's gold, piety and prestige are
  enough; the problem is that two of the three currencies have no price list.
- **More Bet Din options** before the existing ruling screen explains itself (pass 20). Daniel's
  standing rule that add-ons need a clear mechanic applies.

## Order and size

1. Warnings (section 1): days. No design risk.
2. The calendar (section 2): days, plus about ten short texts.
3. Ordinances and petitions (section 3): one to two weeks; the first real design decision
   (which ordinances, what they cost).
4. A leader's aim (section 4): about a week once section 3 exists, since aims reuse its outputs.
5. The office (section 5): one to two weeks.
6. Worms's 1090s (section 6): two weeks; the other starts after.

Sections 1 and 2 could be built without further design. Sections 3 to 6 each need a spec with
Daniel's choices before building, in the usual numbered-spec form.

## What this rests on, and its limits

- The evidence is play by AI testers, not by a human who knows the history. They are good at
  finding what is broken or absent and poor at judging what is fun over a long evening.
- The 25-year run was one game. The Granada collision was seen once.
- None of the fixes from the last round of the run was fully re-run (see the report page's
  first note), so some observations about the Bet Din may already be out of date.
- I did not check every existing use of piety and prestige in source; the list in "Nothing to
  spend" is what testers met in ordinary play. Sanhedrin, Gaonate and peoplehood decisions do
  cost them, but none was reachable in the starts played.
