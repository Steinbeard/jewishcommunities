**Status:** BUILT 2026-12-24, all six stages, and [played](../testing/2026-12-24-synods-and-sanhedrin-live-test.md). Approved by Daniel that day ("Please spec and do a well documented
implementation Once the other active agents eventually finishing"; then "You're free to do your work!"). What is built, stage by
stage, and where it departs from this text is in [the build note](../implementation/2026-12-24-synods-and-the-sanhedrin.md).
The details marked **(mine)** in section 13 are my choices, and Daniel can change any of them.

**Corrected the same day,** after the [books](../implementation/2026-12-24-books-as-objects.md),
[pillars and contracts](../implementation/2026-12-24-pillars-and-contracts-as-built.md) were finished:
- **A book is one of two things.** A historical work is a name; a book written in play is a title nobody holds. Its standing sits
  in a map on the rite. So "receive a book" (section 6) needs a path for each.
- **The Greatness record has no loss.** The pillar build left out "a ruling can be overturned", because no court did it. Section 7
  adds it: an overturned ruling takes one gathering off the record.
- **The undecided** lean by the same four Greatness steps the vote uses today, not by a new number.
- **A favor is vanilla's hook,** and is spent the way the Nagid's petition spends it.
- **The matter is chosen when the letters go out,** not in the planner. One screen does both jobs, and the planner needs no list.
- **"Bring a Matter" is agreed first and named after.** The head answers by his opinion of you. Then you say what it is about.

**Supersedes**
- [Synod consolidation](2026-11-26-synod-consolidation.md): the Synod as an intent of the Bet Din, its place as
  the third matter after two cases, and its three-category agenda. Its tenet and doctrine objects, its checks
  before enacting, its closing snapshot and its roll call all stay.
- [V46](v46-the-sanhedrin.md) and [V47](v47-gaon-and-the-seat-of-the-sanhedrin.md): who votes at the Sanhedrin,
  and what restoring it requires. The seat in the Land, the College's election and the government handling stay.

**Builds two decisions already made:** the rites' resentment of a head
([headship offices](2026-11-15-headship-offices-and-tenet-gates.md), question 3), and receiving a book into the
canon ([mastery depth](2026-12-12-mastery-depth-and-lineages.md), step 7).

# Synods, the Gaon's rulings and the Sanhedrin

## 1. What Daniel decided

| Date | Decision |
|---|---|
| 2026-12-24 | The Synod and the Sanhedrin are "very rough and janky"; rework both |
| 2026-12-24 | The Synod was made an intent to avoid clutter among decisions and activities. It becomes its own activity, shown only to those who can call one |
| 2026-12-24 | The Gaonim of the Bavli and Yerushalmi rites "deserve something like a synod, but flavored differently and more centralized" |
| 2026-12-24 | The Sanhedrin "is a goal for players to chase" |
| 2026-11-15 | Rites that reject a head answer with a loss of opinion and a risk of schism |
| 2026-10-19 | The Nasi must hold a county in the Land of Israel. A landless head of faith loses his Quarter |

## 2. What is wrong today

**The Synod**
- Only the head of a rite with scholarly leadership can call one: Ashkenaz, Sepharad and Merkabah in 1066.
- It hides behind the intent icon of the Bet Din planner. No alert says that you qualify.
- Three motions remain, and one of them (a ban) the head can already do alone.
- Each delegate makes one hidden roll. You see no sides, and you influence the vote with one skill check.
- A tenet change takes about eight screens, and then the session waits out its 30 days.
- Ten of the 13 kinds of motion in the code can no longer be put. Their text and flags remain.

**The Gaonic gatherings.** The Kallah and the Assembly on the Mount of Olives work, but neither makes a ruling. I
found no way for a Gaon who heads his rite to change its tenets or practice, short of a restored Sanhedrin.

**The Sanhedrin**
- Its College elects the Nasi, but doesn't vote in the court. Community leaders who attend do.
- Restoring it opens the same short menu. A ruling on practice still changes only the Nasi's own rite.
- The requirements come all at once, and nothing leads a diaspora player to the Land.

## 3. The idea

Three institutions answer the same questions in three ways. That is the whole design:

| | Who decides | The hard part | Once it is decided |
|---|---|---|---|
| **Synod** (Ashkenaz, Sepharad, Merkabah) | The communities, by vote | **Winning the vote** | It holds |
| **The Gaon** (Bavli, Yerushalmi) | He alone | **Being obeyed** | Communities follow or refuse, for years |
| **The Sanhedrin** (the whole faith) | The College, by vote | **Both** | Each rite accepts or resists |

They share one list of open questions (section 4) and one measure of who follows (section 7). So each is built once.

## 4. Matters

A **matter** is a question waiting for a ruling. It belongs to a rite.

- A rite holds **up to three** open matters. Each records its kind, its subject and who brought it.
- A matter lapses after 10 years without a ruling.

| Kind | Subject | Where it comes from |
|---|---|---|
| **Receive a book** | A book the rite holds Authoritative | It qualifies (section 6), or a leader asks for it |
| **A belief** | A tenet to take up, or to give up | A controversy over a book ended (queued today by `kehillah_reform_queue_from_machloket_effect`), or a leader asks |
| **A practice** | Marriage, converts, clergy, study of the hidden wisdom | A leader asks |
| **A ban** | A community leader deep in Niddui | The yearly check |
| **Renew the ordination** | The one who seeks it | The road to the Sanhedrin (section 9) |

**Bring a Matter** is an interaction with your rite's head. It costs Piety, and he agrees or declines by his opinion
of you and of the question. It is greyed out, with the reason, while three matters are open. This is how an ordinary
community leader takes part, and it needs no decision.

**A head may also raise a question himself** when he convenes. The three slots only hold what others brought.

**One alert:** a head who can convene and has a matter waiting sees "A Matter Awaits Your Ruling". It names the
matters and opens the right gathering.

## 5. The Synod

### 5.1 Calling one

- **Its own activity,** hosted at the head's Quarter or his capital. It appears only to the head of a rite with
  scholarly leadership.
- **Requirements:** two other communities of the rite, no crisis, and the rite rested. The rest is **10 years and
  belongs to the rite,** not to the man, so a new head can't call another the next year. Today it is 15 years on
  the person.
- **The two ordinary cases are gone.** A Synod is about its matter. The Bet Din returns to being a court.

### 5.2 How it runs

| Step | The host sees | Time |
|---|---|---|
| **The letters go out** | He chooses the matter. The invitations name it. | At once |
| **The road** | Delegates travel. He can win people over before they arrive. | Up to 2 months |
| **The opening** | Who came, who is for, who is against, who is undecided | Arrival |
| **First debate** | One choice (5.4) | About a week |
| **Second debate** | The leading opponent speaks. One choice. | About a week |
| **The ruling** | The count, the roll call, and what changed | At once |

That is five screens. A tenet change adds one, and only when the rite has no room and must give up another tenet.
**Each phase ends when its event is answered.** Nothing waits for a date.

### 5.3 Sides everyone can see

The sides use vanilla's own pattern, the supporters and detractors of a coronation or an ecumenical council, in a
panel beside the activity window: **For**, **Against** and **Undecided**.

Each delegate's position comes from one score, with no hidden roll. Hovering him shows its reasons, using vanilla's
value breakdown:

| Reason | Starting value |
|---|---|
| His opinion of the host | −30 to +30 |
| His rite's or his own tenets favor or oppose the change | ±40 |
| His community follows the host's rulings | +30 |
| He brought the matter | always For |
| How far it breaks with received practice (the controversy score) | minus its points |
| **A book:** he has mastered it | +20 |
| **A book:** it was written in his community | +30 |
| **A ban:** the man is his rival, or his friend | +40, or −40 |
| **A ban:** he is the man | always Against |

+20 or more is For, −20 or less is Against. The rest are Undecided.

**At the vote,** For and Against vote as they stand. An undecided delegate leans toward the more famous of the two
leading communities. This is the pillar redesign's Greatness rule (its 6.1), and the tooltip shows his chance. One
delegate still has one vote.

**A player who is a delegate** picks his own side on arrival, may speak once, and votes.

### 5.4 Winning them over

One choice in each debate:

| Choice | How it works |
|---|---|
| **Argue from a book** | A Learning check. The event names the best book you have mastered on the question. Success moves up to two undecided delegates, or three with a book the rite holds Authoritative. |
| **Speak with one of them alone** | A Diplomacy check on a named delegate, shown in his portrait. Success moves him one step: Against to Undecided, or Undecided to For. |
| **Call in what he owes** | He votes with you, without a roll. Uses a favor (Kehillah contracts, section 7). |
| **Put the question off** | No vote and no loss. The matter stays open, and the rite may meet again in 3 years. |

**The opponent** is the most learned delegate against you. Between the debates he tries to move one undecided
delegate. In the second debate you may also answer him directly: a Learning contest that moves a delegate one way or
the other.

**Before they arrive,** gifts, favors and ordinary opinion already count, because the score reads them. The letters
name the matter two months ahead, which gives that time a purpose.

### 5.5 After the vote

- **Passed:** it takes effect at once, after the checks that exist today. It enters the community's Greatness record
  as a great gathering.
- **Lost:** the matter closes, and the same question can't return for 10 years.
- **A narrow win on a grave question** (more than a third against, and controversy at the grave band) angers the
  losers. The leading opponent holds a grudge, and the controversy may open a Machloket.
- **A tie fails,** as today. The host's own vote counts.

## 6. What a ruling does

A motion must change something that lasts. Those that didn't were withdrawn on 2026-11-26 and stay out.

**Receive a book into the canon** is the main new motion.
- **Requirements:** the book is Authoritative in the rite; at least three living rabbis of the rite have mastered
  it; no controversy over it is under way.
- **Effect:** it becomes Foundational in that rite, through the hook that standing already reads
  (`kehillah_canon_<work>`), or whatever the books rework replaces it with (built as one list on the rite, `kehillah_canon_received`). It is then a core text there.
- **The author's community** gains a lasting entry in its Greatness record, and his descendants are told.
- **It can be undone** by a later motion, which returns it to Authoritative. A canon fixed by doctrine can't be
  touched.
- **Not here:** readings growing with commentaries (the 12-12 spec). That is a study rule, and
  [Forty Bet Din cases](https://claude.ai/artifact/ThnG3EoEaZ25U8mrF5UGob) governs those.

**A belief** and **a practice** change the rite's tenets and doctrines, as today.

**A ban on a leader.** Today any head of a rite can pronounce the full ban alone. Proposed:
- In a rite with **scholarly** leadership, the head alone may ban ordinary people. **A community's leader takes a
  Synod.** That gives the motion a reason to exist.
- **A Gaon** may still ban a leader alone. This is part of being more centralized.
- The refused ruling in the pillar redesign (4.9) is separate: a leader's ban on someone who defied his own court.
- The target rule moves from the old minhag region to the rite, like everything else.

## 7. Who follows a ruling

A Gaon's ruling, and the Sanhedrin's, stands at once. Then it has to be obeyed. One system serves both.

**Each community** (for a Gaon) or **each rite** (for the Sanhedrin) either follows or refuses. As with the sides of
a Synod, a visible score decides, and hovering shows its reasons.

**A ruling is contested** while anyone refuses:

- It is reviewed every year for **five years**. A refuser comes around as his score rises.
- **Settled:** if fewer than a quarter refuse at the end, the ruling is permanent, and it enters the Greatness
  record.
- **Overturned:** if more than half refuse at the end, a rite's tenet, practice or book returns to what it was, and
  the ruling leaves the record with a loss. The pillar redesign already names an overturned ruling as a reason for
  Greatness to fall.
- **In between,** it stands, and those who refused go on refusing without further effect.

**What refusing costs:** the refuser's opinion of the Gaon falls, and his community stops sending gifts and
questions while it lasts. Refusing is a position, not a sin: it brings no Niddui by itself.

**Ways to win someone over,** through one interaction, **Seek His Assent**, shown only while a ruling of yours is
contested:
- persuade him (Learning or Diplomacy, whichever is better);
- call in a favor, which is certain;
- threaten the ban: it may work, and it makes an enemy.

**A player who leads a community** receives the ruling as a letter, and chooses. Following pleases the Gaon and pays
Piety. Refusing pleases those of his people who hold the old practice.

## 8. The Gaon's rulings

No new activity. The two gatherings that exist gain a ruling. Only **the recognized head of the rite** may rule for
it, at most once in 10 years. The gathering itself can still be held every year.

### 8.1 The Kallah: rule by reputation

The last scene, the Questions of the Exile, becomes the ruling:

1. The scribes read the open matters. The Gaon chooses one, or answers ordinary questions as today.
2. **The first row speaks.** Whom he seated in the first scene now matters:

| He seated | Today | Added |
|---|---|---|
| The most learned | Academy fame | Their agreement gives the ruling weight everywhere (+10). They may also advise against it. |
| The most generous | Gold | Nothing. That is the price of the gold. |
| The leaders | Prestige, opinion | Those leaders' communities follow (+30 each) |

3. He rules, or lets it rest. There is no vote.

**Who follows a Kallah's ruling** depends on the academy: its fame, whether the community lies in its reach, whether
it already follows the Gaon's rulings, and its leader's opinion.

**A rival Gaon of the same rite,** when there is one, backs the ruling or objects. He decides by his opinion, and
communities in his reach lean his way. So Sura and Pumbedita have a reason to court each other, or not to. A favor
buys his silence.

### 8.2 The Mount of Olives: rule by proclamation

The ruling is read out on the Mount after the calendar, before the titles and bans.

**Who follows depends on who was there.** A leader who attended heard it and carries it home (+40). One who stayed
away goes by his opinion and distance. So the skill here is filling the hillside, not fame.

**Its bans become real.** Today "the ban on the Karaites" only lowers opinion. The Gaon can now also pronounce a
waiting matter's ban there, before the pilgrims, and nobody can say he didn't hear of it.

**In exile.** Today only a Gaon whose Quarter is in Jerusalem can host, so in 1178 nobody can. A Gaon in exile will
hold **the Assembly of the Academy** where he lives:
- the same activity and season, without the procession and the pilgrims' gifts;
- fewer guests, so his rulings are followed less.

**AI Gaonim** will convene it, by the Kallah's stand-in method.

### 8.3 Who can rule at each start

| Start | Bavli | Yerushalmi |
|---|---|---|
| 867 | Sura and Pumbedita, one of them the rite's head and the other his rival | No living Gaonate |
| 1066 | **Nobody:** both names have fallen | Jerusalem |
| 1178 | Pumbedita. Sura's seat is vacant. | Damascus and Giza, two rival claimants, both in exile |

Read from the [learning journeys](2026-12-15-learning-journeys.md) (14.11 and 14.12) and
[the 1178 rework](../implementation/2026-12-15-learning-journeys-overnight.md); stage 0 checks it in the game.

**A rite with no Gaon can't rule.** Its matters wait, and the leader who restores a Gaonate finds them waiting. That
gives restoring Sura or Pumbedita in 1066 a purpose beyond the title.

## 9. The road to the Sanhedrin

A goal for a dynasty: **rare, but plannable, over two or three generations.** Four steps, each worth having by
itself. The decision **Restore the Sanhedrin** stays visible to every Rabbinic ruler and shows how far each step has
come. There is no goal picker (removed 2026-11-07, for good reason).

| Step | What it takes | What it gives, even if you stop there |
|---|---|---|
| **1. The scholar** | Mastery of all three rabbinic studies, and the tenet gate | What mastery already gives |
| **2. The assent of the sages** | **Seven** rabbis who lead communities or rule land, from at least two rites, one of them leading a community in the Land | Prestige for each. At three, a lasting honor. At seven, an entry in the Greatness record. **They become the first College.** |
| **3. The Land** | A county in the Land of Israel | The county |
| **4. The court** | The decision itself | The Sanhedrin |

**Why assent.** Maimonides thought that if all the sages in the Land of Israel agreed, they could ordain again
(*Hilkhot Sanhedrin* 4:11). The renewal at Safed in 1538 was attempted on that ground, and a leading rabbi of
Jerusalem opposed it. V47 already lists "the consent of the Land's own rabbis" as an option.

### 9.1 Gathering assent

- **By a ruling.** Bring "Renew the ordination" as a matter. Every eligible delegate who votes for it assents. Under
  a Gaon, those who follow the ruling assent.
- **One by one.** The interaction **Seek His Assent** (the same one as in section 7), with any eligible rabbi of the
  faith. A favor makes it certain.
- **Your own.** A man you ordained who now leads a community assents without being asked.

**An opponent appears** once you have three: the most learned rabbi who refused. Every two years he writes against
you, and one supporter wavers unless you answer. He stops when you win him over, or when he dies.

**It outlives you.** Assents belong to the seeker and pass to his heir as leader. A supporter who dislikes the heir
must be asked again. One who dies is lost.

### 9.2 Reaching the Land

A leader abroad can already do this, but nothing tells him so:

- **Stand for the Seat** has no limit of distance. Once you have three assents, the decision's requirement names the
  communities in the Land, and an alert tells you when one of their seats falls open.
- **Petition for Land** stays for a leader in the Land. It appears only once step 2 has begun, which removes a
  decision from everyone else's list. Its odds gain +3 for each assent and +30 for a favor owed by that lord, beside
  today's factors, so there is something to work on.
- **A ruler** who holds land there already has this step.
- **Moving a whole community there by choice** is an open question in
  [ambitions and agency](../iteration/2026-12-19-ambitions-and-agency-direction.md) (its question 4) and isn't
  decided here.

### 9.3 What changes in the requirements

| | Today | Proposed |
|---|---|---|
| Other rabbis | Four, anywhere, with no say | Seven who assented |
| Piety level | 5 | 4 |
| Cost | 2,000 Piety, 1,500 Prestige | 1,000 Piety, 750 Prestige |
| County in the Land, three studies, tenet gate, no head of the faith | Required | Unchanged |

The price moves from points saved up to people won over.

## 10. The Sanhedrin sits

**Its own activity,** shown only to the Nasi. It runs like a Synod (section 5), with these differences:

- **The College votes.** Members are called, and only they vote, whether they lead a community or rule land. Others
  may attend and speak.
- **A College worth the name.** Those who assented are seated at the founding. Seats still go to rabbis within
  range, as Daniel decided on 2026-10-20, but **while fewer than seven sit, the nearest willing rabbis beyond it may
  be seated**. In the live test of 1066 only two members sat.
- **Quorum:** three members besides the Nasi. **Rest:** 5 years.
- **Matters** come from every rite of the faith.

**Each rite then accepts or resists** (section 7), and the ruling applies only in rites that accept:

| Reason | Starting value |
|---|---|
| The rite's head's opinion of the Nasi | −30 to +30 |
| Each College member from that rite | +15, up to +45 |
| The rite holds Iyyun ha-Talmud or Pesak | +20 |
| The rite holds Messianic Hope, Temple Service or Sacred Homeland, but neither of those two | −20 |
| How far the ruling breaks with that rite's practice | minus its controversy points |

So **seating a rite's rabbis is how you win it**. That gives the College a purpose between elections.

**Permitting or forbidding a belief** works on the whole faith in the engine, so it can't be refused rite by rite.
It needs two thirds of the College instead of a majority.

**A rite that resists** loses opinion of the Nasi and of the rites that accept him, and they of it. It also risks a
schism, by the Machloket's own method. Both were decided on 2026-11-15.

**The last goal:** when every rite accepts the court's latest ruling, the Nasi has done what the court was restored
for. It is news to the whole faith and the largest entry a community's record can hold.

**Kept as they are:** the election, the seat county, the lapse and its repair, and the change of government on
gaining land. They passed live tests in October.

## 11. What a player sees

| Player | Today | After |
|---|---|---|
| Most community leaders | Synod and Sanhedrin intents, greyed out | Neither. One interaction with their rite's head. |
| Head of Ashkenaz, Sepharad or Merkabah | The same intents, one usable | **Synod** |
| A Babylonian Gaon | Kallah, and the greyed intents | **Kallah,** with a ruling if he heads the rite |
| The Land of Israel's Gaon | Mount of Olives, only from Jerusalem, and the greyed intents | **Mount of Olives,** or the Assembly in exile |
| The Nasi | Sanhedrin intent | **The Sanhedrin** |
| A community leader in the Land | Petition for Land, always | Only once he seeks the renewal |

**In total:** two activities for a handful of characters, two interactions, two alerts, no new decision, and two
intents fewer in every Bet Din.

**Text** follows the mod's rules: first person in event text and "you" in tooltips; options named in the world's
voice; odds and pillar changes shown by vanilla tooltips, never in prose; pillar changes as sizes; every person a
real, chosen character; every book, tenet and trait linked. The word *takkanah* goes, since nothing here enacts one.

## 12. AI, saves and dead code

**AI**
- An AI head convenes when a matter is waiting and his rite has rested: 35% a year, the Kallah's figure. He uses the
  landed stand-in, because the engine never plans an activity for a landless host.
- An AI Gaon rules only on what he expects at least half to follow.
- AI leaders bring matters rarely: at most one a year in each rite.
- **AI leaders don't seek the Sanhedrin at first.** They can still oppose yours, or assent.

**Existing saves**
- A Synod under way inside a Bet Din closes without a ruling, and the sitting finishes as an ordinary one.
- A tenet queued by a book controversy becomes the rite's first matter.
- A sitting Sanhedrin keeps its Nasi, seat and College. Its rites count as accepting until its next ruling.

**Removed:** the two intents, and the text, flags, values and triggers of the ten motions that can no longer be put.
The ketubbah clause is read by one Bet Din case, so that case is checked first.

**Fixed on the way:** `kehillah_sanhedrin_set_rite_doctrines_effect` names four rites and misses Sepharad and
Yerushalmi. After a lapse, one that had been the main rite may keep a temporal head. It should go through every rite
of the faith.

## 13. My choices, for Daniel to change

He agreed to: the Synod as its own activity, rulings in the two gatherings, and the Sanhedrin as a staged goal. These
are **(mine)**:

1. **A leader can be banned only by a Synod** in a rite with scholarly leadership (section 6). This takes a power
   away from those heads.
2. **Matters:** three open at a time, lapsing after 10 years.
3. **Rest between rulings:** 10 years for a rite, 5 for the Sanhedrin.
4. **Five years** before a contested ruling is settled or overturned, and the quarter and half lines.
5. **Seven assents,** from two rites, with one leading a community in the Land.
6. **The lower price** of restoring the Sanhedrin (9.3).
7. **Seating rabbis beyond the range** while fewer than seven sit. This loosens his decision of 2026-10-20.
8. **The Assembly in exile** (8.2). The 2026-12-16 rework of the 1178 start limited the Mount of Olives to a Gaon in
   Jerusalem. The Mount itself stays that way.
9. **A rite without a Gaon can't rule at all** (8.3), so the Bavli rite is silent in 1066 until someone restores one.
10. **AI leaders don't seek the Sanhedrin** in the first version.

## 14. To check in the engine first

Each is a small probe. A failure changes the plan in the last column, not the design.

| Check | If it fails |
|---|---|
| Our own copy of vanilla's side panel (`gui/activity_window_widgets/coronation_supporter_detractor_widget.gui`) shows our guest lists and updates when a guest changes side. It needs a copy because vanilla's text speaks of coronations. | Name the sides in the event text and the activity log |
| A third list, Undecided, fits in the panel | Show it as a count with names in its tooltip |
| A landed stand-in hands a Synod to an AI head. For the Kallah this handover was **never seen to finish**. | Fix it for both, or run AI rulings without a gathering |
| How many leaders each rite has in 867, 1066 and 1178, and who heads it | With fewer than five, also call the heads of its yeshivot |
| A list of supporters passes to an heir at death | Keep it on the heir's house |
| A sitting with the old Synod intent survives the update | Leave the intents in place, hidden, for one version |

## 15. Build order

Each stage is committed, documented and usable by itself. **Before stage 1:** reread the books, pillar and contracts
build notes, because their names and hooks will have changed, and correct this document with a dated note.

| Stage | What | Done when |
|---|---|---|
| **0. Probes** | Section 14, in a debug events file | Each has a written answer in the build note |
| **1. Matters and the Synod** | Sections 4, 5.1, 5.2, 5.5; belief, practice and ban as motions; the alert; the intents and dead code removed; the lapse fix | A head calls a Synod from the activity list and changes a practice in five screens. A Bet Din shows no Synod. |
| **2. Sides and persuasion** | 5.3, 5.4 | A player can say who is against him and why, and can turn a losing vote |
| **3. The canon** | Section 6 | A book is received, and the ledger shows it as Foundational in that rite and no other |
| **4. The Gaon** | Sections 7 and 8 | A Kallah ruling is contested, one refuser is won over, and the ruling settles. Another is overturned. |
| **5. The court** | Section 10 | The College votes, one rite resists, and its practice doesn't change |
| **6. The road** | Section 9 | From a start in the Rhineland, each step can be reached without a console command, except waiting |

Schism (section 10) comes last in stage 5, behind its own check, because creating a rite touches the most.

## 16. Files

| Area | Files |
|---|---|
| New | `activity_types/kehillah_synod.txt` and `kehillah_sanhedrin.txt`, written by one generator so the two can't drift apart; `kehillah_matter_*`, `kehillah_reception_*` and `kehillah_renewal_*` effects, triggers and values; `gui/activity_window_widgets/kehillah_synod_sides_widget.gui`; `events/kehillah_synod_debug_events.txt` |
| Changed | `events/kehillah_{synod,reform,kallah,olives}_events.txt`; the Synod, Sanhedrin, reform, Kallah, Olives and cherem effects and triggers; the Bet Din activity; `kehillah_sanhedrin_decisions.txt`; their localization |
| Generators | `scripts/kehillah_reform_build.py`, `kehillah_synod_agenda_build.py`, `kehillah_synod_vote_build.py`, and the test `test_kehillah_synod_consolidation.py`. Edit these, never their output. |
| Vanilla overrides | None expected |

Another session's work touches `kehillah_synod_on_actions.txt` today (the books migration). Stage 1 starts from the
committed version.

## 17. Testing and records

- **Every stage:** xTiger on the files touched, the generator test, and a debug event that reaches each state
  (matter open, vote close, ruling contested, two assents short).
- **In the game:** a checklist for each stage, and a watch of `error.log`. The Synod as consolidated on 2026-11-26
  has **no recorded live pass**, so its enacting code is tested in stage 1, not assumed.
- **A soak after stage 4:** at least 25 years without a player, counting matters, synods, Kallot and rulings settled
  or overturned. The aim is one ruling in each rite every 15 to 25 years.
- **Records:** a build note in `docs/implementation/` with one section for each stage and what departs from this
  spec; a dated test log; this document's status line; ROADMAP.

## 18. Not in this rework

- Takkanot that bind communities to a duty, such as a shared ransom fund. They need a real cost and payout, which
  mutual aid and contracts may give them later.
- The Kohen Gadol, the Mashiach, and a Sanhedrin sitting beneath either.
- A calendar dispute between the Land of Israel and Babylonia. The Mount of Olives would be the place for it.
- Leading a community to the Land by choice (9.2).
