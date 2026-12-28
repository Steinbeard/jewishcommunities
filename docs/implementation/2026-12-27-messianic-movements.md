**Status:** SOURCE BUILT 2026-12-27 (Daniel's request), parts A and B, then legitimacy and the one decision to proclaim. The movements were partly played; legitimacy, the deeds and the decision were not. Checked by reading and with a small script (braces, localization keys, names of effects and events). Not checked with xTiger, unit tests not run, not played.

# Messianic movements

Built from [the spec of 2026-12-27](../spec/2026-12-27-messianic-fervor-and-movements.md); its "Revised" section holds. Every number is in `common/script_values/kehillah_messiah_values.txt`. What is kept on whom is listed at the top of `kehillah_messiah_effects.txt`, `kehillah_messiah_movement_effects.txt` and `kehillah_messiah_march_effects.txt` in `common/scripted_effects/`.

## What is built

**Anticipation.** Each of the fifteen regions of communities has a level, shown as calm, stirring, high or feverish. The popular crusade, a Quarter struck by a mob, an expulsion or edict, a burned synagogue, Jerusalem changing hands and a great plague raise it; half of each rise reaches the neighbouring regions; it falls every year. It stands on the faith window beside Fervor, for the player's own region, with the causes in its tooltip. The mod already replaced that window, so this is a few lines in our copy.

**A claimant.** Once a year each region that is not calm may see one arise: a real grown Jewish man of the region, not a player, who meets the bar: of the House of David and of ordinary ability, or with one exceptional skill (16) and neither sins, crime, cherem nor apostasy against him. Among those, more likely if of the House of David, zealous, ambitious, learned or holding Messianic Hope. If a feverish region has no such man, an unknown preacher is created in one of its communities; he is a courtier there and stays when it is over. One movement runs in a region at a time, and it rests for fifteen years after one.

**The call** (`kehillah_messiah.0010` and on). Community leaders support him, wait, or hold others back. Supporters give gold, men, shelter or their own voice. Zealous households may leave a community that does not follow. The lord of one that does is asked to tolerate, forbid or seize, and his answer goes into his Record.

**Holding others back.** The decision *Warn a Community* opens a letter to one of up to three real leaders (`.0030`). It costs the opinion of the zealous and of his followers. A community that listens is spared. There is no reward.

**The ban.** *Pronounce a Cherem* now takes a claimant at any level of Cherem, and from any head: the head of the faith, the Nasi or the head of a rite. Nobody else could ever use it. Some supporters in the rites that respect the head leave; the others are angry.

**Legitimacy**: doubted, heard, believed, acclaimed. See its own section below.

**The trials**: the learned, the rulers, the road. A trial that goes well raises his Legitimacy; one that goes badly lowers it, and ends the movement only if nothing is left (exposed). At the rulers he may still be held (60 percent, always if a lord hunts him), and he may flee, renounce or convert as before. The road is tried again the next year if it goes badly; the other two are not repeated. Every player who supports him, not only the leading one, gets an event before each. A truly pious man has a small hidden weight in his favour, which no tooltip shows.

**The end.** Exposed, seized, fled, converted, dead, renounced or beaten; or he reaches the Land and settles there. Supporting communities lose Stability and their lord's goodwill. What may remain: settlers in the Land, a lament by a real scholar, a remnant in one county, and one of three lasting lessons for a leader: two for one who followed him, one for a leader who wrote letters of warning. Who only waited, or said he would warn and never wrote, gets nothing.

**Messianic Hope.** While Anticipation is high, computer leaders take it up, and a rite may be asked to hold it by the usual way rites change. For some years after a failure it is given up. A player's tenets are never changed.

**The war for Jerusalem.** A man who comes through the road stands before the city. He may march only if he is believed or acclaimed; else he and his followers settle. He decides if a player, else by his character and by how many communities pledged men. **He always leads the war himself.** Who leads a community or a camp fights as he is. A man who rules nothing becomes a landless adventurer at the march, the base game's way: a camp before Jerusalem, his title "Followers of [his name]". Not when the movement begins: the trials and their endings (hidden by a supporter, seized, banned, fled, brought to another faith) are for a man who lives in a community and rules nothing. His camp breaks up if the war is lost, invalidated, or he dies; if he wins, it ends when he is given the city. The player who has given most is asked to come (`.0101`): he joins the war as an attacker, as a community joins a rising, with the men he pledged as an army of his own; or he stays at home; or he keeps his men out of it, and without any pledged men there is no war. The pledged men are spawned in Jerusalem's province, because the computer does not move a scripted army. The host is 300 people, 250 for each community that supports him, 300 for each gift of men and 8 for each point of Anticipation, with some men-at-arms, the same for a wanderer as for a community leader. An acclaimed man brings a host three tenths larger. If no community has pledged men, there is no war and they settle. Holding the city for two months wins, and so does war score. The prize is Jerusalem and the counties of Palestine in the defender's realm.

**The Messiah.** He gains a lifelong mark, a nickname and a mark on his house; all Anticipation ends; Fervor rises greatly and every rite is asked to hold Messianic Hope. `.0110` then asks who leads the faith: he, the Nasi if a Sanhedrin sits, the High Priest if one sits, or nobody new. It uses the calls of `kehillah_faith_headship_effects.txt`. If the Messiah's title later has no holder of the faith, the same calls put back what was before.

## Legitimacy

One number for each movement (`kms_legit`, 0 to 100, on the region), shown only as a level. The level is a character modifier on the man (`kehillah_ms_doubted_modifier` and so on), the word `Custom('KehillahMsLevel')`, a line in the call, the name beside Fervor, and in every toast that changes it.

- **Start:** 10, or 30 for the House of David (heard begins at 25); more for each exceptional skill, ordination, a book that communities know, devotion, fame, Messianic Hope and four virtues; less for sins, a crime, a cherem and having left the faith. The breakdown is `kehillah_ms_weigh_effect`.
- **Deeds** (`events/kehillah_messiah_deed_events.txt`): once a year, each once in a movement, at most three offered. He reads the prophets before a yeshiva (learning against its head); asks a head of his rite or a great rabbi for a blessing (diplomacy, opinion); gives his fortune to a struck community (certain, costs gold); fasts (health, age); stands before a hostile lord (diplomacy or intrigue, or prison). A player claimant chooses. A player who gave the most is asked instead, and may help with gold or his voice. A player is never the sage or the lord.
- **It changes:** computer leaders' answers and pledges of men, the host, whether a head bans him and what the ban costs that head, how fast Anticipation rises, whether he may march, and who the computer asks to lead the faith after a victory (a player who refuses an acclaimed man loses prestige).
- **An honourable end** at heard or above (renounced, or settled in the Land) leaves a lasting good mark instead of disillusion.

**For other features:** a living claimant is `kehillah_ms_claimant_trigger = yes` (character); his level is `kehillah_ms_at_least_trigger = { LEVEL = heard }` (or believed, acclaimed; none of them: doubted); a leader's stand is `kehillah_ms_answered_with_trigger = { ANSWER = support }` (or wait, hold), and it is toward this man if the leader's `primary_title.var:kms_in` is the man's `var:kehillah_ms_region`.

## Reach: which rulers hear of him

`kehillah_messiah_reach_effects.txt`, `events/kehillah_messiah_ruler_events.txt`. Reckoned by `kehillah_ms_reach_value` when something happens and once a year, kept as `kms_reach`; it never falls. Its numbers are at the end of the values file.

| Step | When | Who hears |
|---|---|---|
| 1, his region | the start | the lord of each community that supports him is asked (`kehillah_messiah.0040`) |
| 2, far beyond | believed, and 3 communities support him (2 if Anticipation is high) | each independent ruler, and each player, with a community of the region under him, and the lord of the place where he is, are asked (`.0001`); whoever answered at step 1 gets a message if a player |
| 3, the world | acclaimed with 6 communities (5 if feverish), or he stands before Jerusalem | the top liege over Jerusalem is asked (`.0011`), relevant heads of Christian and Muslim faiths are asked (`.0021`), every player gets a message |

- `.0001`: let it be (Record better); forbid it (Record worse, danger for his followers there, fewer join, a harder rulers' trial); seize him if he is here and has not set out (he faces this ruler next); let his people pass (only for one who is at war with, a rival of or hostile to the lord of Jerusalem: a larger host and an easier road, and that lord resents it).
- `.0011`: make ready (gold; defence, garrison and levies for four years); offer terms (diplomacy: a smaller host, or more people believe him); protect his Jews (Record, less danger); expel the communities that follow him (the usual edict and appeal); or do nothing, if he has no communities. None of them prevents the war.
- `.0021`: speak for the Jews, preach against them, or say nothing.
- He now marches at the earliest 45 days after the lord of Jerusalem was warned (`kehillah_ms_rulers.0015`).
- Players who were asked hear how it ended in one message; at step 3 every player does. A community leader who answered has the closing event instead.
- The holder of Jerusalem below a top liege is not asked, since the war is not with him. If he is a player he gets the message.
- The call itself still goes only to the region and its neighbours.

## The decisions

*Proclaim the Messiah* is the only one to begin a movement (`kehillah_messianic_mission_decision`, the old key; the old herald key is never shown, but its wait counts). On the list only while Anticipation in the region is not calm; it can be taken at high or feverish, by an adult community leader or landed Jew at devotion level 2, for some piety. `.0002` then asks who it is: I (a man of devotion level 4, for much more piety), one of up to two men who meet the bar, or nobody now (half the piety comes back). Messianic Hope is not needed. A woman may name a man. *Warn a Community* shows only while a movement has reached one's own community.

## The war's leader

He is kept on the region (`kms_war_leader`), and the yearly check asks him whether his war still runs. Never look for a claimant or war leader in `any_ruler` or `every_ruler`: a man without land is not in those lists (played, 2026-12-27; his war was ended as lost while he was winning it).

## How often

**Retuned 2026-12-27 after the first long run:** the chances and the estimate below are the old ones; see [the balance note](2026-12-27-balance-after-the-first-long-run.md).

*Since legitimacy:* the bar to arise removes few movements, because a feverish region finds a preacher. The chance of each year is unchanged, so the count below should hold. About one movement in six, instead of one in sixteen, should now reach the Land, and fewer of those march. These are estimates by hand; an observer run must confirm them. To change the number of movements, turn the yearly chances (`kehillah_ms_rise_*`).


About a dozen movements in 1066 to 1266. A simulation of the regions with the values in the script (yearly chances 3, 8 and 15 percent at stirring, high and feverish; decay 5; rest 15 years) gave a mean of 10 to 14 in 200 years over 400 runs, 6 to 18 in most of them. Over those years about 180 region-years are stirring, 45 high and 20 feverish: 180 x 0.03 + 45 x 0.08 + 20 x 0.15 = 12. The rates of mobs, expulsions and wars were guesses, so an observer run must confirm it.

## What replaced the old mission

- *Undertake a Messianic Mission* and *Messianic Herald* are now one decision, *Proclaim the Messiah*. The computer does not take it.
- Removed: the appeal interaction, `kehillah_revival.0001` and `.0002`.
- Kept: the claimant's and disillusion modifiers, the sermon bonus, the *Recover Holy Site* rule, and `kehillah_revival.0005`, which ends a mission begun in an older save.
- A rising proclaimed messianic begins a movement, and its defeat ends it.

## Left out, and choices that are not Daniel's

- One movement answers a community at a time: a leader who has answered one is not called by another.
- The movements table on the community window is not built; the faith window names the claimant.
- A won war: his host charter ends, and he leaves the realm of the man he beat. If he is a third ruler's vassal, his new counties are in that realm, as with a won rising. A Jew who holds a county of Palestine keeps it, under the defender. A wanderer is put on feudal government before his camp goes.
- The headship ends before its holder loses his last county, and at the yearly check if he has no land. A player who leads no community then becomes a wanderer by the base game's own event (`ep3_laamps.0002`), whatever took his land. That event refuses a man who holds any title, so a landless title of ours ended the game (live, 2026-12-27). A landed player who is High Priest, whose Sanhedrin has a title of its own, or who has a seat in the Sanhedrin gives that up in the same way (`kehillah_last_land_effects.txt`). The Gaonate and the Exilarchate are held by community leaders, who go on with their community.
- The cost of the ban is the anger of followers, and piety and prestige of the head if the man is believed.

## What must be seen in the game

1. The living claimant: his mark and the name "the Redeemer" (if he had no other), his name and place in the tooltip beside Fervor, and his name on the war and on the host. The faith window: the line beside Fervor, its tooltip, and the window for a faith that is not Jewish.
2. The call (`.0010`, `.0011`): length of the text against the portraits, and at most four answers.
3. The chance tooltips of the trials and of the letter (`.0030`, `.0050`, `.0061` to `.0063`).
4. A failed movement: Stability, the lord's opinion, a spared community, and the closing event for each side.
5. The war: that it is declared by a man without land, that the army stands at Jerusalem, that the computer besieges, and that holding the city wins.
6. After a won war: the man's government and primary title, his Quarter if he led a community, and that a player can go on.
7. `.0110` with a Sanhedrin, with a High Priest, and with neither; then his death, and an heir of another faith.
8. An old save with a mission running.
9. Legitimacy: the mark and its icon at each level (50 to 53), the toasts, the deed choice (55, 56) with four portraits, each deed's chance tooltip, and *Proclaim the Messiah* with its breakdown.
10. Rulers: 61 and 63 as a Christian and as a Muslim ruler; 62 and 64 as the lord of Jerusalem; 65 as the Pope; then an ending (31 to 38) and its message.
11. An observer run of a hundred years or more for the number of movements.

## Console events

`event kehillah_messiah_debug.<n>`; the list is at the top of `events/kehillah_messiah_debug_events.txt`.

| n | |
|---|---|
| 1 to 7 | report the levels; set this region calm, stirring, high, feverish; a mob's shock; a year passes |
| 8, 9 | a claimant arises here; this character is the claimant |
| 10, 11 | where the movement stands; the call comes to me |
| 12 to 14, 15 to 17 | my community, or all others that answered: supports, waits, holds back |
| 18 | my lord hears of it |
| 21 to 23, 24, 25 | trial 1, 2 or 3 comes next; it is passed, failed |
| 26 | a year of letters, waverers and bans |
| 31 to 38 | each ending |
| 44 | a computer's man who rules nothing marches now, as an adventurer |
| 45 | this character, wanderer or community leader, stands before Jerusalem as claimant |
| 46 | my community has given everything, and the claimant asks me to come |
| 50 to 53 | he is doubted, heard, believed, acclaimed |
| 54 | an unknown preacher arises here |
| 55, 56 | I choose a deed as claimant; the claimant asks me, his supporter, which deed |
| 57 | what counts for and against the character named (or me), in `debug.log` |
| 60 to 62 | he is spoken of here, far beyond, everywhere |
| 63 | I am asked as a ruler of any faith |
| 64, 65 | I am asked as the lord of Jerusalem, as the head of a faith (I must be that person) |
| 66 | who was asked, in `debug.log` |
| 40 | the count of all movements by ending |
| 41 to 43 | before Jerusalem; the war is won; it is lost |

`findstr "MESSIAH: BEGUN MESSIAH: ENDED" debug.log` lists every movement of a long run.
