**Status:** SOURCE BUILT 2026-12-27 (Daniel's request), parts A and B. Checked by reading and with a small script (braces, localization keys, names of effects and events). Not checked with xTiger, unit tests not run, not played.

# Messianic movements

Built from [the spec of 2026-12-27](../spec/2026-12-27-messianic-fervor-and-movements.md); its "Revised" section holds. Every number is in `common/script_values/kehillah_messiah_values.txt`. What is kept on whom is listed at the top of `kehillah_messiah_effects.txt`, `kehillah_messiah_movement_effects.txt` and `kehillah_messiah_march_effects.txt` in `common/scripted_effects/`.

## What is built

**Anticipation.** Each of the fifteen regions of communities has a level, shown as calm, stirring, high or feverish. The popular crusade, a Quarter struck by a mob, an expulsion or edict, a burned synagogue, Jerusalem changing hands and a great plague raise it; half of each rise reaches the neighbouring regions; it falls every year. It stands on the faith window beside Fervor, for the player's own region, with the causes in its tooltip. The mod already replaced that window, so this is a few lines in our copy.

**A claimant.** Once a year each region that is not calm may see one arise: a real grown Jewish man of the region, not a player, more likely if zealous, ambitious, learned or holding Messianic Hope. One movement runs in a region at a time, and it rests for fifteen years after one.

**The call** (`kehillah_messiah.0010` and on). Community leaders support him, wait, or hold others back. Supporters give gold, men, shelter or their own voice. Zealous households may leave a community that does not follow. The lord of one that does is asked to tolerate, forbid or seize, and his answer goes into his Record.

**Holding others back.** The decision *Warn a Community* opens a letter to one of up to three real leaders (`.0030`). It costs the opinion of the zealous and of his followers. A community that listens is spared. There is no reward.

**The ban.** *Pronounce a Cherem* now takes a claimant at any level of Cherem, and from any head: the head of the faith, the Nasi or the head of a rite. Nobody else could ever use it. Some supporters in the rites that respect the head leave; the others are angry.

**The trials**: the learned, the rulers, the road. Every player who supports him, not only the leading one, gets an event before each. A truly pious man has a small hidden weight in his favour, which no tooltip shows.

**The end.** Exposed, seized, fled, converted, dead, renounced or beaten; or he reaches the Land and settles there. Supporting communities lose Stability and their lord's goodwill. What may remain: settlers in the Land, a lament by a real scholar, a remnant in one county, and one of three lasting lessons for a leader: two for one who followed him, one for a leader who wrote letters of warning. Who only waited, or said he would warn and never wrote, gets nothing.

**Messianic Hope.** While Anticipation is high, computer leaders take it up, and a rite may be asked to hold it by the usual way rites change. For some years after a failure it is given up. A player's tenets are never changed.

**The war for Jerusalem.** A man who passes every trial stands before the city. He decides if a player, else by his character and by how many communities pledged men. **He always leads the war himself.** Who leads a community or a camp fights as he is. A man who rules nothing becomes a landless adventurer at the march, the base game's way: a camp before Jerusalem, his title "Followers of [his name]". Not when the movement begins: the trials and their endings (hidden by a supporter, seized, banned, fled, brought to another faith) are for a man who lives in a community and rules nothing. His camp breaks up if the war is lost, invalidated, or he dies; if he wins, it ends when he is given the city. The player who has given most is asked to come (`.0101`): he joins the war as an attacker, as a community joins a rising, with the men he pledged as an army of his own; or he stays at home; or he keeps his men out of it, and without any pledged men there is no war. The pledged men are spawned in Jerusalem's province, because the computer does not move a scripted army. The host is 300 people, 250 for each community that supports him, 300 for each gift of men and 8 for each point of Anticipation, with some men-at-arms, the same for a wanderer as for a community leader. If no community has pledged men, there is no war and they settle. Holding the city for two months wins, and so does war score. The prize is Jerusalem and the counties of Palestine in the defender's realm.

**The Messiah.** He gains a lifelong mark, a nickname and a mark on his house; all Anticipation ends; Fervor rises greatly and every rite is asked to hold Messianic Hope. `.0110` then asks who leads the faith: he, the Nasi if a Sanhedrin sits, the High Priest if one sits, or nobody new. It uses the calls of `kehillah_faith_headship_effects.txt`. If the Messiah's title later has no holder of the faith, the same calls put back what was before.

## How often

About a dozen movements in 1066 to 1266. A simulation of the regions with the values in the script (yearly chances 3, 8 and 15 percent at stirring, high and feverish; decay 5; rest 15 years) gave a mean of 10 to 14 in 200 years over 400 runs, 6 to 18 in most of them. Over those years about 180 region-years are stirring, 45 high and 20 feverish: 180 x 0.03 + 45 x 0.08 + 20 x 0.15 = 12. The rates of mobs, expulsions and wars were guesses, so an observer run must confirm it.

## What replaced the old mission

- *Undertake a Messianic Mission* is now *Say That I Am the Messiah*: the player begins a movement as its claimant. The computer no longer takes it.
- *Messianic Herald* is now *Name the Messiah*: another man begins it.
- Removed: the appeal interaction, `kehillah_revival.0001` and `.0002`.
- Kept: the claimant's and disillusion modifiers, the sermon bonus, the *Recover Holy Site* rule, and `kehillah_revival.0005`, which ends a mission begun in an older save.
- A rising proclaimed messianic begins a movement, and its defeat ends it.

## Left out, and choices that are not Daniel's

- One movement answers a community at a time: a leader who has answered one is not called by another.
- The movements table on the community window is not built; the faith window names the claimant.
- A won war: his host charter ends, and he leaves the realm of the man he beat. If he is a third ruler's vassal, his new counties are in that realm, as with a won rising. A Jew who holds a county of Palestine keeps it, under the defender. A wanderer is put on feudal government before his camp goes.
- The headship ends before its holder loses his last county, and at the yearly check if he has no land. A player who leads no community then becomes a wanderer by the base game's own event (`ep3_laamps.0002`), whatever took his land. That event refuses a man who holds any title, so a landless title of ours ended the game (live, 2026-12-27). A landed player who is High Priest, whose Sanhedrin has a title of its own, or who has a seat in the Sanhedrin gives that up in the same way (`kehillah_last_land_effects.txt`). The Gaonate and the Exilarchate are held by community leaders, who go on with their community.
- The cost of the ban is the anger of followers, nothing more.

## What must be seen in the game

1. The living claimant: his mark and the name "the Redeemer" (if he had no other), his name and place in the tooltip beside Fervor, and his name on the war and on the host. The faith window: the line beside Fervor, its tooltip, and the window for a faith that is not Jewish.
2. The call (`.0010`, `.0011`): length of the text against the portraits, and at most four answers.
3. The chance tooltips of the trials and of the letter (`.0030`, `.0050`, `.0061` to `.0063`).
4. A failed movement: Stability, the lord's opinion, a spared community, and the closing event for each side.
5. The war: that it is declared by a man without land, that the army stands at Jerusalem, that the computer besieges, and that holding the city wins.
6. After a won war: the man's government and primary title, his Quarter if he led a community, and that a player can go on.
7. `.0110` with a Sanhedrin, with a High Priest, and with neither; then his death, and an heir of another faith.
8. An old save with a mission running.
9. An observer run of a hundred years or more for the number of movements.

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
| 40 | the count of all movements by ending |
| 41 to 43 | before Jerusalem; the war is won; it is lost |

`findstr "MESSIAH: BEGUN MESSIAH: ENDED" debug.log` lists every movement of a long run.
