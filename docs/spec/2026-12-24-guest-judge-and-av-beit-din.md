**Status:** spec, 2026-12-24. **Nothing here is built.** The design is Daniel's, from 2026-12-22, confirmed 2026-12-24. It
**supersedes Part 1** ("two seats to fill") of [choosing co-judges](2026-12-22-co-judges-and-the-benches.md) and that doc's
decisions 1 and 3. Parts 2 and 3 there, on the benches and visitors, are still proposals. Points marked **(assumed)** were not
discussed with Daniel.

# The guest judge, and who is Av Beit Din

## 1. The court

Three judges sit: the host, the host's Dayyan, and one guest judge whom the host invites.

| | The host is qualified | The host is not qualified |
|---|---|---|
| **Av Beit Din** | The host | The Dayyan |
| **Second seat** | The Dayyan | The host, at -5 |
| **Third seat** | The guest judge | The guest judge |

*Qualified* means what it means today (`kehillah_bet_din_qualified_judge_trigger`): ordained for Rabbanites, Learning 12 for
Karaites, a Kohen for Samaritans.

Whoever presides, the player's part is the same. The host argues the first seat, cites sources, votes, and is credited for
that seat's arguments. Presiding changes the title and the text, and nothing else.

## 2. What changes from today

| | Today | After |
|---|---|---|
| **Av Beit Din** | Always the host | The Dayyan, if the host is not qualified |
| **The Dayyan's seat** | First pick among the guests who came. A Dayyan who was not invited, or who declined, can lose the seat to a visitor | Theirs whenever they are at the Quarter and fit to sit |
| **The third seat** | The best qualified guest who came | The guest judge, then the best qualified guest |
| **What the host learns** | Who the judges are | Also whether the guest judge came, and who sits instead |

## 3. Inviting a guest judge

The planning window gets one special guest slot, **Guest Judge**. It is optional: the sitting can be planned with it empty.

**Who can be picked** (`can_pick`):
- They may attend this sitting and are qualified to judge.
- They are not of the host's own household **(assumed)**. The Dayyan already sits for the community, and this seat brings in
  someone from outside.
- They are adult, healthy and free to travel.

A visiting player can be picked like anyone else.

**Who is offered.** The game picks special guests from the activity's guest candidates, so the invitation rules decide who
appears. The rule for visiting sages (`kehillah_bet_din_invite_rule_targeted_sages`) offers the best six today. It should offer
**12**: community leaders and rabbis of the same rite in diplomatic range, ranked as now by Learning and distance.

**Ordinary guests are still invited.** They fill the benches, and a replacement judge has to come from among them.

**Will they come?** The guest judge answers like any guest, with **+20** to the chance for the honor, shown as its own line in
the acceptance tooltip **(assumed; one tunable value)**. Distance, a late arrival and their opinion of the host count as they do now.

## 4. Filling the seats

The court is seated once, when the docket opens. The order is:

1. **The host** takes the first seat.
2. **The Dayyan** takes the second. If they are at the Quarter but not among the guests, they are summoned without travel.
3. **The guest judge** takes the third, if they have arrived and may still sit.
4. **Any seat still empty** goes through today's four steps, unchanged:
   1. the best qualified guest present;
   2. a qualified member of the household, summoned;
   3. a learned layman among the guests, at -5;
   4. a learned layman of the household, summoned, at -5.
5. **If three cannot be seated**, there is no sitting: "No Court of Three", and the Piety is returned.

Then the Av Beit Din is settled: the host if qualified, otherwise the Dayyan if seated and qualified, otherwise the host.

| If | Then |
|---|---|
| The guest judge declines, dies, or is banned or imprisoned before the opening | The sitting goes ahead, and step 4 fills the seat |
| The guest judge arrives after the opening | They sit on the benches |
| The slot was left empty | Step 4 fills the seat, as today |
| There is no Dayyan, or they are ill, imprisoned or away | Step 4 fills the seat. If the host is not qualified, they preside as today, at -5 |
| The Dayyan is seated but not qualified | They sit as a layman, at -5, only if step 4 reaches them. They never preside |

A community cannot convene unless its leader or Dayyan is qualified, so an unqualified host nearly always has a Dayyan to preside.

## 5. What the player reads

**The slot:**
- Name: "Guest Judge"
- Description: "A scholar from another community, invited to sit as the third judge. If they cannot come, another guest takes the seat."

**"The Court Is Seated", for the host.** The opening names who presides, then each judge, as now:

| Case | Text |
|---|---|
| The host presides | "Cases from the Kehillah of Worms come before the court today. I preside as Av Beit Din, with two judges beside me." |
| The Dayyan presides | "Cases from the Kehillah of Worms come before the court today. Bezalel, our Dayyan, presides as Av Beit Din, and I sit beside him." |

The existing introductions follow ("Isaac leads the Kehillah of Mainz."), without naming the Dayyan twice. Then one line about the
guest judge:

| Case | Line |
|---|---|
| Came | "He came at my invitation." |
| Was invited and is alive, but not here | "I had asked Isaac of Mainz to judge with us, but he has not come. Meir takes the seat." |
| Has died | "I had asked Isaac of Mainz to judge with us, but he died before he could come. Meir takes the seat." |
| No one was invited | No line |

Pronouns come from the game's own functions. The paragraph "I was never ordained…" stays for an unqualified host. *Av Beit Din*
gets a concept link that explains the title and who holds it.

**For visitors**, "[Name] presides" names the Av Beit Din instead of the host. There are two new cases:
- The guest judge reads that they sit at the host's invitation.
- A Dayyan who is played by a player reads that they preside.

**The event's portraits** put the Av Beit Din on the left. The activity window keeps the host in the middle.

**The invitation** (`guest_description`) gets a third version, for the guest judge: "You are invited as a judge." The version for
other qualified guests should promise less: one seat may fall open, not two.

## 6. AI hosts

- **An AI community leader without land** hosts through a stand-in, and the court is gathered by script
  (`kehillah_bet_din_ai_gather_court_effect`). The slot is hidden from the stand-in (`is_shown`), and step 4 picks the third
  judge by the score it uses today. The AI's courts should come out as they do now.
- **An AI community leader with land** plans the sitting directly and can use the slot. Its choice (`ai_will_do`) is weighted by the
  same ranking.
- **The Dayyan presides** for an unqualified AI host too.

A Synod and the Sanhedrin are activities of their own and do not change.

## 7. How to build it

| Piece | Where |
|---|---|
| The slot `kehillah_bet_din_guest_judge`: `is_required = no`, `is_shown`, `can_pick`, `ai_will_do` | `common/activities/activity_types/kehillah_bet_din_conference.txt` |
| +20 in `guest_join_chance`, tested with `scope:kehillah_bet_din_guest_judge` | same file |
| Steps 2 and 3, ahead of the two calls to `kehillah_bet_din_fill_seat_effect` | `kehillah_bet_din_seat_panel_effect` |
| Who presides, in a **new** variable, `kehillah_bet_din_presiding` | same effect |
| 6 to 12 candidates | `kehillah_bet_din_targeted_invite_rules.txt` |
| The opening event, judge introductions and text | the `kehillah_bet_din_benches` event, custom loc and loc files |
| A debug event that logs the invited judge, each seat and who presides | `kehillah_bet_din_benches_debug_events.txt` |

- **Do not change `kehillah_bet_din_av_beit_din`.** Despite its name, it holds whoever argues the first seat, and experience,
  rewards and citation credit all read it. Pointing it at the Dayyan would bring back the bug fixed on 2026-11-25, where the Dayyan
  was credited for the leader's arguments. A comment should say so.
- **`judge2` is the Dayyan's seat and `judge3` the guest judge's.** The case events read these two by name and need no change.
  Step 4 must fill whichever is empty, and `judge3` must stay unset when no court can sit, since the docket takes it as the sign
  of a full court.
- **Remember who was invited.** The host's event needs the name even if the guest judge declined. Save it when the sitting starts, in
  case the game clears the slot after a refusal.

### Why this should not fail as it did in September

Judges were special guests once before, and it failed twice.

| What went wrong | Why it should not now |
|---|---|
| Both slots were required, so one refusal cancelled the sitting | The slot is optional. Vanilla's feast, hike, camp party, chariot race and tournament have one like it, and its documentation says that the activity "just continues without them" |
| Script chose for both slots, and picked the same person twice | There is one slot, and the host fills it by hand |

### To find out in the game first

These decide details above, and the game's documentation does not settle them:

1. **How long does the sitting wait for an optional guest?** Vanilla's notes say that an activity waits for special guests, and also
   that only *required* ones can delay it past the usual limit, which is one month here. If a distant judge can hold up the sitting
   for months, `can_pick` needs a limit on travel time.
2. **Does the slot offer every candidate, or only those already on the guest list?** If only the latter, all 12 have to be invited by
   default.
3. **Is `scope:activity.special_guest:kehillah_bet_din_guest_judge` still set** after a refusal or a death?

## 8. Tests

xTiger first, then the game. Seating has no recorded test yet, so these also cover what was built on 22 December.

| # | Set up | Expect |
|---|---|---|
| 1 | A rabbi hosts, and the guest judge comes | Host presides, with the Dayyan and guest judge seated. The host's event says that the guest came at their invitation |
| 2 | A host who is not a rabbi | The Dayyan is named Av Beit Din. The host argues first, at -5, and gets the credit for their own arguments |
| 3 | The guest judge declines | The sitting goes ahead. The best qualified guest sits, and the event names both |
| 4 | The guest judge dies on the road | The same, with the line about their death |
| 5 | The guest judge arrives late | They sit on the benches |
| 6 | The slot is left empty | The sitting runs as it does today, with no line about a guest judge |
| 7 | The Dayyan is taken off the guest list, and qualified visitors come | The Dayyan still has the second seat |
| 8 | No Dayyan, a qualified host | Step 4 fills both seats, with two different people |
| 9 | Too few qualified judges | A layman sits at -5 |
| 10 | Nobody can sit | "No Court of Three", and the Piety comes back |
| 11 | A player is invited as guest judge | The invitation and the opening event both say so |
| 12 | Several years with only AI hosts | About as many sittings with a full bench as before: 147 of 190 on 2026-12-24 |

After each window, check `error.log`.

## 9. Not in this build

- **A reward for a famous guest judge**, such as Prestige or Greatness for the sitting. Without it, the most learned candidate is
  usually the best pick. Worth deciding once the slot works.
- **What the guests' opinions do.** Their text still promises to sway a close court, which has not been true since the majority rule.
  See [Part 2 of the older proposal](2026-12-22-co-judges-and-the-benches.md#part-2-the-benches).
- **A heavier penalty** for an unqualified host in divorce or ritual cases.

## 10. Build order

1. The slot alone, with the debug event, to answer the three questions in section 7.
2. Seating: the Dayyan's own seat, the guest judge, and the fallback.
3. Who presides, and the text.
4. AI hosts, then the tests above.
