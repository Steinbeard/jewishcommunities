**Status:** PROPOSAL, 2026-12-25. Nothing here is built. Daniel asked for one design covering exile, "Found a Jewish
Community" and how an adventurer gathers Jewish followers, on the basis that a leader may also lead a healthy community
away by choice, with some families refusing to go. Revised the same day with his answers (section 9); one question is
still open.

**Would supersede when built:** in [V34](v34-outlook-teachings-and-founding.md) section 6, the exile terms (who counts
as an exile, the price, the ten followers); in
[adventurers, seats and invitations](2026-11-14-adventurers-seats-and-invitations.md) section 4, the household a town
always invents for a visitor.
**Reopens** what [V30](v30-expulsion-and-householders.md) declined, moving a community, but by the exiles' route: the
Quarter itself never moves.
**Builds on** the [direction note](../iteration/2026-12-19-ambitions-and-agency-direction.md) sections 5 and 9,
[V32](v32-host-arrest-and-exile.md), [invitation letters](2026-11-25-invitation-letters.md),
[home community](2026-11-23-home-community.md) and
[idle families](2026-12-07-idle-families-and-sending-away.md).

# The band on the road

## 1. In short

Leaving a town, wandering and founding a new one are separate pieces today. This makes them one journey:

1. **Every leader who leaves with people leads a band.** How he left decides who comes and what they carry.
2. **The road has a purpose and a limit.** Real families join, families tire and settle, and towns can help.
3. **There are four ways to end it:** found a town, take a seat, settle the families in someone else's town, or go home.
4. **The band outlives its leader.** His heir inherits it.

## 2. What is wrong today

| Problem | Where |
|---|---|
| Only an expulsion makes exiles. A leader whose town collapses loses his whole court and pays full price to start again | `kehillah_dissolution.0002`, `kehillah_departure_effects.txt` |
| If the leader dies on the road, the cheap founding, the waived followers and the saved chest are lost | `kehillah_exiles_from` and `kehillah_exiles_chest` are stored on the character |
| A lay leader can be driven out and then find he may not found a town, because he isn't learned enough | `kehillah_leader_is_rabbinic_trigger` |
| The game finds AI exiles a home. A player without a friend to turn to gets nothing more after leaving | `kehillah_exiles_seek_home_effect` is for the AI only |
| Ten Jewish followers come from about three paid visits. Each family is invented on the spot, while real homeless families wander nearby and can never join him | `kehillah_visit_effects.txt`; the `kehillah_wanderers` list |
| The founding tooltip says a nearby community or a welcoming lord is needed. For a player neither is | `kehillah_found_community_site_tt` |
| A new exile camp starts almost out of supplies and begins to starve within weeks | V32's open question |

## 3. How you left decides your terms

| How he left | Who comes | Money | Price to found | The new town begins |
|---|---|---|---|---|
| **Driven out** | Every free Jew of his court (as today) | The chest, less what the lord takes (as today) | One tenth (as today) | United by what it survived (as today) |
| **Fallen Jewish ruler** | As today | As today | One tenth (as today) | As today |
| **Led out by choice** | The families who agree | Their share of the chest | Half | Somewhat more united than usual |
| **The town collapsed** | The few who still trust him | His own purse | Half | As any new town |
| **Fled an arrest** | His household and closest friends | His own purse | Half | As any new town |
| **Stepped down alone, or put out under a ban** | His household | His own purse | Full | As any new town |

- **"The few who still trust him"** are his family, friends, disciples, and families whose head thinks well of him. This
  uses opinions and relations the player can already see.
- A leader baptized by force leads no band.
- **Discounts don't add up.** A lord's invitation already halves the price. The best single discount counts.
- **Supplies:** every band that leaves with people sets out with enough for a few months. Someone fleeing an arrest gets
  less. The amount is set in play, so that a normal journey to a neighboring realm doesn't starve.

## 4. Leading the community out

One decision, **Leave the Community**, replaces Step Down. It opens an event with the possible successor in the
portrait, and asks how he will go:

- **Alone.** Today's Step Down, unchanged.
- **With those who will come.** The next event names the families who would go and the families who would stay.
- **Not now.**

**Who agrees.** Each family answers for itself, from what the game already knows: their opinion of him; kinship,
friendship or discipleship; a post they would give up; and danger to the town (low Stability, a crisis, an expulsion
announced). The tooltip on each name gives that family's reason in vanilla's reason format.

**One more word.** Before leaving he may win over one refusing family, by calling in a favor its head owes him or by
paying for its move.

**The lord.** He is losing taxpayers. The leader may ask leave, and the lord names a price or refuses, or he may go
without asking. Going without leave costs the lord's goodwill and risks pursuit through the arrest rules that already
exist. There is a real precedent: Rabbi Meir of Rothenburg was seized in 1286 while leaving Germany and died in prison.

**The town left behind.**

- If enough families and a fit successor remain, the town goes on under him. It keeps its Quarter, its remaining chest
  and its books, and loses Prosperity and Stability according to how many left. It becomes the leader's home community.
- If not, the player is told plainly that the town will end. The lord seizes nothing.

The AI never takes this decision in the first version.

## 5. On the road

**People who join.** When the band camps near real homeless families (the `kehillah_wanderers` list), one of them comes to
the fire: a named family head, in a portrait, with the town they lost. Take them in, give them food for the road, or send
them on. Joining costs nothing. This happens to any Jewish adventurer, not only exiles.

**People who tire.** A band led out of a town expects a home. For the first three years nobody leaves. After that,
families begin to think about it, and the game says so with vanilla's own marker: the "might leave" icon beside a
character, whose tooltip says he will stay if given a reason, such as a post or a place as a knight (Daniel,
2026-12-25).

- The player answers as he would at any court: give someone in the family a post, or find a town first.
- A family that does leave goes together and is listed among the families on the road, so it settles in a real community.
- One event marks the day the three years are up, spoken by a named family head. Nothing else is needed.
- Ordinary adventurers are not affected.

His close family never leaves. A leader with nobody left is an ordinary adventurer again.

**Towns.** Visit the Jewish Community gains one choice for a band: **Ask them to take my people in.** As many families
settle as the town has work for. If all of them do, the band's journey ends with honor: Piety, Prestige, and that town as
his home community. He may go on as a lone adventurer.

**The way home.** If a driven-out band's old lord dies, or his realm allows Jews again, a letter invites them back.
Founding in the old county then costs nothing, and the town's recorded history continues. Medieval rulers did recall
Jews they had expelled, as France did in 1198 and 1315.

**Where to go.** When the band sets out, and from the camp afterwards, the player can see up to three places that would
have them: the nearest fit county, a realm that encourages settlement, and any open invitation. The search is the one the
AI already uses.

**When the leader dies.** The heir inherits the band with its terms, its saved chest and its three-year clock.

## 6. Founding a town

| Rule | Today | Proposed |
|---|---|---|
| **Learning** | The leader must be learned | The leader, **or any adult in his camp who shares his faith**, must be. A lay leader brings a rabbi |
| **People** | Ten Jewish followers, children included; none needed for exiles | The same. The tooltip shows how many he has |
| **Place** | A peaceful, settled county that allows Jews and has no community | The same for players. The tooltip is corrected |
| **Price** | Full, or one tenth for exiles | By section 3 |

- If someone else brought the learning, he is offered the Chief Rabbi's post as the town is founded.
- The decision text stops saying the founder becomes "its rabbi".
- The AI's rules for where and how often it founds don't change.

## 7. Gathering followers

**Where the visit stands (checked 2026-12-25).** It is complete in the files and still matches the current base-game
event. No play of it is recorded: checklist item V15 is blank, and the Eldad and Petahiah stories, which use it, never
got a completed test. Four weak points:

- Every family is invented. The leader's real people without work are never offered.
- The player chooses a trade, not a person. He meets the family only after paying.
- A small, poor town can spare a family as easily as a great one.
- **Praying has no limit.** It can be repeated at once for more Piety and the leader's regard.

**The new introductions.** The leader presents up to three named people, with portraits and skills, and the player picks
one, who comes with spouse and children:

1. **People without work in that town come first** (Daniel, 2026-12-25). They are the leader's real courtiers, chosen by
   the rule Ask Families to Leave already uses, so nobody with a post, a trade, studies or close kin to the leader is
   offered. They really move, and the town is relieved.
2. **If fewer than three can be spared, the rest are invented,** as today: a scholar, a merchant or a guard. A struggling
   town invents at most one.

The price and the three-year wait per town stay. A learned person is marked as able to serve as the new town's rabbi.
Praying rewards the player once a year in each town.

Families on the road (section 5) are the other source, and are free.

## 8. How it would be built

**The "might leave" marker.** Vanilla never lets an adventurer's followers leave: `courtier_allowed_to_leave_trigger`
excludes every camp. The mod would replace that one trigger, adding an exception for a band past its three years. The
chance of leaving is already in a file the mod replaces (`courtier_management.txt`). The icon and its tooltip are
vanilla's, with wording for camps. **To check in play first:** that the engine has no second rule against it.

**Where the state lives.** The band's record goes on the **camp title**: how they left, the county, the chest, and the
date they set out. When an heir takes the title, the record is copied to him, so the files that already read
`kehillah_exiles_from` from the character keep working.

**What stays.** The way a leader becomes an adventurer (`kehillah_departure_prepare_effect` and
`kehillah_departure_finish_effect`) isn't touched, apart from supplies and the record. A camp becomes a town only through
the existing founding effect, never by changing its government.

**Stages.** Each can be played on its own.

1. **Repairs:** the founding tooltip and text, a rabbi in the camp counts, supplies, the heir inherits, and the limit on
   praying. Then the visit is played for the first time (V15).
2. **One set of terms:** section 3 for every way of leaving, with the few who still trust him.
3. **Gathering:** the new introductions, and families on the road.
4. **The road:** places to go, families who tire, settling them in a town, the letter home.
5. **Leave the Community:** section 4.

**To settle before building:**

- Stage 1: what vanilla does when a landless leader dies with no heir in his camp. If the player's game would end, the
  band needs a way to choose a successor.
- Stage 2: whether `kehillah_dissolution.0002.a`, which ends the town inside a visible option, floods the error log. A
  similar option did.
- Stage 5: what happens now to a town's books when its leader goes. The direction note wants him to carry a few.

**To play:** a player driven out with no friend to turn to (no record of this exists); a leader dying on the road; a lay
leader founding with a rabbi in camp; a collapse; a real family joining; a band waiting past three years; leading out a
healthy town, with and without the lord's leave; and an old save with exiles already on the road.

**Left out:** choosing which books and customs to carry, contracts made for bands, the AI leading towns out, and rival
bands.

## 9. Daniel's answers

1. **A lay leader may found a town if a rabbi travels with him.** Recommended yes. Daniel asked why he can't already
   (2026-12-25). There is no design reason: the rule only ever looked at the leader himself.
2. **Families start to leave after three years.** DECIDED yes, shown with the base game's own marker.
3. **Should leaving with families need the lord's leave?** OPEN. Recommended: yes, with the choice to go without it.
4. **A leader whose town collapsed pays half price.** DECIDED yes.
5. **Visits offer the town's own people without work first, and invented ones otherwise.** His suggestion, now section 7.
