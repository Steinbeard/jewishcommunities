**Status:** DIRECTION FOR REVIEW, 2026-12-19. Nothing here is built or approved. Written after Daniel's
response to [the gameplay experience proposal](2026-12-19-gameplay-experience-proposal.md). It
**supersedes that document's sections 2 (the calendar) and 4 (a leader's aim), and its build order**.
Its warnings (section 1), sinks (3), office work (5) and Worms story (6) survive only where they serve
an ambition below. Facts about the build were read from source on 2026-12-19; none was tested live
for this document.

# Ambitions and agency

## 1. Daniel's direction

More events will not by themselves make the mod more fun. Play should come from the player's own
choices and from goals worth working towards:

1. **Grow** the community: bigger, wealthier, more renowned, against political and religious
   obstacles (persecution, expulsion, mob violence).
2. **Rise**: migrate the community, or take over a larger one. A great provincial rabbi moves to the
   capital and becomes Nagid, or becomes Gaon, or as a Ben David becomes Exilarch, and carries some
   of his home community's legacy with him.
3. **Restore**: the Sanhedrin, the Kohen Gadol, the Davidic king, a messianic kingdom.
4. **Rule**: landed Jewish play that fits with the Kehillot and the learning systems.

The means: make each kind of progress more engaging and better signposted, and tune how hard crises
and host relations are.

## 2. What the source shows

**Most of these paths already have code. They are hidden, they do not connect, and no Shabbat pass
played one through.** The twenty passes logged "Weigh Their Seat" being opened and praised, and
nothing further along any path.

| Ambition | Built | Where the path breaks |
|---|---|---|
| Lead a larger community | Weigh Their Seat, endorsement, invitations, press a claim | Reached only by right-clicking another leader. After declaring, the player waits for an incumbent to die. All of V1 to V17 in the validation checklist are blank. |
| Carry a legacy | Nothing on the move | `kehillah_cand_take_seat_effect` hands the old community and its people to the heir. Only the spouse and children stay with the player. |
| Migrate the community | The exiles route, after expulsion | I found no voluntary version. v30 declined to relocate the Quarter "for now". |
| Found a daughter community | Send Out Settlers; a lord's letter | Ordinary settling needs an overcrowded quarter, so it is relief, not expansion. |
| Nagid | The office and its audience | Only the community in the realm's capital county qualifies. Holding the office gives the player little to do (pass 15). |
| Gaon | Follows the academies' standing | The decision is retired and nothing shows the player how far off he is. |
| Exilarch | Election, confirmation, restoration | Restoring shows only to a Ben David community leader while no Exilarch exists. |
| Sanhedrin | Restoration; petition for a county | The petition is open only to a community already in the Land. Nothing leads a diaspora player there. |
| Messianic mission | Pledges and a three-year deadline to win Jerusalem | A landless claimant cannot declare the war for Jerusalem. |
| Jewish rising | War, coalition, a landed result | Needs a Jewish-majority county, which comes from a small yearly roll on a Legendary community. |
| Mashiach, Davidic king | Proposal only | Not built. Davidic descent is required (decided 2026-11-15). |
| Landed Jewish rule | Landed Kehillah government, library, landed yeshiva | Few links beyond learning. How Kehillot relate to a Jewish ruler is an open question in ROADMAP. |

So the work is mainly **connecting, revealing and testing**, then filling three real gaps: legacy,
voluntary migration, and the road to the Land.

## 3. Rules for the design

1. **No goal picker.** Community Goals were built and removed on 2026-11-07 because they worked
   "against the grain of how other ck3 systems work". My "aim for each leader" repeated that mistake.
   Ambitions show the vanilla way: major decisions visible early with their unmet requirements, seats
   you can inspect, alerts when a step opens.
2. **Every requirement is something the player can work on.** A requirement met only by waiting or by
   a hidden roll needs an action beside it.
3. **Each step pays off by itself.** A player who stops halfway still has a better position.
4. **Ambitions compete.** Money, people and the ruler's favour spent on one are not available to
   another. That is where the choice comes from.
5. **Success creates the opposition.** Crises should answer what the player has built.

## 4. Grow

**Show the next step.** Each pillar panel answers three things: what is holding it back, what the next
band opens, and which actions would move it now. The data exists in the baseline breakdown and the
ceilings; it reads today as an account, not as a choice.

**Make each pillar a different game.**

| Pillar | The player's active choice | The rival or limit |
|---|---|---|
| Affluence (bigger, wealthier) | Invite a chosen family or craft from another community; win a trade right; found a daughter community on purpose | Other communities want the same families; local guilds and the charter resist |
| Greatness (renown) | Draw a named scholar or student, win the region's questions, outgrow a rival academy | The other academies, shown as a ranked field |
| Stability (cohesion) | Spend it: a hard ruling, a levy for a ransom, an ordinance | It is also the shield against attack, so spending it is a risk |

Two existing settings work against this. Building prices are still at the one-fifth trial level
(`kehillah_script_values.txt`), so construction is not a goal. Player-led settling requires
crowding; a player should be able to settle by choice at a higher price.

**Let growth raise the stakes.** Danger adds Affluence / 25 and Greatness / 50 and subtracts
Stability / 20. Raised together, the three nearly cancel: all at 950 gives +38, +19 and -47. A
community that grows evenly is therefore hardly more exposed than a small one. Capping Stability's
shield at -30, as the long-game analysis offers, would not be enough alone: for the Worms figures
there (22 + 17 - 30 - 8) it leaves 1, still at the floor.

Proposed instead: exposure follows the community's standing in the realm, and the shield is built
from things the player chose and can lose (the ruler's outlook, charter protection, walls, an ally at
court). Evidence is mixed, so measure first: the 15-year run met no crisis, while the 25-year run
reached danger 82 and had two.

**Make crises winnable and political.** A full defence lost at the gates in pass 8. Preparation should
be able to win, at a real price. Each kind of threat should have its own counter:

- **Official persecution:** the ruler's court, gifts, rivals of the accuser, a better-placed Nagid.
- **Expulsion:** delay it, buy it off, or use the time to choose where to go (section 5).
- **Mob violence:** walls, guards, the ruler's men, refuge.

The death of a friendly ruler is the natural turning point, since his successor starts without the
player's work. A game rule could then set crisis frequency and severity.

## 5. Rise

This is the part I would build first. It is the most distinctive, and most of it exists.

**Find a seat.** One place lists the seats the player could reach, with his place in each line and
what the seat offers (capital, academy, trade). The Stand for the Seat spec already planned this as a
ledger column; it was not built.

**Campaign for it.** Between declaring and the vacancy the player acts: teach there, answer its
questions, marry into a leading family, win the endorsement, place a disciple on its board. Most of
these already feed the score or could. To avoid an endless wait, an old or failing incumbent may be
persuaded to retire in the candidate's favour, and the ruler may press for his preferred man at a
price in the board's goodwill.

**Three ways to move.**

| Way | What moves | Basis |
|---|---|---|
| Take a seat | The leader and those he chooses | Stand for the Seat |
| Lead the community out | Everyone, by choice or ahead of an expulsion | The exiles route, opened voluntarily |
| Answer a ruler's call | A founding party, to a capital without Jews | Invitation letters |

The third already solves a known problem. Worms can never hold the Nagid's office because the Emperor's
capital is elsewhere, but a Worms leader who answers the Emperor's call there would lead the capital's
community. Nothing tells the player so.

**Carry a legacy.** On leaving, the player chooses a limited number of things to take:

- **People:** a few families or disciples, who arrive as his allies among strangers.
- **Books:** his own works, and copies of some others.
- **Custom:** his rite's practice, which the new congregation may resent.

What he leaves behind also lasts. The old community becomes his **home community**: it is led by the
successor he endorsed, sends students and support, asks for help in a crisis, and remembers him in its
history. The existing home-community tie for adventurers and merchants is the starting point. What he
built should count in the new place as a visible record, not a hidden bonus.

**Offices as destinations.** Each needs a visible standing and a reason to want it.

- **Nagid:** speaks for every community in the realm. He can shield or tax them, sway charters, and
  answers to the ruler for the result.
- **Gaon:** stays an honour offered, never sought (decided 2026-10-19). What the player seeks is the
  seat of a great academy; the panel shows how his academy compares with its rivals.
- **Exilarch:** for a Ben David, gather the Geonim's support and the caliph's consent. Whether a Ben
  David leading a distant community can enter the election while an Exilarch reigns was not checked.

## 6. Restore

The pieces are separate decisions today. They should read as one long road with more than one route:

1. **Reach the Land.** Take a seat there, lead the community there, or found there.
2. **Hold land.** Petition for the county, or rise in a Jewish-majority county. Majority should come
   from deliberate settlement over years, with a visible share, not only a yearly chance.
3. **Choose what to restore.**
   - The Sanhedrin: the road of learning.
   - The Temple service and the Kohen Gadol: the road of the priesthood, through Jerusalem.
   - The Mashiach: the road of a Davidic claimant, through recognition by the rites.
4. **Live with it.** The headship spec already says how the offices rank and which rites resent them.

Two fixes are needed for the messianic road. A landless claimant needs a way to turn pledges into a
war, and a won rising should extend or advance the mission, not leave three years running against him.
These should remain rare, costly and liable to fail badly.

## 7. Rule

Recommended answer to the open question: **Kehillot under a Jewish ruler stay separate communities
with their own leaders, and the ruler plays the host's side.** He grants charters, names the Nagid,
settles families, and is judged by the communities for it. The learning systems already reach him
through his library and a landed yeshiva; he should also be able to study, write, host scholars and
seek rulings as a community leader does.

Movement should run both ways. A community leader can become a ruler (section 6), and a fallen Jewish
ruler can already lead a new community. Sharing one learning record and one set of offices across both
is what makes landed and diaspora play feel like the same mod.

## 8. First slice: from the provinces to the capital

One complete path, playable from start to finish, before widening anything:

> A respected rabbi leads a small community. He sees the capital's seat and what it offers, campaigns
> for it, wins it, brings a few families and his books, and becomes Nagid. His old community, led by
> his chosen successor, still writes to him.

1. **Prove the handover.** Run V1 to V17. The adventurer route (V13) is the highest risk, because an
   earlier approach ended in Game Over. Nothing else in section 5 is safe to build until this passes.
2. **Signpost it.** The list of reachable seats, and an alert when a seat the player could win is held
   by an ailing leader or falls open.
3. **Give the campaign actions,** including a negotiated retirement.
4. **Add the legacy choice** and the home-community tie.
5. **Give the Nagid two or three real powers** over the realm's communities.

Then the tuning of growth and danger (section 4), since moving up should mean moving into more danger.
Then the road to the Land. Landed integration can start once question 3 below is settled.

**Done when** a player who has read no documentation can say, a few years in, which seat he wants, why,
and what he is doing to get it.

## 9. Questions for Daniel

1. **May an incumbent be moved while alive?** Recommended: yes, by agreement or by the ruler's
   pressure, at a cost. Otherwise the path depends on a death.
2. **How much may a leader carry?** Recommended: enough to be felt (two or three families and his
   books), never enough to ruin the community he leaves.
3. **Do Kehillot stay separate under a Jewish ruler?** Recommended: yes (section 7).
4. **May a player lead a healthy community away by choice?** Recommended: yes, with families who refuse
   to go. This reopens what v30 declined, through the exiles route instead of moving the Quarter.
