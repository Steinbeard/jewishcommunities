**Status:** PROPOSAL, 2026-12-25. Only stage 0 of section 13 is built, and played the same day:
[repairs to the landed Kehillah](2026-12-25-landed-kehillah-repairs.md), [as built](../implementation/2026-12-25-landed-kehillah-repairs.md).
Nothing after it is, and the seven questions of section 14 are open. Daniel asked for one design covering messianic movements, risings, a
county that turns Jewish, the Temple, sacrifices, working Kohanim, the King of Israel, the government of a Jewish realm, and
how a community becomes a landed county. Section 13 is the build order and section 14 the questions for him. Choices marked
**(mine)** are not his. Numbers are first drafts. Code and base-game facts were read on 2026-12-25 (CK3 1.21.2); nothing was
tested in the game for this document; where the games of stage 0 showed something else, a dated line says so.

**Would supersede when built:**
- [Fallen realms, risings and majorities](2026-11-15-fallen-realms-revolts-and-jewish-majorities.md): section 4 (the yearly
  roll for a majority), the outcomes in section 3, and its four open questions.
- [Headship offices](2026-11-15-headship-offices-and-tenet-gates.md): fills in its unbuilt parts 2 and 4. Its decisions stay.
- [Revival tenets](../implementation/2026-11-15-revival-tenets-and-integration-audit.md): the three-year deadline of the
  Messianic Mission, and Restore Jerusalem's Temple Service as a single payment.
- `kehillah_landed_government`, from [V47](v47-gaon-and-the-seat-of-the-sanhedrin.md).

**Builds on** Daniel's decisions of 2026-10-19 on landed government (ROADMAP, "Open design: landed Jewish polities"), his rule of
2026-12-24 for [Jewish realms](2026-12-24-heads-of-the-jews-and-tribute.md#9-jewish-realms-a-rule-for-now), and the
[Sanhedrin build](../implementation/2026-12-24-synods-and-the-sanhedrin.md).

# From community to kingdom

## 1. In short

One road, in four stretches. Each is worth having if you stop there, and each can be lost again.

1. **The town becomes Jewish.** A community at the height of its Stability or Greatness slowly turns its county.
2. **The land becomes ours.** By the lord's grant, by a rising, or under a Jewish king.
3. **Something is restored.** The Sanhedrin, the priesthood and the Temple, or the crown.
4. **Someone claims to be the Mashiach.** This can start at any point, and usually ends badly.

Three rules hold it together:

- **One government for every Jewish ruler with land.** A count under the King of France, a duke in Galilee and the King of
  Israel all have it. "Landed Kehillah" goes away. (Section 3)
- **A community becomes a county when two things are true:** its lord is Jewish, and so are its people. (Section 6)
- **There are three crowns: Torah, priesthood and kingship** (Avot 4:13). Nobody easily wears two. (Section 7)

## 2. What exists, and what is wrong with it

Most of these pieces have code from November. **I found no record that a rising, a messianic mission, a sacrifice or the Kohen
Gadol was ever played.**

| Piece | Today | Problem |
|---|---|---|
| **After a won rising** | The leader moves to the landed Kehillah government | **He is defenceless.** That government removes all levies, and 10 each from his men-at-arms and knight limits |
| **A messianic rising** | It promises Jerusalem within three years | **He can't fight for it.** The holy-site war excludes every Kehillah government, landed ones too |
| **His rank** | His first title stays the community, a duchy | He can only be the vassal of a king or higher, so a small Jewish realm can't hold him |
| **His chest** | The community government has a treasury and the landed one doesn't | The code doesn't say what happens to the gold |
| **A Jewish majority** | A hidden yearly roll of about 1%, at the top level of Affluence | Nothing shows it or lets you work on it. After fifteen years 4 of 57 communities had that level |
| **The Temple** | A decision restores the service for 1,000 gold and 1,000 piety. The base game's Third Temple is a separate building upgrade at the same price | Neither knows about the other, and building the Temple has no event at all |
| **Sacrifice** | One pilgrimage intent, with one text | Every offering is the same, whoever brings it |
| **Two High Priesthoods** | Ours needs a Kohen. The base game's decision is also still there for some Jewish faiths | The base game's version may seat the ruler, his chaplain or an invented man, Kohen or not |
| **Kohanim** | The trait passes from father to son | Jews the game invents after the start never have it, so there may be no one to serve |
| **The Kohen Gadol's heir** | If the office heads the faith, only a Kohen can be elected | If it sits under another head, nothing asks for a Kohen, and the office ends when the heir isn't one |
| **Asking for land** | A leader in the Land may petition his lord | It works only if that lord holds the county himself. Usually a count does |
| **King of Israel** | The base game's decision: three duchies, high prestige and piety | It doesn't ask who may be king, and changes nothing about how he rules |

**2026-12-25, after stage 0.** Repaired: the winner's defence, his war for Jerusalem, his chest, and the Kohen Gadol's heir. Three
rows were wrong. The chest was never lost: the game turns it into the leader's gold when he takes land. Rabbinic Jews never see the
base game's High Priesthood while their faith has no head. And the election that was to keep the office among Kohanim never ran for
a Jewish faith, so the Kohen Gadol's ordinary heir followed him.

**A free asset:** the base game ships a painted Jewish Temple scene (`gdp_jewish_temple`) that I found none of its events using.

## 3. The government

### 3.1 The name

Recommended: **Edah** (עדה), the assembled people as a political body. A *kehillah* is one town; the *edah* is all of them
together, and in the Bible it is the edah that makes a king: "they called him to the edah and made him king over all Israel"
(1 Kings 12:20). The base game already uses native words this way (Mandala, Wanua).

| Other name | Why not |
|---|---|
| Landed Kehillah | You don't want it, and a king doesn't rule a kehillah |
| Malkhut (kingship) | Wrong for a count |
| Nesiut (rule of a nasi) | The mod's Nasi heads the Sanhedrin |
| Covenantal | Close in sense, but we have a tenet called Covenant Community |

**Titles (mine):** a county is the *Kehillah of* its town, led by a Rosh; a duke is a Sar; a king is Melekh or Malkah. So the old
word stays where it belongs, on the town.

### 3.2 What it is made of

| From | What it takes | What it leaves out |
|---|---|---|
| **Feudal** | Levies, men-at-arms, crown authority, fixed vassal contracts, legitimacy, a royal court, inheritance in the family | – |
| **Clan** | Names by the father, and later house unity | Tax collectors and viziers, and the clan flag, which brings Islamic content with it |
| **Kehillah** | The Quarter, the library, the yeshiva, the Bet Din, study and writing, the festivals, the communal offices | Contracts, the charter, the three pillars, leadership styles, and choosing the heir by merit |

- **So it is closer to feudal than to clan.** Most of what makes clan rule feel different is its taxes and its Islamic offices.
- **House unity is the clan idea worth having,** and it has its own history: the Hasmonean kingdom fell when two brothers,
  Hyrcanus and Aristobulus, fought over it and both turned to Rome. It comes later, with our own stages.
- **No pillars,** as you decided on 2026-10-19. A county already answers the same questions: prosperity for Affluence, control and
  popular opinion for Stability. **The Greatness record stays with the town,** because its books and teachers do.
- **The king's covenant (mine).** When a ruler takes the government he swears to his communities, as David did at Hebron (2 Samuel
  5:3). In play this is his legitimacy: it rises when he judges, teaches and keeps the festivals, and falls when he breaks a
  contract or ignores the court.

### 3.3 The Quarter at the capital

**Every ruler on this government has a Quarter at his capital.** This follows your decision that a landed Nasi keeps the domicile
and the beit midrash, and it solves a second problem: a yeshiva today counts only if it stands in a Quarter, so landed rulers have
a weaker copy with no terms or students (ROADMAP, Track B). With a Quarter, a king's yeshiva is simply a yeshiva.

- **It is a smaller Quarter:** Synagogue, Beit Midrash, Mikvah, Sofer's Workshop, Hekdesh. The county's own buildings do the
  trading and defending.
- **A community that gains land keeps everything it built.** Trade buildings already standing stay; no new ones are offered.
- **The engine allows it.** The base game's landed estates move with the ruler's capital by a setting we can use.
- **If the test fails,** the fallback is the temple holding, which already carries a landed ruler's library.

### 3.4 Who gets it

| Ruler | How |
|---|---|
| A community leader who gains land | At once |
| A Jew who receives his first county | At once |
| A Jewish count under a Christian or Muslim lord | The same government. His lord's law on the Jews still binds him (your decision, 2026-10-19), so a ban can cost him the county |
| The Nasi of the Sanhedrin | The same government. It meets every condition you set for his |
| The Khazars, the Beta Israel, a feudal lord who converts | They keep what they have, and may change by a decision, **Gather the Edah** |

**The size of the job.** Script and interface files ask "is this a Kehillah?" about 1,000 times, and today a landed leader answers
yes. The new government should answer no and carry its own flag. Each system in the table above is then opened to it on purpose.
It is slower, but a king will never be offered a community's work by accident.

## 4. A county becomes Jewish

**Two roads, as you asked, and they feel different:**

| | The town grows from within | The neighbors come in |
|---|---|---|
| **Needs** | Stability at Steadfast (the top level) | Greatness at A Light to the Diaspora (the top level) |
| **Also** | Seven families | A yeshiva, or a leader who is a rabbi |
| **What is happening** | Families stay, marry here, and others move in | People drawn by the teachers take on the faith |
| **Who minds** | The townsmen | The clergy, badly: converting Christians or Muslims was a capital crime |
| **Culture** | Changes together with the faith | Follows ten years later |

Affluence no longer counts. Two roads at once go faster, not twice as fast.

**It can be seen and worked on.** The county carries a share, from 0 to 100, shown on the community's card as *A few streets*,
*A quarter of the town*, *Half the town* and *Most of the town*. Starting values for each year:

| | Change |
|---|---|
| At the top level | +4 |
| Each family beyond the seventh | +1, up to +3 |
| The lord is Jewish | +4 |
| The lord encourages Jews to settle / discourages them | +2 / −3 |
| A small town (prosperity under 10) / a great one (30 or more) | +2 / −2 |
| The pillar falls one level | It stops |
| The pillar falls further, or settlement is banned | −5 |

So it usually takes 15 to 30 years: one leader begins it and his successor may finish. It can't happen in the realm's capital **(mine)**.

**The lord answers.** This settles question 4 of the November spec: yes, it angers him. At *Half the town* he notices, and at the end
he must decide. He may let it be, raise the tribute, settle others in the town (the share falls by 20), or restrict the Jews.
Danger rises by 10 from half way on. A favor he owes buys his silence once.

**When it is done,** the county keeps the community's faith. The leader hears it from a named person of the town, and three doors open:
ask for the county, rise for it, or live there quietly.

**The computer's communities** can do this too, under a game rule: *Off, Rare, Normal*.

## 5. Getting the land

### 5.1 Asking

**Petition for Land** works today only for a community in the Land of Israel that has begun the road to the Sanhedrin. Open it to
**any community whose county is Jewish.** Its odds already prefer a Jewish lord, one with land to spare, and a poor county. The
leader becomes a count under that lord.

**The lord must hold the county himself,** and it can't be his capital. That rule should stay: a king who takes a county from his own
count to give it to us would be a tyrant. Where another count holds it, the ways left are a rising, or a Jewish lord (section 6).

### 5.2 Rising

The rising stays, with these repairs:

| Change | Why |
|---|---|
| **The winner takes the Edah government** | He gets levies, knights and wars of his own |
| **His county becomes his first title** | He can then be anyone's vassal, or stand alone |
| **A middle ending.** If he is ahead when peace is made, the king grants the county and keeps him as a vassal | Beating an emperor outright is close to impossible, so today nearly every rising ends in disaster |
| **If he wins the duchy, the towns that rose with him become his vassals.** If he wins only a county, each stands alone | Question 2 of the November spec |
| **Winning a messianic rising is a deed** (section 11) | Question 1: it doesn't fulfil the promise, but it buys time |
| **A Jewish vassal who loses everything** also gets the fallen ruler's choice | Question 3 |

**One to check:** what the base game's own popular revolts do in a Jewish county under a foreign lord. Two risings in one town would
be a mess. The community should lead, or stay out by choice.

## 6. When a community and a county become one

### 6.1 The rule

| | The people are not Jewish | The people are Jewish |
|---|---|---|
| **The lord is not Jewish** | A Kehillah, as today | A Kehillah that may ask for the land or rise for it |
| **The lord is Jewish** | A Kehillah, as today. Its town turns faster | **After five years, the two become one** |

The five years keep a war that swings back and forth from making and unmaking communities. This is your idea of 2026-12-24
("communities convert to their landed version when under direct Jewish rule"), with one condition added: the people. A Jewish king
of Christian Toledo still has a Jewish minority there, and it still needs its own leader.

### 6.2 Who leads

| Who holds the county | What happens |
|---|---|
| **The king himself** | He chooses: make the community's leader its count, or keep the county and take the leader into his court as judge |
| **Another Jewish count** | He stays count. The leader becomes his judge or his chaplain |
| **You lead the community** | **Nothing happens without your yes.** You may ask for the county, with good odds, join later, or stay as you are |

A player is never moved into a position he can't play. If the count refuses to step aside for him, he remains a community leader.

### 6.3 What moves

| | Where it goes |
|---|---|
| **Books** | To the county's temple holding, by the path that already protects a library when its community gains land |
| **Yeshiva, with its fame, head and students** | To the count's Quarter |
| **Buildings** | If the leader becomes count, his Quarter simply stays. If not, the better of each building stands |
| **The Greatness record** | To the county, by name and year |
| **Families** | The count's court, up to its size; the rest are the town |
| **The chest** | The count's gold |
| **Open work and loans** | Finished or paid off first. Joining waits for them |

### 6.4 And back again

If a Jewish county falls to a foreign lord, the community comes back **with its own name, record, books and yeshiva**, led by the
fallen count if he wishes. Today a fallen realm leaves behind new communities under invented leaders. **The record belongs to the
town, not to the man.** This is what lets one town be a community, a county and a community again over three centuries.

## 7. Three crowns

| Crown | Who | How it is won | What it decides |
|---|---|---|---|
| **Torah** | The Nasi and the Sanhedrin | Built: the assent of seven rabbis, and a county in the Land | The law: tenets, practice, canon |
| **Priesthood** | The Kohen Gadol | The altar, then the office (section 8) | The Temple, the calendar of offerings, who may serve |
| **Kingship** | The King or Queen of Israel | Three duchies, and someone to vouch for him (section 10) | War, land, taxes |

### 7.1 Which one heads the faith

You settled the principle on 2026-11-15, and part of it is built: **the first office restored heads the faith.** A later one exists
under it.

| Faith | Its head |
|---|---|
| **Rabbinic** | The Sanhedrin **or** the Kohen Gadol, whichever comes first |
| **Samaritan** | Its own Kohen Gadol at Gerizim, from the start. Built |
| **Ancient Israelite** | The Kohen Gadol. It already holds that Kohanim interpret the law, and has no head yet |
| **Karaite, Kabarite, Beta Israel** | They keep their own heads. In a faith that has one, a Kohen Gadol serves the Temple only |

**What a Rabbinic player gives up by choosing the priesthood:**

| | Sanhedrin | Kohen Gadol |
|---|---|---|
| **Heir** | Elected by the College | A Kohen: a grown son first, then other kin, then the clergy (built 2026-12-25) |
| **Strength** | Rulings for every rite | Pilgrims, offerings and the half-shekel: piety and gold |
| **Road** | Learning and persuasion. Possible from the diaspora | Jerusalem must be held first |
| **Who resents him** | Rites that wait for the Temple | Rites that hold Iyyun ha-Talmud or Pesak |

**Changing later** is a question like any other: *Who shall judge Israel?* It goes before the Sanhedrin or a Synod, using the motions
that exist. Each rite then accepts or resists, and a rite that resists may split. All of that is built for the Sanhedrin's rulings.

~~**Remove the base game's High Priesthood decision** for Jews, so there is one road and it needs a Kohen.~~ **Dropped 2026-12-25:**
Rabbinic Jews never see it while their faith has no head, and for Karaites, Kabarites and Beta Israel it is the only way to one.

### 7.2 Two crowns on one head

A Kohen who is king may take both, as the Hasmoneans did. The people threw their etrogim at Alexander Jannaeus. So he may, but rites
that hold Iyyun ha-Talmud or Pesak think less of him, and his legitimacy is lower. **A Davidic king can't,** and no special rule is
needed: both lines pass from father to son, so nobody is born to both.

## 8. The House

Today the Temple is two payments. It should be the longest project in the game. The order is Ezra's: **the altar first, the building
later** (Ezra 3:1–6). The Mishnah agrees that offerings may be brought without a Temple (Eduyot 8:6), and a report survives of a
rabbi from Paris who meant to do so in Jerusalem in 1257.

| Step | What it takes | What it gives |
|---|---|---|
| **1. May we build?** | A ruling, or your own decision against the sages' advice | Fewer rites resist |
| **2. The altar** | Jerusalem with a Jewish population, a Kohen, peace, modest gold | Offerings, festivals, the tenet. Replaces today's decision |
| **3. The Kohen Gadol** | Today's decision, unchanged in its rules | The office |
| **4. The House** | A great project of about ten years | The Third Temple |
| **5. The dedication** | Eight days, with guests from every community | The largest single entry in any record |

**Step 1 is a real dispute.** Rashi held that the future Temple will come from Heaven, ready built. Maimonides counted building it as
a commandment. So a rite's tenets and its own tradition decide how it takes the news, and a book can be argued from.

**Step 4 uses the base game's great projects,** the system behind its cathedrals. The founder plans it, and others pay for parts:

| Part | Who may give |
|---|---|
| Stone from the quarries | Vassals. Required |
| Cedar from Lebanon | Whoever holds it, or bought at a price. Required |
| The altar of the court, and its bronze | The founder. Required |
| The curtain and the priests' garments | The Kohen Gadol. Required |
| The menorah and the golden vessels | Anyone. More splendor |
| The Levites' choir | Anyone. More piety from festivals |

Communities abroad aren't on the list of people the engine lets contribute. They give through **the collections that exist for
appeals**: the emissary comes to their door, and a player there decides what to send.

**Five events along the way,** each with a real person and a choice:
- where the altar stood, and who says so;
- a family of Kohanim whose records are missing (Ezra 2:62);
- old men who weep when they see the foundation (Ezra 3:12);
- builders who carry a sword in one hand, if there is war (Nehemiah 4);
- the Samaritans offer to help, or to stop it (Ezra 4).

**The shrine that stands there.** In the base game the Temple replaces the Dome of the Rock. That should be the gravest choice of the
road, and the game must say so first: every Muslim ruler's opinion, a likely holy war, and danger for Jewish communities in Muslim
realms. The altar alone costs a good part of this, and the House the rest. A ruler may stop at the altar. The text treats the shrine
and those who pray there with respect, and nobody in it mocks them.

**If Jerusalem is lost,** its new holder chooses to leave the House standing, strip it, or destroy it.

**The base game's upgrade button** is closed to Jews while this exists. We already replace that building's file.

## 9. Offerings, festivals and the Kohanim

### 9.1 What you bring depends on you

The pilgrim chooses at the gate, from what fits his life:

| Offering | When it appears | What it does |
|---|---|---|
| **Thanksgiving** | After illness, prison, a sea voyage or a desert crossing (Berakhot 54b) | Stress and health |
| **For a wrong done** | After a sin you must first make good to the person you wronged | Helps lift a ban or a bad name |
| **First fruits** | Rulers with land, at Shavuot | Prosperity at home |
| **The Passover lamb** | At Pesach, with your household and guests | Opinion of those who eat with you |
| **A free offering** | Always | Piety |

**You choose an ox, a sheep or a pair of doves.** A greater animal gives more Prestige and exactly the same Piety, because "it is the
same whether one gives much or little, if his heart is toward Heaven" (Menachot 13:11).

### 9.2 In a pilgrimage

The pilgrimage we already replace gains three short scenes at Jerusalem, or at Nablus for Samaritans: the way up, the offering, and
the meal eaten in the city. **Guests bring their own offering;** today only the host can. The yearly limit on the reward stays.

### 9.3 The three festivals

A new activity, **Going Up to Jerusalem,** held at Pesach, Shavuot or Sukkot. Its host is the holder of Jerusalem, or the Kohen Gadol.
The Mount of Olives gathering is a close model and has been played. Leaders come from abroad, bring offerings, and meet each other.

- **Those who can't come send the half-shekel,** a small yearly sum from the chest. It pays for the Temple, and their own lord may object
  to gold leaving his land. A Roman governor of Asia seized it for that reason in 62 BCE.
- **The Day of Atonement** is the Kohen Gadol's own event, once a year. He prepares for a week, enters alone, and the people wait. It is
  usually peaceful. Vice or neglect makes it dangerous.
- **Every seventh Sukkot the king reads the Torah to the people** (*Hakhel*, Deuteronomy 31). If he is unloved, or not of David's line,
  what they answer matters: the sages called out to Agrippa, "You are our brother."

### 9.4 Kohanim who do something

- **Three posts** under the Kohen Gadol or Jerusalem's holder: the Deputy, the Treasurer, and the Master of the Choir. The first two need a
  Kohen, the third a Levite.
- **A living:** Jewish counties send the priestly gifts, which are the Kohen Gadol's income.
- **Enough of them.** Every place where our own script invents a Jewish man rolls for Kohen or Levite, as the game start already does. The
  base game's own newcomers have no hook, so a yearly look at Jewish courts covers them.

## 10. The King of Israel

Keep the base game's decision and its price, and add the question it doesn't ask: **who says you are king?** Maimonides requires a
prophet and the court of seventy-one (*Kings* 1:3), and tells kings of David's house from others.

| Who vouches | What he needs to be |
|---|---|
| The Sanhedrin | Sitting, and willing: it votes |
| A prophet | A recognized one, with Prophetic Revelation |
| The Kohen Gadol | In office. He anoints the king |
| His own descent | Ben David |

**None is required.** Each adds legitimacy, and the crowning event names those who stand beside him, in their portraits. With none he is
king by the sword, and every vassal knows it. A **Ben David** restores the House of David, which counts most.

**What a king does:**
- **He writes his own Torah scroll** (Deuteronomy 17:18), through the Sofer and the book system. Keeping it by him raises legitimacy, and
  his heir must have his own.
- **He asks the court before a war of choice** (Mishnah Sanhedrin 1:5), if a Sanhedrin sits. Its consent makes the war cheaper. Going without
  costs opinion. Wars for the holy sites need no consent.
- **He reads the Torah at Hakhel** (9.3).
- **He calls the exiles home** (section 12).

Until there is a kingdom, a Jewish duke in the Land rules as Sar. *Nasi* would be historical, since Bar Kokhba used it, but the
Sanhedrin's head has it.

## 11. A messianic movement

### 11.1 What is missing

Today it is one man's three-year bet: gather pledges, win Jerusalem, or fail. A movement should be something that **happens to other
people too.** The best source is Maimonides' letter to Yemen, about 1172. It is written to a community that must decide whether to
follow, and it warns what the ruler will do to all of them.

### 11.2 Four steps

The middle two are Maimonides' own (*Kings* 11:4): a king who does certain deeds is *presumed* to be the Mashiach, and if he succeeds in
the rest he is *certainly* so.

| Step | What makes it so |
|---|---|
| **Herald** | Built: he prepares the way for another |
| **Claimant** | He proclaims himself, or a prophet or a movement proclaims him |
| **Presumed** | He has done two deeds, and at least one rite accepts him |
| **Certain** | He has done them all, and every rite accepts him |

**The deeds, in any order:** win a rising or a war for a Jewish county; hold Jerusalem; build the House; bring five communities home to
the Land; be king of Israel. This is why the movement comes last in the build: each deed is one of the stretches above.

**Deeds replace the deadline.** He has three years to do the first one. Each deed gives five more. When time runs out, doubt comes
as an event with a choice, and followers begin to leave.

### 11.3 The communities choose

Every community in reach gets the letter, and follows, waits or refuses, by a visible score like the one for a Gaon's rulings:

| Reason | |
|---|---|
| Messianic Hope, held by the rite or the leader | Strongly for |
| An attack or expulsion there in the last ten years | For |
| Each deed; true descent from David | For |
| A prophet or a Sanhedrin that vouches for him | For |
| Iyyun ha-Talmud or Pesak | Against, until there is a deed |
| A claimant who failed in living memory | Against |
| A learned leader | Against |

| | Follow | Wait | Refuse |
|---|---|---|---|
| **Now** | Send gold or men. Trade slows as people make ready to leave. Danger rises | Little | The claimant's followers resent you |
| **If he fails** | Stability falls hard. The lord remembers | Little | Your people credit your judgment |
| **If he succeeds** | Honor, and a place in the new realm | You may still join | You must live with it |

**A player who isn't the claimant** therefore gets the hardest choice of all. He may also write against him, as Maimonides did, or
denounce him to the lord, which makes his own town safer and is not forgotten.

### 11.4 A claimant without land

He can't declare a war for Jerusalem, so he needs another way:
- lead a rising in any Jewish county, his own or a follower's;
- **ask a king for an army,** as David Reubeni did in the 1520s. A king at war with whoever holds Jerusalem may listen, and wants something
  for it.

### 11.5 How it ends

| End | What follows |
|---|---|
| **Certain** | He heads the faith, over the Sanhedrin and the Kohen Gadol (your decision). He gains the Ben David trait |
| **It fades** | Disappointment, and debts |
| **He is taken** | His captor offers baptism or Islam, or death. Shabbetai Tzvi converted in 1666. A player chooses for himself |
| **He is killed** | Most go home. In a rite with many followers, some keep waiting and split into a rite of their own, by the method that exists |

### 11.6 Movements nobody plays

**Rare: one or two in a century,** more likely after a wave of attacks, an expulsion or a crusade, and set by a game rule. Two or three real ones
can appear in their time: Moses al-Dar'i in the Maghreb in the 1120s, David Alroy in Kurdistan about 1160, and the unnamed man in Yemen
about 1172.

**What it needs on screen:** one alert that names the claimant and says who follows, and one line on each community's card. No new
window, and no situation, because the crises already fill that place **(mine)**.

## 12. What else belongs on this road

| | What | When |
|---|---|---|
| **The exiles come home** | A Jewish ruler in the Land invites communities. Families settle, his counties grow, and their old lords resent it. It is also a messianic deed. It uses the settlers and [the band on the road](2026-12-25-the-band-on-the-road.md) | In |
| **The diaspora after a kingdom** | Danger rises in realms at war with Israel, and falls in its allies'. An envoy from Jerusalem can speak for a community in trouble | In |
| **The world answers** | A Jewish Jerusalem as a target of crusade and jihad. Check first what the base game already does | In |
| **Landed rulers join the learning** | Judge, study, write, host scholars. Mostly solved by the Quarter in 3.3 | In |
| **How a Jewish ruler treats others** | The mirror of our settlement law, for his Christians and Muslims. The base game's own tolerance rules may be enough | Later |
| **Two sanctuaries** | Samaritans under a Jewish king: Gerizim lies in the county of Jerusalem | Later |
| **A king who converts** | The Khazar story: a ruler hears a disputation and chooses Judaism | Later |
| **The sabbatical year** | Fields rest and debts are released every seventh year | Later |
| **A start with a Jewish kingdom** | For players who want to begin at the end. The Khazars and the Beta Israel are the real ones | Later |
| **King against his communities** | You ruled it out on 2026-12-24 | Out |

## 13. Building it

Each stage can be played alone. **Nothing after stage 0 should start until stage 0 has been played,** because everything stands on
code that hasn't been.

| Stage | What | Depends on |
|---|---|---|
| **0. Play and repair** | Play the rising, the mission, the altar and the Kohen Gadol as they are. Fix the winner's army, his right to the holy-site war, and his chest. Give the High Priesthood the Samaritans' rule that the heir is a Kohen. **Built and played 2026-12-25** | – |
| **1. The Edah** | The government, its names, the Quarter at the capital, the Nasi moved onto it, *Gather the Edah* | 0 |
| **2. The town turns** | The share, the two roads, the lord's answer, the wider petition | – |
| **3. Joining and parting** | A community and a county become one, and come apart again | 1 |
| **4. The rising** | The middle ending, the vassals, the county as first title | 1 |
| **5. The altar** | Offerings, the pilgrimage scenes, the festivals, the three posts, enough Kohanim | 0 |
| **6. The House** | The dispute, the great project, the dedication, the world's answer | 5 |
| **7. The crowns** | The king, his duties, changing who heads the faith, both crowns | 1, 5 |
| **8. The movement** | Claimants, communities that choose, the deeds, the endings, movements nobody plays | 4, 6, 7 |

**I would build 0, 1 and 3 first,** then 2 and 4. Together they are the clean road you asked for, and they are useful even to a player who
never sees Jerusalem.

**Tests before building,** each a small one in a throwaway save:

1. Does a landed ruler on a new government with a Quarter keep it when he gains, loses and moves his capital?
2. Can a player's community title end while he holds a county, without Game Over? The order that worked in October keeps the title.
3. Does a gift of land to a Jew pick the new government by itself, without changing Jews who already rule?
4. Can such a ruler be head of the faith? The Caliph is the precedent for a ruler who isn't clergy.
5. What happens to the chest when the government changes?
6. How often does anyone reach the top level of Stability or Greatness? After fifteen years it was 5 of 57 for each, and Greatness has been
   made harder since. If it is almost nobody, the roads in section 4 should open one level lower and run slower.
7. Great projects can place a new building when they finish. Can one also replace the shrine, which is a special building?

**Old saves:** a landed Kehillah leader moves to the new government on loading. A restored Temple service counts as the altar. A running
mission keeps its old deadline.

**Text.** Claimants, sacrifice and the Temple Mount are living questions for real people. The game reports what characters believe and never
says who is right. The sources above are quoted from memory and must be checked before any of them reaches the screen.

## 14. Questions for Daniel

1. **The name: Edah?** Recommended: yes. Nothing else is as short and as fitting.
2. **A Quarter for every Jewish ruler with land?** Recommended: yes. It is the one choice that makes a count, a king and a former community
   leader play alike.
3. **May a player's community stay separate under a Jewish king, even in a Jewish county?** Recommended: yes, for as long as he likes.
   Only the computer's communities join by themselves.
4. **The rising's middle ending,** where the king grants the county and keeps you as his vassal? Recommended: yes.
5. **Must the House replace the Dome of the Rock?** Recommended: yes, as the base game has it, with its full price shown first, and with
   the altar as a place to stop.
6. **Should the Khazars and the Beta Israel start with the new government?** Recommended: no. They may take it by decision.
7. **Deeds in place of the three-year deadline?** Recommended: yes.
