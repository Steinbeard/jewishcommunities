**Status:** spec, 2026-12-24. **Built and tested in game 2026-12-25**, with a few departures:
[the build note](../implementation/2026-12-25-guest-judge-build.md). The design is Daniel's, from 2026-12-22, confirmed 2026-12-24. It
**supersedes Part 1** ("two seats to fill") of [choosing co-judges](2026-12-22-co-judges-and-the-benches.md) and that doc's
decisions 1 and 3. Parts 2 and 3 there, on the benches and visitors, are still proposals. Points marked **(assumed)** were not
discussed with Daniel. **Approved for building 2026-12-25.** **Revised the same night** after his questions: the guest judge is chosen in the activity planner (section 3),
and other foreign guests are no longer sent invitations (section 4).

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
| **Other foreign guests** | Up to six are invited to a player's sitting. An AI's sitting invites every qualified player in range | Not asked. The sitting is open, and whoever wants to may come |
| **What the host learns** | Who the judges are | Also whether the guest judge came, and who sits instead |

## 3. Choosing the guest judge in the planner

The activity planner gets one special guest slot, **Guest Judge**, like the Honorary Guest of a feast. There is no decision,
interaction or event for it. The slot is optional: the sitting can be planned with it empty.

**This is possible.** The planner draws a portrait for every special guest slot. Clicking it opens the guest list with a Select
button beside each name, and a right-click clears the choice. Vanilla's feast works this way with an optional slot. The slot must
not define `select_character`, or the game fills it by itself.

**Who can be picked** (`can_pick`):
- They may attend this sitting and are qualified to judge.
- They are not of the host's own household **(assumed)**. The Dayyan already sits for the community, and this seat brings in
  someone from outside.
- They are adult, healthy and free to travel.

A visiting player can be picked like anyone else.

**Who is offered.** The picker offers only people on the activity's guest list, so an invitation rule has to supply the candidates.
The rule for visiting sages (`kehillah_bet_din_invite_rule_targeted_sages`) offers the best six today. It should offer **12**:
community leaders and rabbis of the same rite in diplomatic range, ranked as now by Learning and distance.

**Will they come?** The guest judge answers like any guest, with **+20** to the chance for the honor, shown as its own line in
the acceptance tooltip **(assumed; one tunable value)**. Distance, a late arrival and their opinion of the host count as they do now.

## 4. Everyone else: an open court

**Today.** A player's sitting invites up to six foreign guests, who may be community leaders or rabbis of their households. A young
daughter community also invites its mother community's leader. The host's own learned household is invited too: at Worms on
2026-12-22 the list had 13 names. An AI's sitting brings in the three best judges by script, and sends an invitation to every
qualified player in range.

**Recommended.** Only the guest judge is asked. The sitting becomes an open activity (`open_invite = yes`), as a tournament is:
anyone who may attend finds it on the map and in the Activities list, and can go.

| Who | How they come |
|---|---|
| **The guest judge** | Invited by name. A player gets the alert |
| **The host's household** | Invited as now. They fill the benches and can take an empty seat |
| **Other players** | No alert, unless they switched on the game's own notice for Bet Din sittings |
| **Other AI leaders and rabbis** | May come by themselves. A penalty to their chance keeps it to a few: two to four at a sitting is the aim |

**The candidates are still on the guest list**, because the picker needs them there. That does no harm in an open activity:
- *Players:* the game sends no alert for an invitation to an open activity. Ours does (`action_kehillah_bet_din_invitation`), so
  it must be limited to the guest judge.
- *AI:* the penalty covers a candidate who was not picked, so most stay home.

**What it costs.** There are fewer visiting rabbis to take the seat of a guest judge who does not come. The household comes next, and
after them a layman at -5. That makes the choice of a guest judge matter more, and small communities will feel it most.

### What visitors do

Three of the four intents stay: Follow the Docket, Study in the Library and Make Friends.

- **Bring a Complaint is taken out for now** (Daniel, 2026-12-24). It is a first version from 2026-11-25 with no recorded test, and
  section 10 says what it lacks. It should be hidden and not deleted: no one can choose it, but a complaint already laid in a saved
  game is still ruled on. The guest description must stop offering it.
- **Follow the Docket has to change** (Daniel, 2026-12-25). It promises that "a voice that carries can tip a close court", which has
  not been true since the majority rule. The roll for being heard goes, since nothing reads its result. Instead the follower decides
  how they would rule, and learns more if the court agrees:

  | | The court rules as they favored | It rules otherwise, or they kept quiet |
  |---|---|---|
  | **A rabbi** | 2 Talmudics experience | 1 |
  | **A Karaite scholar** | 2 Religious Scholar experience | 1 |
  | **Anyone else** | 20 Learning lifestyle experience | 10 |

  It is paid when the court rules, and a player gets a toast. A judge earns 1 for a good ruling and 3 for a great one, with Prestige
  and more besides. Whether the benches should do more is
  [Part 2 of the older proposal](2026-12-22-co-judges-and-the-benches.md#part-2-the-benches). It weighs more now, since the
  benches will be mostly the host's own people.
- **The verdict's line about the guests** ("Most of the nine guests favored this ruling") must read well with two or three guests, or
  none.

### What the judges are promised

Two texts promise Greatness that is no longer paid. The pillar rework of 2026-12-24 replaced it with Prestige for the two judges
beside the host. Both should say so:
- the closing screen ("Their communities' Greatness");
- the invitation ("Sitting as a judge brings Greatness to your own community").

## 5. Filling the seats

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

## 6. What the player reads

**The slot:**
- Name: "Guest Judge"
- Description: "A scholar from another community, invited to sit as the third judge. If they cannot come, someone else takes the seat."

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
other qualified guests should promise less: they sit only if a seat falls open.

## 7. AI hosts

- **An AI community leader without land** hosts through a stand-in, and the court is gathered by script
  (`kehillah_bet_din_ai_gather_court_effect`). Script cannot fill a special guest slot, so the slot is hidden from the stand-in
  (`is_shown`) and the script names the guest judge itself: the best candidate by the score that ranks judges today.
  - It brings in that one judge instead of three. It adds a second if the community has no Dayyan, or if the guest judge is a
    player, who may not answer.
  - A player is invited only when chosen as guest judge, and no longer to every sitting in range.
- **An AI community leader with land** plans the sitting directly and can use the slot. Its choice (`ai_will_do`) is weighted by the
  same ranking.
- **The Dayyan presides** for an unqualified AI host too.

A Synod and the Sanhedrin are activities of their own and do not change.

## 8. How to build it

| Piece | Where |
|---|---|
| The slot `kehillah_bet_din_guest_judge`: `is_required = no`, `is_shown`, `can_pick`, `ai_will_do` | `common/activities/activity_types/kehillah_bet_din_conference.txt` |
| +20 in `guest_join_chance`, tested with `scope:kehillah_bet_din_guest_judge` | same file |
| Steps 2 and 3, ahead of the two calls to `kehillah_bet_din_fill_seat_effect` | `kehillah_bet_din_seat_panel_effect` |
| Who presides, in a **new** variable, `kehillah_bet_din_presiding` | same effect |
| 6 to 12 candidates | `kehillah_bet_din_targeted_invite_rules.txt` |
| `open_invite = yes`, and the penalty in `guest_join_chance` for foreign guests who were not picked | the activity |
| Bring a Complaint out of `guest_intents`, and out of `activity_kehillah_bet_din_conference_guest_desc_benches` | the activity and the benches loc file |
| Follow the Docket pays when the court rules, and the roll goes | `kehillah_bet_din_rows_*` effects and values, event 0010 |
| The two Greatness texts | the closing and guest description loc |
| The alert, for the guest judge only | `kehillah_bet_din_invitation_actions.txt` |
| One judge instead of three, and no invitation to every player | `kehillah_bet_din_ai_gather_court_effect` |
| The opening event, judge introductions and text | the `kehillah_bet_din_benches` event, custom loc and loc files |
| A debug event that logs the invited judge, each seat and who presides | `kehillah_bet_din_benches_debug_events.txt` |

- **Do not change `kehillah_bet_din_av_beit_din`.** Despite its name, it holds whoever argues the first seat, and experience,
  rewards and citation credit all read it. Pointing it at the Dayyan would bring back the bug fixed on 2026-11-25, where the Dayyan
  was credited for the leader's arguments. A comment should say so.
- **`judge2` is the Dayyan's seat and `judge3` the guest judge's.** The case events read these two by name and need no change.
  Step 4 must fill whichever is empty, and `judge3` must stay unset when no court can sit, since the docket takes it as the sign
  of a full court.
- **Remember who was invited**, in a variable on the activity, set when the sitting starts. The seating, the alert and the opening event
  read that variable and not the slot. It covers AI sittings, which have no slot, and a slot that the game clears after a refusal.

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
2. **Do all 12 candidates show in the picker of an open activity?** Very likely: the Gaon's Kallah is open, and planning one sent
   44 invitations by rule. Vanilla's notes say that an open activity invites only the host's court, so look first.
3. **How many AI leaders come by themselves?** Most leaders have more than forty communities in range. The penalty is set from this.

## 9. Tests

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
| 12 | Several years with only AI hosts | No fewer sittings with a full bench than before: 147 of 190 on 2026-12-24 |
| 13 | An AI community in range holds a sitting | The player gets no alert, finds it on the map and in the Activities list, and can go |
| 14 | A guest chooses an intent | Three are offered, and no text mentions a complaint |
| 15 | A guest follows the docket | 2 experience if the court rules as they favored, 1 if not, and a toast |
| 16 | A player's sitting, several times | Two to four foreign visitors, besides the guest judge |

After each window, check `error.log`.

## 10. Not in this build

- **A reward for a famous guest judge**, such as Prestige or Greatness for the sitting. Without it, the most learned candidate is
  usually the best pick. Worth deciding once the slot works.
- **What the guests' opinions do**, beyond correcting the text (section 4).
- **A heavier penalty** for an unqualified host in divorce or ritual cases.
- **Talmudics experience in arguments.** It gives a judicial bonus of 2, 4 or 6 Learning, which only counts for who gets a seat.
  Counting it in arguments made from Learning would add about 2%, 5% or 7%. It changes the odds in every sitting, so it is a
  decision of its own.

### Bring a Complaint, as a real case

A piece of its own, to be specced before it is built.

| What is wrong today | What the full version needs |
|---|---|
| Being rivals is enough, and the game never says what the wrong was | A specific wrong between two real people: an unpaid debt, a broken betrothal, a public insult |
| The accused is "summoned", but does nothing | The accused answers |
| One roll decides it, from the accuser's Diplomacy, qualification, rivalry and the accused's standing. The judges play no part | The three judges argue and vote, as in any other case |
| A judge may accuse someone before their own court, and the host or a judge may be accused and still sit | Nobody judges a case they are a party to |
| The tooltip leaves out the gold at stake, the Prestige lost with the case, and the accused's -20 opinion, which comes even if the accuser loses | Every cost is shown |
| Restitution is limited by the accused's gold, so it can be nothing | A claim that can be won is worth something |

## 11. Build order

1. The slot and the open activity, with the debug event, to answer the questions in section 8.
2. Seating: the Dayyan's own seat, the guest judge, and the fallback.
3. Who presides, and the text.
4. AI hosts and the alert, then the tests above.
