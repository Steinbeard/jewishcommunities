**Status:** BUILT and played 2026-12-25 ([as built](../implementation/2026-12-25-landed-kehillah-repairs.md)). This is stage 0 ("play and repair") of
[From community to kingdom](2026-12-25-from-community-to-kingdom.md), which Daniel asked to have specified, reviewed, built and
played on 2026-12-25. Later stages wait for his answers to that document's section 14. Choices marked **(mine)** are not his.
Third draft: five reviewers and two skeptics went through the first one, two code reviews and thirteen games through what was built
from the second. Section 12 says what they changed.
What is built and what was seen in the game goes in the implementation note, not here.

# Repairs to the landed Kehillah, the rising and the High Priesthood

## 1. What the unrepaired mod does

Two games were played on the unrepaired mod on 2026-12-25 (Worms, 1066, CK3 1.21.2). Risings were won by console, not by fighting.

| Checked | Seen |
|---|---|
| A rising against the leader's own overlord | It starts. Men muster, allies join |
| Government, Quarter, first title after a won rising | All correct |
| **Tie to the beaten king** | **He stays the king's tributary.** The quarterly charter check skips a leader who is his own host |
| **War after a won rising** | While that tie stands nobody can use a claim, de jure or holy war between the two. The day after it is cut, the king can attack him with either of the first two. **There is no truce** |
| **Soldiers** | Levies 0, men-at-arms limit 0, knights 0 |
| **An ally whose town lies in the duchy that was the prize** | **The leader takes his town.** He stays landless, now under the leader |
| An ally whose town lies elsewhere | He gets his town, with the right government and his Quarter |
| **The chest** | The game itself turns it into the leader's gold when he takes land: 25 gold and 1,195 in the chest became 1,220 gold |
| **Losing the last county** | He stays on the landed government until the next yearly check. After that check he has a chest again, but it is empty: the 1,220 stay his private gold |
| Death of a landed leader, no endorsement | Community, duchy, nine counties and gold all pass to one man, an outsider. Government and Quarter are kept |
| **The war for Jerusalem** | Refused to a landed leader on a messianic mission, although Jerusalem's ruler is in diplomatic range of Worms |
| The Samaritan priestly succession | It works. The High Priest died and a Kohen kinsman followed him |

Two of my earlier statements were wrong. The chest isn't lost. And the base game's High Priesthood decision is no duplicate for
Rabbinic Jews, who never see it (section 8).

## 2. After a won rising: free, and at peace

1. **The mod's host charter ends** when a leader is his own host, and when he holds his land as someone's vassal. This happens at
   victory, for the leader and each ally who gains land. The quarterly check does the same, so old saves heal within a quarter.
   - It ends **only the mod's own three kinds of charter**, never another kind of tribute.
   - The own-host rule doesn't touch a leader without a Quarter (the moment of a succession). A landed vassal's charter ends wherever
     his Quarter is.
   - **No new charter begins** for a vassal, or for an independent leader who holds land, wherever his Quarter stands. Otherwise a
     leader who loses the county of his Quarter but keeps another would come under the man who took it. Any other tribute he pays is
     left alone.
   - A charter never ends and starts in the same block. The mod's own notes say that fails.
2. **A five-year truce** (1,825 days) between the beaten king and the leader, and each ally who gains land. That is what the base
   game gives after a populist or independence war. **It binds both sides, after a messianic rising too.** If the beaten king also
   rules Jerusalem, the leader may still march, at the base game's usual price for breaking a truce. No truce after white peace or
   defeat: the leader holds no land, and a cooldown already stops the next rising. The truce is set after the charter has ended,
   because ending a charter wipes the truces between the two.
3. **If the king dies, the war goes on against his heir**, and a victory takes the land from the heir's realm. Today the hand-over
   looks for the dead man's counties and finds none.
4. **The notice** that a charter has ended used to say it "was sealed in the late leader's name". For a living leader with land it
   now says that a leader who holds land needs no host charter, which fits a free leader and a vassal. For a living leader without
   land whose town has changed hands, it says that the town has a new lord. Otherwise it speaks of the former leader, who may be alive.
5. The war's victory text must fit a duchy as well as a town. The game writes the truce line itself.

**Not changed:** counts and dukes who lost land keep their claims, and the truce doesn't bind them. That is a real danger and
Daniel's to keep or remove.

## 3. Soldiers

A landed Kehillah gets **what any count or duke gets**:

- Remove the four penalties on levies, men-at-arms and knights.
- Restore the base game's rank bonuses and men-at-arms upkeep. Both were switched off when the file was copied from the landless
  government. His community makes him a duke by rank, so he gets a duke's whole set: domain limit +2, knights +2, vassal limit +20,
  one tax slot, mercenaries 10% dearer, hostile schemes a little less secret, and prestige from titles.
- The marshal may **Increase Control in County**. A conquered county starts near 30 control, which holds back its levies and taxes.
  His other two army tasks stay hidden, because a quarterly check moves marshals off one of them.
- A leader who returns to a landless community dismisses his regiments, and his marshal leaves that task at the next quarterly check.
  The landless government charges no upkeep, so he would otherwise keep an army for nothing. A founder, or a new leader who never
  held land, keeps the men he brought, as before this work.
- The game-start clean-up of regiments covers only landless communities.
- **A leader who is a vassal owes his liege taxes and levies (mine)**, by the ordinary feudal contract, which he can renegotiate. Until
  now he owed nothing. This holds for the Nasi too, if his seat lies in another's realm.
- The government's description and tooltip no longer say that he holds his land of a liege.

The Nasi and leaders granted a county use this government too, so all of this reaches them. The header of the government file tells
the next session to keep it in step with the landless one. It must list these differences, or someone will undo them.

## 4. One purse

**A landed leader keeps one purse: gold (mine).** The game already works that way, soldiers are paid in gold, and the bigger spec
wants the chest to become the count's gold. While he holds land, the 95/5 split between chest and salary rests.

I rejected giving him a chest as well. Most of his income would then go into a purse that a vassal can't withdraw gold from at all,
and that AI counts and dukes never withdraw from.

- **Contracts and the lord's requests** pay, charge and test the chest only. So a landed leader's pay would vanish, and some work
  would never be offered to him. They use the chest-or-gold form instead, which is the same thing for a landless community.
- **When the community is landless again, the chest returns (mine):** the sum that was in it when its leader took land, as far as the
  leader's gold still covers it. The sum is kept on the community's title, so it survives his death. It is written down just before the
  land passes, because afterwards the chest is already gold. If he leaves the community alive (stepping down, a ban, conversion, a
  refused arrest), that cancels it, because he then keeps his gold.
- **The community's budget** is set again when the chest returns. The budget laws need a chest and fall away without one.

**Not changed:** the Exilarch's dues from a landed leader lose their share of income and keep only the fixed sum.

## 5. The war for Jerusalem

1. **Recover Holy Site** opens to landed Kehillot. Only the landless government is barred.
2. **A claimant on his mission can declare it on Jerusalem's ruler from any distance** at which the game allows war at all. Everyone
   else who has this war still needs a neighbouring county, by land or water, as now. A computer claimant looks beyond his neighbours
   only while on such a mission, and only up to the war's own distance limit, so one in Europe won't think of it.
   - Any war needs its target within diplomatic range, and from the Rhine Jerusalem is close to the edge of it. So the claimant's range
     is doubled while his mission lasts.
   - The base game's own limits stay. He must be independent, or have only lieges of his faith. Below a king's rank he needs the first
     level of devotion, and he pays the piety. A messianic rising doesn't give him that devotion, so its winner may have to earn it.
3. **The promise is kept the day after he himself gains the county of Jerusalem**, by whatever road, not at the end of the three
   years. Today he could win the city in the first year, lose it in the third, and be told he had failed. The three-year reckoning
   stays as it is, and covers a vassal who holds the city for him.
4. The reckoning's second choice depends on two conditions inside one `NOT`. Write "not both" so that it can't mean "neither".
5. Two lines in the same files give a fading opinion a duration, which the game rejects when it loads. Remove the durations.

The war's file says it is generated, but its script no longer reproduces it: running it would change 371 lines and break a test. **The
file is now kept by hand,** and the script stops with that message.

**Not changed:** the three years, and what happens when they end in the middle of that war. Both belong to question 7 of the bigger
spec. One county against the ruler of Jerusalem is usually a lost war. That is the design ("usually ends badly").

## 6. The hand-over at victory

- An ally **keeps his own Jewish town**, also when it lies inside the duchy that was the prize. An ally whose town isn't Jewish gains
  nothing, as now, and the call to arms tells him so.
- The library follows its community as it does after a peaceful grant: to the county's temple if a Jewish priest or rabbi holds it,
  otherwise it stays in the Quarter.
- A check runs the next day for the leader and every ally who gained land, as after a peaceful grant.

## 7. When the last county is lost

- The leader is back on his community's own government **the next day**, with his Quarter and his chest (section 4), not at the next
  yearly check. His budget follows three days later. One notice tells him.
- **A leader without land has no lord,** and holds no empty duchy or kingdom. A vassal who loses his last county stays a vassal in the
  base game, which would leave his community without a host or a charter.
- **Step Down** needs a leader without land. One who is driven out while he holds land (a ban, conversion) keeps that land as an
  ordinary lord, and the community chooses its next leader.
- **If the community itself ends** while he holds land, by an edict of expulsion or by collapse, he keeps the land too. The texts say
  so, and the favor of another ruler, which finds a wanderer a new town, isn't offered to him.
- **A Kohen Gadol who heads the faith and leads a community** is a special danger. The game puts a landless head of faith on its
  church government, and for the Nasi that ended a player's game (live, 2026-12-24). The Nasi's office now ends just before his
  county goes. The Kohen Gadol's must do the same **when no county will be left to him**. A second check stands behind it, for several
  counties lost at once: when the game moves him off the landed government, the headship ends before the government is repaired.

## 8. The High Priesthood

**Correction.** The code, the tooltip and my spec say that a Kohen Gadol who heads the faith is followed only by a Kohen. That isn't
so: the election they rely on never runs for a Jewish faith. His ordinary heir inherits, and if he isn't a Kohen the office ends.

1. **Every restored High Priesthood passes to a Kohen**, whether it heads the faith or not, by the law the Samaritans already use:
   grown sons, then grown brothers and grandsons, then other kin, then Kohanim on his council or among the clergy of the whole faith,
   the oldest and most learned first. A son who is still a child comes after a grown brother.
   - **The base game overwrites that law** whenever a rite changes, because a ruling head's title gets a law of its own. So ours is
     put back a day after any change to a rite, a day after the office changes hands, and yearly.
   - A priest-king who leads a community keeps the community as his first title.
   - A player who holds the office alone is its only elector, and the game never votes for him. So if it falls to a man who may not hold
     it, it passes the next day to the best Kohen of the late priest's family, or else of his court.
   - Crown and office can part. The office goes to the best Kohen by the priestly law, and a player goes on as the heir to his land.
2. **First, a guard:** that election must not choose anyone with a home of his own to lose (a Quarter, a camp or an estate), because
   the game puts a landless head of faith on its church government. Sons and other men at court stay eligible. The Samaritans use the
   same election, so this protects their communities too. Where the clergy are priests who hold their own churches, it also passes over
   men with land. Everywhere it passes over a man with land whose lord ranks below a king: the office would make him his lord's equal
   and take his land out of the realm. The holder's own heir is excepted, because he takes his lord's place at the same moment. The
   candidates' tooltip says all this.
3. An AI High Priest with no Kohen in reach gets one at his court, as the Samaritan one does. For the Kohen Gadol: never a player,
   nobody who holds a county, and nobody who leads a community, whose chaplain must be a rabbi. The check runs the day after the office changes hands, and yearly. Until now a new High Priest could die
   heirless before New Year.
4. **If the office headed the faith and ends for any reason, Rabbinic Judaism goes back to having no head.** Today that step is skipped
   if the title was already gone. If it served under another head, or a Sanhedrin sits by then, that head stays. Every player of the
   faith is told.
5. A Kohen who takes the office himself needs a duke's rank, and a lord above it or none, and the requirements say so. The office is a
   duchy, and the base game has the same rule.
   - **A priest-king heads the faith with lay clergy**, as the Nasi does. With priests for clergy the game would put him on its church
     government and take his Quarter.
   - When the office passes to a man without land who heads the faith, the clergy become priests again and he goes on the church's
     government. Under a Nasi neither happens, because then the Nasi heads the faith.
6. **The restoration runs from a hidden event**, as the Sanhedrin's does. A decision's window evaluates its effects constantly, and the
   Sanhedrin's wrote 1,500 errors a second that way.
7. **The base game's decision is left alone.** Rabbinic Jews never see it while their faith has no head, which item 4 restores. For
   Karaites, Kabarites and Beta Israel it is the only way to a head, and for Malabar Jews the usual one. Two other base-game decisions
   need that head. This departs from section 7.1 of the bigger spec, which wanted it gone.
8. **The restorer's rite stays in the Rabbinic faith.** The base game counts the authority of Kohanim as so far from the authority of
   sages that adopting it splits the rite off as a faith of its own. In this mod it carries no distance. The rest of that doctrine is
   the base game's, unchanged.

**For Daniel:** a king who seats a courtier as Kohen Gadol gives him Nablus, because it is the only temple in the county of
Jerusalem. That is the Samaritans' town. Left as it is. When he dies the temple stays with the church, and the next High Priest holds
the office alone, as the Samaritan one does.

## 9. What only the game could settle

| Doubt | What the game showed | Repair |
|---|---|---|
| Computer leaders start hopeless wars or go into debt | Neither, in ten years with four of them. Three kept land, Quarter and government. The fourth lost Jerusalem to a Fatimid neighbour in an ordinary war, and everything in sections 7 and 8.4 followed by itself | None |
| Community and land might part at a death if he endorsed an outsider | The endorsed man took both. The title screen named someone else for the county until the death | None |
| A won duchy puts him over his domain limit | A courtier given a county becomes his vassal, on feudal government | None |
| Nothing says what a vassal leader owes his liege | He owed nothing. The liege's list showed a red cross, and a raw text key as its heading | He has the contract any count or duke has (section 3) |
| His successor had no heir a player could go on with | An heir appears within three weeks, for a leader and for a High Priest | None |
| A granted leader's heir might lose his Quarter | He keeps it | None |
| The base game may overwrite the Nasi's election law too | It holds when a rite changes | None |
| A leader driven out while he holds land | He kept a government that needs a community | He keeps his land as an ordinary lord. Arrest and exile by the host now apply only to a leader without land, and the notice of a conversion fits him |
| A computer leader who takes a county by conquest or inheritance | The game moves him to its feudal government before the mod's check runs, and his Quarter is gone | The check now also asks who his first title says he is |

## 10. Known, and not repaired here

- Several screens and values treat a landed leader as his own lord: his mood toward himself, danger, pressure, and "A Charter for My
  Jews". The Quarter's Households, Library and Yeshiva tabs hide from him. Stage 1 replaces this.
- If the leader dies during a rising, the war simply ends. There is no cooldown, and his allies keep a mark that weakens their next
  muster.
- He pays the king tribute during the war against him.
- A duchy rising takes every county of that duchy from the king's realm. If those are all a player owns, whether king, duke or count,
  his game may end.
- If the king dies and his lands are split, a prize that went to another heir doesn't pass.
- A community in Jerusalem's own county, or one that a rising turns into subjects of a Jewish leader, has not been tried.
- A leader who rose against a king and later lost his land gets his old charter terms back.
- Tooltips of contracts still speak of the treasury where a landed leader is paid in gold.
- A man without land who inherits some, and an elected Nasi, have no note of what was in the chest. It doesn't come back if they lose
  the land.
- **A leader whose first title is a crown** has no pillars there, so events and contracts that read them find nothing. Stage 1 must
  settle which title the community lives on.
- A priest-king who later falls below a duke's rank keeps the office.
- When the head of the faith or its clergy changes, some rites split off for a moment and are brought back. Only its founder would
  see the base game's notice. The Sanhedrin already did this.
- The base game tells a leader who gains land that his laws of autonomous vassals and guaranteed protection were removed.
- If a community has nobody who could follow its leader, its host counts as the heir.

## 11. Building and proof

**Order.** The charter's end and the truce come before soldiers, because the charter itself forbids regiments. The ally's town and the
truce land together. The guard in the priestly election and the headship check come before the priestly law.

**Proof.** Each repair is played, not only read. **A script error in a tooltip counts as a failure**, unless the test script itself
caused it. `error.log` must be shown to be recording after the last check, not only before the first.

| Game | What must be seen |
|---|---|
| **A won county** | The war window's three outcomes read right before the war is ended. Afterwards: not a tributary the next day or two quarters later; king and leader both bound by a truce; levies, regiment limit and knights above zero; a regiment bought in the military window, with its upkeep in gold; the right notice |
| **The king dies mid-war** | The leader still gets the county, and the new king has the truce |
| **A won duchy** | An ally inside it, in a Jewish town, holds that town and has a truce. An ally whose town isn't Jewish stays landless, with neither. The next day's check runs for leader and ally |
| **A messianic rising** | The war for Jerusalem can be declared from Worms on Jerusalem's ruler. Winning it brings the fulfilment the next day |
| **The reckoning** | Without Jerusalem only the reckoning's choice shows, with it only the other |
| **Recover Holy Site for others** | A ruler with the tenet sees a neighbouring holy site, by land and across water, and not a distant one |
| **Money** | A contract's pay arrives as gold for a landed leader and in the chest for a landless one |
| **The last county** | Lost in a war to another ruler. The next day: Kehillah government, Quarter, the chest's old sum or what his gold covers, no regiments, no Game Over |
| **Death of a landed leader** | Land, community, government and Quarter stay together, with and without an endorsed outsider |
| **The Kohen Gadol** | He takes the office while leading a community: government, Quarter and first title unchanged. The priestly law still stands a month later and after a rite changes. He dies, with a son who is no Kohen: a Kohen follows. He loses one county, and in a second run several at once: no Game Over. Under a Nasi, the office ends and the Nasi stays head |
| **The Samaritans** | Their High Priest dies after the guard is in: a Kohen follows, as before |
| **The Nasi and a granted leader** | Still vassals or independent as before, still with their Quarter |
| **An ordinary community** | No charter ends in a year without a change of host. A normal succession |
| **An old save** | A rising won on the unrepaired mod heals within a quarter, without script errors |
| **Ten years watched** | With at least three computer leaders holding land at the start |

## 12. What the review changed

Forty-eight findings: 29 upheld, 16 upheld in part, 3 that only the game can settle. The ones that changed the design:

| First draft | Now |
|---|---|
| After a messianic rising the truce binds only the king, or it would forbid the war for Jerusalem | It binds both. A truce doesn't forbid a war, it makes it dearer, so the exception had no reason |
| Nothing about the king's death | The war goes on against his heir |
| A charter's end could have cut any tribute | Only the mod's own charters |
| An AI leader keeps a count's restraint about war | Removed. No other duke has it, and nobody has seen the harm |
| The base game's High Priesthood decision is overridden with new conditions | Left alone |
| The priestly law is put on the office once | Put back whenever the base game replaces it |
| The election bars leaders of landless communities | It bars anyone with a home to lose. The first wording would also have barred a High Priest's own sons |
| The fulfilment comes from winning the war | From gaining the city by any road |

What the code review and the games changed after the second draft:

| Second draft | Now |
|---|---|
| The priest-king heads the faith as any priest does | With lay clergy, or the game takes his Quarter |
| The office falls to the heir the law names | A player never votes, so it is passed on to a Kohen the next day |
| Nothing about the restorer's rite | It stayed in the faith only after the doctrine's distance was removed |
| The war for Jerusalem needs only the right to declare it | It also needs diplomatic range, which is doubled on a mission |
| The truce is set at victory | After the charter has ended, which wipes truces |
| A landless leader keeps his lord | He has none |
| Computer leaders are caught when they gain a title | Also those the game has already moved to another government |
| Every landless leader's regiments go home | Only those of a leader who held land. The first form would have taken a founder's at New Year |
| The priestly law may choose any Kohen with land under lay clergy | Not one whose lord ranks below a king, unless he is the holder's heir |
| A leader expelled while he holds land is told he takes to the road | He is told that he keeps his land |
