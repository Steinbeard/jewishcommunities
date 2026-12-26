# Let's-play run for the wiki, 25 and 26 December 2026

**Status: finished (2026-12-26). Records the campaigns played for the player wiki's "Let's play" pages, the faults they found, and what was fixed. Supersedes nothing. The wiki pages cite this note as their source. The section "Where the run stands" is the summary; the questions in it wait for Daniel.**

Daniel asked for let's-play guides made by really playing: Joseph ibn Naghrilla at Granada, Rashi at Troyes, David ben Hezekiah's road to the Exilarchate, and a non-Jewish ruler with Jewish communities. This note says how the campaigns were played, what each one covered, and every fault met on the way.

## Where the run stands

Written on 26 December 2026, when the last campaign was published.

**The pages.** Seven pages in the wiki's "Let's play" section, with 441 pictures, each from a game played by hand:

| Page | What was played |
|---|---|
| `play-granada.html` | Yosef ha-Nagid, 1066 to 1068: the danger turned aside. |
| `play-granada-struck.html` | The same start: the Quarter struck, and the recovery. |
| `play-host.html` | Emir Badis of Granada, a ruler who protects. |
| `play-king.html` | King Louis VII of France, 1178 to 1188, a ruler who restricts and expels. |
| `play-exile.html` | Rav Yahya of Lunel under that king's ban of 1184, in two takes from one save: staying (a ransom, and the ban repealed after eight days) and leaving (the road, and a community founded at Savona). |
| `play-rashi.html` | Rashi at Troyes, 1066 to 1110: study, the Bet Din, the yeshiva, the commentaries on the Torah and the Talmud, 1096, his death in 1109 and a year as his successor. |
| `play-exilarch.html` | David ben Hezekiah, 1066 to 1091: the road to Baghdad, the Exilarchate, two lost wars for Tiberias, and a community founded there. |

After each campaign the guide pages were corrected from the player's notes, each point checked against the script first. Where the script and the note differ, the guide follows the script, and the section's list of corrections says so.

**The repairs.** Fifteen commits, each listed in its campaign's section with what was seen working afterwards: `fead5a62`, `7b5a2709`, `7d5cd6ca`, `3de448a8`, `44b9eb6b`, `3bce6d2c`, `0a76040e`, `6daadd0d`, `5f97d360`, `a09bc3c9`, `65aac633`, `60d85e54`, `81c7e32e`, `7de1e92c`, `ef443e02`. Three faults had stopped a campaign: pressing a claim to a community's seat ended the game, and a claimed seat arrived without its residents and chest, and then without its officers. Five filled error.log: the visit tooltips, "What Shall I Study Next?", the synod's question, the letter that asks a man to stand, and the Learn Torah row of a wanderer with no library. Two of these repairs (`60d85e54`, `81c7e32e`) passed xTiger and have not been seen in a game, because no synod and no such letter came afterwards. xTiger stands at 6,999 reports, as before the run. The unit tests, run in a scratch copy at the end, have their 31 old failures and no new one; one had appeared on the way, because `fead5a62` repaired two sentences in a text file that a generator writes, and `c064b475` put the same sentences into the generator.

**Not played.** A war for land in Israel that is won, landed rule, the messianic mission, the Sanhedrin; a rising (Raise the Banner needs a county that has turned Jewish, which asks for Legendary Prosperity, the fourth synagogue and five households, and then comes with a chance of one to three in a hundred each year: no campaign of this length could reach it); a change of ruler over a community from the ruler's side; a head of the Jews (the office needs Jews Favored); waiting out the year of an edict, and hiding from one; the death of a founder at Tiberias. Two tests from the save `exilarch-1091-settled` were left untried: what becomes of Tiberias if Damascus calls David to its seat, and whether the game goes on when he dies.

**Questions for Daniel.** None of these was changed, because each is a matter of design or of text that is his. The numbers are the journals' fault numbers; the sections below give the detail.

- *The Exilarchate.* It lapses when its holder steps down, and one man came to lead two communities at once, Baghdad and Granada (David, chapter 2, and 75 in chapter 3). A loan made from the chest was repaid into the old leader's purse (David, chapter 2).
- *A leader and the chest.* A leader cannot put his own gold into the chest (David, chapter 1), and cannot answer a decree from it (Rashi, 129, 139, 141).
- *Old age and death.* An Incapable leader presides over the Bet Din and a synod (145). Nothing marks the death of the leader one plays (150, 151). "Its author has died" stays on a book's card in the Ledger as a missing condition a year after his death (152).
- *Founding.* The day of a founding shows "No heir" and "Daughter is Losing ..." and has no window of its own; the decision does not say what comes along and what is lost (David, 69, 70). The founder stays a candidate at another seat (74). Boards write to a wanderer too often, and praise a soldier's learning (68).
- *War.* A community leader has no road to a war for the Land. A wanderer at war can ask a community for nothing.
- *Books.* A ban falls on the player's own book without a notice. An approbation ignores the book's quality. "A New Sefer" stops the clock each time.
- *The ruler's side.* A king who restricts and bans stays "Well-disposed", and leaders still count "You are good to the Jews" (the king, 15, 25). Realm News has no line for a restriction, a ban, a departure or a destroyed community (12, 26). The crisis window gives the sovereign nothing to press (4). Nothing lists who has answered an edict and how (29). One failed arrest ends his hold on a community that defies him, and a charter is then sealed for it (30, 31). The badge and the petition for the baptized come back word for word (19, 20). A king who cuts charters was shown as "Protective" in the first ruler's game.
- *Calls for help* from other communities lapse without a word.
- *Leaving under an edict* (Lunel). The computer's leaders may leave on the very day of a ban, one of them while at sea (1). No book goes with a community that leaves, yet the new community's record says it "was founded by exiles who carried their books" (23): should a library, or a part of it, travel? A second wife is no longer a wife when the community is dissolved (15). Nothing tells the leader what the crown seized, and an exile gets no word when the ban is repealed (18, 20). A plea is refused and a ransom accepted on the same day (4). A building order can wait for ever without saying what it waits for (3).
- *Names.* Five community titles carry an article of their own (Pumbedita, Kaifeng, Orléans, Rouen, the Rodom traders), so "the [title.GetName]" prints "the The Kehillah of Orléans" (David, 67; the king, 7, 18).
- *Script.* The mod's `is_playable_character` override is true for a Kehillah's courtiers. `common/script_values/kehillah_motion_values.txt` is not folded, so `kehillah_open_book.py --check` reports a drift; the file belongs to another session's work.

**To go on from.** The saves are in `D:\ck3-letsplay\profile\save games`: `rashi-1110-ovadya`, `exilarch-1091-settled`, `host2-1188-no-menorah` (and `host2-1184-before-the-ban`, the day before the edict), and the Granada saves. The journals, with every dated entry and all fault lists, are in `D:\ck3-letsplay\journal`. The memory note `lets-play-rig` says how to start the rig again.

## How the campaigns were played

- **A frozen copy of the mod.** The game read a `git archive` of one commit, kept outside the checkout (`D:\ck3-letsplay\mod`), so that other sessions' edits could not change a campaign in progress. Chapter 1 of Granada used commit `0c263d54`; chapter 2 and the host campaign used `fead5a62`.
- **Its own user folder, no debug mode.** The game was started with `-userdir` pointing at a separate folder and without `-debug_mode`. There was no console, so nothing could be forced, and the pictures show the game as a player sees it. The window was 1920 by 1080 at interface scale 1.0.
- **One player at a time.** An Opus agent played each chapter with mouse and keyboard through a small script (`lp.py`: click, key, screenshot, and "let the clock run until something appears"). It kept a journal with dated entries, a picture list with captions, a fault list and a list of corrections for the wiki.
- **Rules of play.** No console commands. No reloading a save to get a better result. Saves were made at chapter ends and at turning points only.
- **Pictures.** The player kept full-size captures. The ones chosen for a page were copied to `docs/images/play-<campaign>-*.jpg`, at most 1440 pixels wide.

The journals and all kept pictures stay outside the repository (`D:\ck3-letsplay\journal` and `shots`). The memory note `lets-play-rig` describes the setup for a later session.

## Granada, chapter 1: the careful Nagid

Wiki page: `docs/wiki/pages/play-granada.html`.

- **Played:** 15 September 1066 to 25 January 1068, in 50 minutes of real time. Saves `granada-1066-start`, `granada-1066-spared`, `granada-1067-spring`, `granada-1068-watch`. 73 pictures kept, 38 used.
- **Outcome:** the crisis "The Vizier's Enemies" began on 15 October 1066 with the poem of Abu Ishaq. It ended on 5 November with the Spared track full and no attack. The ruler's answer renewed protection and improved one charter term.
- **Systems seen working from start to end without the console:** the charter letter; the first Granada event; leadership style; council tasks; a building order; the emir's tax contract with all its stages and its end ("What Is Owed"); an appeal from another community (León) through to the thanks; the crisis window with all three tasks, the vizier's own household answers, a follower event and the Spared ending; After the Danger; the ruler's judgment and the charter revision; the crisis chronicle; a Bet Din sitting of three cases with a guest judge; the Community Economy and newcomers; the community trade route; a host's death with the charter and the Nagid's office carried to the heir; a loan to a lord with the Debtor Roll; an emissary from Jerusalem; several daily-life events.
- **Nothing stopped play.** No crash, no script error from the mod in `error.log` during play.

### Faults found in chapter 1

Fixed on 25 December (commit `fead5a62`):

| Fault | Fix |
|---|---|
| The contract "News of Another Lord" showed the raw key `task_contract_reward_effect_kehillah_ct_told_on_desc` under Potential Failures. | The key now exists (empty, like its neighbour; the effect's own first line is the heading). |
| "An Account of What Befell Us" began a sentence with a small letter: "the ruler forbade the recitations". | `kehillah_summary_emir_ban` capitalizes the name. |
| The Gatekeeper's description said he closes the gates "on Christian feast days", also in Granada. | Now "when there is trouble in the town". |
| "Chaviva has come from Kehillah of Jaén." | "from the Kehillah of ..." in both arrival texts. |
| Qasmuna, the emir's seneschal, belonged to vanilla's own Samuel ha-Nagid family, beside a dead second Yosef. The mod already retires vanilla's copies of Joseph, his wife and his son at game start, but had left her. | At game start she becomes the daughter of the mod's Samuel and joins his house (`kehillah_granada_duplicate_on_actions.txt`). Seen in a new game on 25 December: she is Qasmuna bat Samuel of House ibn Naghrilla, and Joseph's Family tab lists her as his half sister. |

Open, for Daniel or a later session:

- **A dead option.** In "A Place in the Quarter" the first option ("Chaviva can be our Communal Banker") had no tooltip and could not be chosen. A resident had taken that post while the letter was open ("Let residents fill vacant posts" was on). Deferring the letter and opening it again gave a correct list.
- **A family that did not come.** The same letter said that Chaviva's husband Adam would come too. He stayed in Jaén, where he sits on the council, and could not be invited. The letter also said there was no work for the family there.
- **"Living under" was empty** on the Domain tab nineteen days after the host died. It was right again two months later.
- **The vizierate ends in silence.** After the succession there was a notice "Named Physician" and none that Joseph was no longer vizier.
- **One-sided choice.** In "What Is Owed", when the lord is short of gold, "The fee we agreed on" gives his last gold, opinion and the favor. "Keep the silver" gives only the favor.
- **After the Danger.** "Send gifts to the emir" shows only the cost in its tooltip. The Purim option says "a day each year" and its tooltip says it is kept twice. The emir's portrait stands in the synagogue's upper room. "Calling on Authority" tells the vizier that "ours is one petition among many".
- **Too many closing events.** The Crowd Disperses, For the Moment Peace, The Streets Are Quiet Again and A Seal from the Court came within a week and say nearly the same, two of them on one day.
- **Christian wording under a Muslim host.** The Danger tooltip and the Community Safety tab list "friars in the synagogue, a trial of the Talmud, the badge, Holy Week" at Granada (`KEHILLAH_DANGER_BD_KINDS`, `kehillah_safety_incident_kinds`). The Quarter Wall's description in 1067 cites Bishop Rüdiger walling the Jews of Speyer in 1084.
- **Suzerain line.** The realm window's header names King Sancho II (the emir's overlord) as suzerain, while the Domain tab says "Living under Emir Badis". A player cannot tell why.
- **Names.** Granada and Garnatah both appear, sometimes in one window. The Bet Din sat with two judges named Isaac, and its texts use first names only ("Isaac and Isaac take their leave"). "A Stranger Before the Sabbath" chose a guest and a host who are both named Yeshayahu.
- **Cut-off buttons.** "Cultivate Good..." in Community Safety and "Host Protect..." in the charter petition window.
- **The Community Chest.** The Gabbai proposed 55% for Military and spoke of Men-at-Arms, for a community with no army.
- **Small things.** Odds that add up to 99. Double spaces before "What do I rest my ruling on?" and "Two of the three judges agreed." A contract's closing event shows an option that a one-star contract can never use. The Danger tooltip says no new crisis begins for a year and still gives a 5% chance of trouble this year. Seven notices arrived on the day Tamim confirmed the Nagid.

### Corrections for the guide pages

From play at Granada. The corrections to `council.html`, `crises.html`, `hosts.html`, `bet-din.html` and `getting-started.html` were checked against the script and applied on 25 December (commit `e6535016`). The two for `interface.html` and `contracts.html` are still open.

- `council.html` says new councillors start on Petition the Host. At Granada the Shtadlan started on Foreign Affairs.
- `interface.html`: the notice "An Appeal Is Waiting for an Answer" was not among the alerts while León's appeal stood unanswered.
- `crises.html`: "Only one task can run at a time, so start early." In play most answers settle at once. Only an answer that takes days fills the task slot, and all three tasks were used on one day. The page could also mention the vizier's own answers at Granada.
- `hosts.html`: the jizya share was 25% at Granada while a Nagid sat at court. Present a Gift is paid from the leader's own gold. When the lord dies, favors he owed die with him, the office at court is given anew, and the charter carries over.
- `bet-din.html`: "The court then hears one case a month." At Granada three cases were heard within a week.
- `community.html` or `getting-started.html`: most next buildings need a post filled first, so set Newcomers to Recruiting early.
- `contracts.html`: a loan at interest lowered the borrower's opinion.

## Granada, chapter 2: the proud vizier

Wiki page: `docs/wiki/pages/play-granada-struck.html`.

Chapter 1 never reached an attack, so the same start was played again in a new game with a stated role: Joseph as the chronicles describe him. Until an armed host stood in Granada he took the proud answer every time (no appeal to the emir, no gift to the mufti, none of the three first tasks). From then on he was played to save the community.

- **Played:** 15 September 1066 to 3 February 1069, in 50 minutes of real time. Saves `granada2-1066-start`, `granada2-1066-host`, `granada2-1067-at-the-gate`, `granada2-1068-rebuilt`, `granada2-1069-restraint`. 70 pictures kept, 39 used.
- **Outcome:** the poem on 15 October; three warning events in November; the Armed host track full on 27 November, six weeks after the poem; a war declared by the agitator and 3,120 men on the map. On 1 December all three second-race tasks succeeded and 135 gold went into Quarter held (69 of 100). The attack began on 31 December 1066, the host stood at the Quarter on 7 January, and the Quarter fell on 20 January, with the attack lowered from Grave to Serious. Joseph was wounded, his brother killed, his wife forced to convert, two buildings wrecked. The ruler renewed protection and sent relief. Recovery ended on 7 February 1067. Two years of rebuilding followed with no second crisis. The community was not expelled.
- **Systems seen working from start to end without the console:** the three warning events of the Granada crisis; the second race with Seek Protection, Defend the Quarter, Parley with the Host and Contribute Gold; the mob as a war with an army; the choice at the gate; the two scenes inside the Quarter; the loss report with names; the ruler's judgment after a struck Quarter; the restored charter term; the appeal to other communities and its closing with a favor owed; Recovery with its tasks; the forced converts' petition (twice, a year apart); the crisis chronicle written from this game's events; rebuilding in the Quarter view; The Survivors, Rebuilding and A Year Since the Attack; an appeal from Jaén answered in turn; a cleric's call for restraint; many daily-life events.
- **Not seen, because it did not happen:** an edict of expulsion, the road, a founding, a succession.
- **Nothing stopped play.**

### Faults found in chapter 2

Fixed on 25 December (the commit "Four faults from the second Granada game, fixed"; xTiger reported nothing new; not yet seen in a game):

| Fault | Fix |
|---|---|
| The emir refuses in silence. When an AI overlord refused the petition for the converts (`kehillah_anusim.0001`), the refusal showed only in the option's tooltip. The player learned the answer by opening his wife's window. | The refusal now sends a toast, "The petition is refused", with the overlord's picture. |
| "A Year Since the Attack" had every community recite Av ha-Rachamim, an Ashkenazi prayer that dates from after 1096. | "Afterwards they say the prayer for those who gave their lives for the Name." |
| "has passed through Kehillah of Granada" in "After the Attack on the Quarter". | "through the Kehillah of ...". |
| The task "Speak for the Forced Converts" spoke of "Those baptized under coercion" under a Muslim ruler. | "Those forced to convert may wish to return." |

Open, for Daniel or a later session:

- **"No lord sent anyone."** "In the Attack's Wake" said so although the emir had sent his men. The success of `kehillah_crisis_race.0200` ("Throw myself on his mercy") and option a of `.0210` add Quarter held points but never write `kehillah_mob_men_by` or the ledger entry `kehillah_crisis_sl_men`, so the chronicle falls to `kehillah_chronicle_no_armed`. Setting `kehillah_mob_men_by` there would also change the race's sums, so this is left for a decision.
- **Christian wording and pictures under a Muslim host.** The task "Speak for the Forced Converts" shows a Christian council as its picture, with an empty Effects box. Community Safety lists "The church" and "friars in the synagogue". Several aftermath events (The Burial, The Survivors, A Year Since the Attack, The Converts Wish to Return) stand in what looks like a church, and The Scrolls and At the Gate of the Quarter stand in the emir's throne room.
- **Recovery asks almost nothing.** It began at 74 to 0 for Endured on its third day, and two tasks ended it. Stability stayed Settled all through, and the council's tooltip still said "The Council serves us well" with the Shtadlan just killed.
- **No damage to see.** The synagogue burned in The Scrolls, but the Quarter's list and picture show it whole, and the picture shows no damage to the two wrecked buildings. "A Letter in the Scroll" later unrolled "the older scroll" although the scrolls had been left to the fire.
- **"Still Not Rebuilt" while rebuilding.** It appeared ten days after work on the Council Hall began. "Rebuilding" said "nothing has been done" with the hall already queued, and its answer "The community's own buildings first" builds nothing.
- **One notice for each coin.** Every click on Contribute Gold adds a notice titled "Kehillah Crisis: Catalyst Triggered". Eighteen clicks made eighteen. The title is engine language; the real title is inside.
- **A forced convert leaves the court without a word.** The council then says "You have no Available Spouse".
- **The war's frame.** The attack ends with the base game's surrender letter ("I accept your surrender"), and the pogrom unlocked an achievement banner. Creating the host also counted as a peaceful conversion in the Iberian Struggle ("Progress towards Conciliation").
- **Business as usual during the attack.** With the host in the streets, "The Community Chest" opened with the Gabbai and his ledgers.
- **An appeal that was already too late.** "A Letter Asks for Help" (a captive at Burgos) and "Died in Captivity" carried the same date.
- **Newcomers with a past.** "Honors for Sale" says the elders "once chose him to read Jonah" of a man who had arrived two months earlier. "A New Householder" says a man "settled among us this year" the day after he came, and that his calling is study when he runs the market.
- **Unequal answers.** In The Burial, saying Kaddish gives what writing the names gives, and Stability as well. In A Year Since the Attack the lament and the yearly fast differ the same way.
- **Answers that cannot be chosen** look like the others and do nothing when clicked. Their tooltip states the missing condition in red as if it were true ("The Treasury holds enough for it").
- **Small things.** "An Account of What Befell Us" says "We buried Elyasaf ibn Naghrilla. Among the dead was my brother, Elyasaf." A double space before "No gate was opened to them". A pilgrim writing from Jerusalem is still labelled with her old office in Seville. Odds that add up to 99. `error.log` fills with "Object of type 'character' is not valid for 'KehillahFutureTitle_work_...'", and names a missing texture `gfx/interface/icons/situation_types/.dds`.

### Corrections for the guide pages, chapter 2

Checked against the script and applied to `crises.html` on 25 December: the attack arrives as a war; Contribute Gold is paid from the Treasury at a rising price, 25 times at most; each second-race task shows its odds before you commit; once the host stands at the Quarter every four days add to Quarter struck, slower behind a wall, a fortified Quarter or a refuge; preparations can lower how grave the attack is; the ruler's judgment and the appeal after a struck Quarter; the track is named Endured; the forced converts; rebuilding at the ordinary price.

## The host: Emir Badis of Granada

Wiki page: `docs/wiki/pages/play-host.html`.

Daniel asked what play looks like for a non-Jewish ruler of Jewish communities. Badis was chosen because he pairs with the two Granada stories: the same autumn from the palace. He was played as a ruler who keeps his vizier and his Jews because they are useful to him; the harsher tools were opened and not used.

- **Played:** 15 September 1066 to 8 January 1070, in 35 minutes of real time, on commit `fead5a62`. Saves `host-1066-start`, `host-1066-the-host-rises`, `host-1067-the-quarter-held`, `host-1070-still-emir`. 33 pictures kept, 30 used.
- **Outcome:** the poem reached him as a notice only. In November he used his one charter change to pledge protection. On 13 December the host declared war on the community and his men were put into the defense. He asked the community for gold, took 125 without interest and owed a favor. On 18 February 1067 his soldiers beat the host and the Quarter held. He reaffirmed protection and gave relief. All three communities were Calm by March 1069, when he repaid the loan.
- **Systems seen working from start to end without the console:** the Jewish Communities overview; the ruler's charter report; a charter change (Host Protection Pledged) and the preview of a heavier jizya; the Status of the Jews on the Laws tab; Service at Court; the mod's entries in the menu on a community leader; Invite Jewish Settlers (sent); the crisis window as Sovereign; the mob's war with the lord's men; Ask the Community for Help (gold) and The Loan Arrives with its four terms; Order after the Unrest; The Agitator's Fate; Repay Loan; the Status of the Jews map mode; the Jewish Quarter as a district in the holding window; the community's card in the county window.
- **Not seen:** a physician or a teacher (neither request could be made), settlers arriving, a new Nagid, an heir inheriting the charter.
- **Nothing stopped play.**

### Faults found as the host

Fixed on 26 December (xTiger clean, not yet seen in a game):

| Fault | Fix |
|---|---|
| "The office of  is abolished" in Abolish the Head of the Jews: a blank where the office's name belongs, and 574 copies of the text error for `kehillah_abolish_nagid_office_effect_tt` in one day | The two effect tooltips (found and abolish) read the office's name through the player, not ROOT |
| "you" in the overview: "you / Hears 3 communities", "you follows Sunni", "you's outlook on the Jews" | The header and the two tooltips use the ruler's titled name |
| Invite Jewish Settlers: a ticked requirement said "Your invitation to Jewish settlers is still open" before any was sent | The requirement reads "You have no invitation to Jewish settlers still open" |

Open, for Daniel or a later session:

- **A crisis can pass a ruler by.** No event and no alert when a crisis starts in his own capital, only a notice line, and the game does not pause. The crisis window lists no action for him.
- **A player ruler is put into the war without being asked.** `kehillah_mob_lord_raises_men_effect` adds him as a defender and raises his men as it would for a computer ruler. The event in which a player lord answers a plea himself (`kehillah_crisis_race.0210`) never came.
- **The prisoner vanishes.** Abu Ishaq was captured on 18 February, shown behind bars in the peace window, and removed by script on 24 February ("vanished without a trace", at the end of the host's disband effect in `kehillah_mob_effects.txt`). The Agitator's Fate then says he is out of reach and has one option; the arrest, censure and ignore choices can never appear for a ruler who caught the man.
- **The jizya is invisible to the ruler who receives it:** no line in the income tooltip and no notice (`kehillah_tribute_effects.txt` pays it as a lump each quarter).
- **Nothing for three years.** After the judgment the mod put no event, letter or request before the ruler until play ended.
- **Realm News never says how the attack ended.** The last line stays "A preacher raised a mob against the Jews".
- **The overview does not show a charter change at once.** Three days after Host Protection Pledged it still said Licensed Communal Watch. The cache it reads is rewritten only in the quarterly pulse (`kehillah_refresh_charter_state_cache_effect`), and the crisis scripts read the same cache, so a pledge made in a crisis may not count until the next quarter.
- **Charter rows in the overview have wrong tooltips.** Each row's tooltip describes the lowest level of the term, not the actual one (the row says Licensed Communal Watch, the tooltip Unarmed Community). The jizya row is right.
- **Invite Jewish Settlers.** After sending, nothing says which county was named or that the call is still out. No settlers came in more than three years.
- **Opinion does not follow deeds.** The leader's opinion did not move for the pledge, the soldiers, the relief or the rescue (-22 before, -21 after), though Defend the Community gives +40 for joining the same war. Granting a better charter term brings no opinion, though a worse one costs 30.
- **Order after the Unrest:** two of the three answers show "No immediate effects", and the first shows only the gold, not the protection it gives.
- **The Loan Arrives:** "at the usual interest" does not say how much, nor when either loan is due.
- **The war reads as a draw.** "White Peace ... ended inconclusively. The host moves on", with the host destroyed and its leader in chains. The notice says the host "has broken on their barricades"; it broke on the emir's soldiers.
- **The charter's promise of protection counts the same** against Danger at Licensed Communal Watch and at Host Protection Pledged (`kehillah_danger_charter_value` only asks whether it is above 0).
- **Ask the Community for Help, greyed:** "You need something they could give" does not say what is lacking. The three separate reasons appear only in the window, which cannot be opened while all three fail.
- **Small things.** The report of 18 September says the law is Tolerated; from about 20 September it is Favored. Two kinds of vizier: the Nagid's office, and the base game's Appoint Vizier on the same menu. Release Tributary is offered on a community leader with no word of what it would do. The Waived box for the jizya is shown and does not answer a click.

### Corrections for the guide pages, from the host

Checked against the script or the game's own screens and applied to `hosts.html` and `crises.html` on 25 December: one charter change for each leader; lowering the law needs the powerful vassals; a physician needs a disease and a teacher a child of the ruler's own; the offices beside the council and the actions on the head of the Jews; the district, the county card, the map mode and Repay Loan; what a ruler sees of a crisis; the Granada crisis also starts when the player is its emir.

## Rashi at Troyes, chapter 1: the young scholar

Wiki page: `docs/wiki/pages/play-rashi.html`.

Daniel's story: "Rashi overseeing the Bet Din in Troyes, studying all of the Talmud and Tanakh and writing commentaries on both and circulating them." This chapter covers the first seven years.

- **Played:** 15 September 1066 to 25 December 1073, in about 95 minutes of real time, on commit `7b5a2709`. Saves `rashi-1066-start`, `rashi-1068-writing`, `rashi-1069-first-book`, `rashi-1071-second-court`, `rashi-1073-second-book`, `rashi-1074-yeshiva`. 45 pictures kept, 40 used.
- **Outcome:** he married Dina, took the Scholars style, read all six volumes of the Talmud, reached the third of five steps in Iyyun on Nashim and Nezikin and in Peshat and Midrash on the Torah, and wrote two books: Leket Shlomo on Nashim (1069, Celebrated by 1073) and Imrei Shlomo on Nezikin (1073, quality 90). The Bet Din sat in 1066 and 1071 and became Revered; in 1071 he cited his own book. He studied most of 1072 in Worms. The yeshiva of Troyes opened on 1 June 1073 and Greatness reached Far-Famed.
- **Systems seen working from start to end without the console:** the library, the Learning window and the Ledger with Future Works; Learn Torah with the choice of reading; the study scheme with a chavruta; course events, successes and failures; Seek New Books with a dealer and a haggle; a scribe's copy; two sittings of the Bet Din with a guest judge and citations; inspirations; Write a Sefer with its events, title and result; Seek an Approbation (a refusal seen); Donate a copy (opened, not sent); a Yeshiva Visit to study a book; the Beit Midrash's levels and the founding of a yeshiva; Judge a Book; a book lent to another community.
- **Not seen:** a teacher seated in a course; a copy given away; the commentary on the Torah.
- **Nothing stopped play.**

### Faults found as Rashi, chapter 1

Fixed on 25 December (commit `7d5cd6ca`, xTiger clean, not yet seen in a game):

| Fault | Fix |
|---|---|
| The tooltip of "Mend our worn copies" (`kehillah_sofer_commission.2`) logged 73,000 lines in one game: the mending passes read `kehillah_mend_budget`, which a tooltip never sets. With the next flood it brought `error.log` to its limit of 100,000 entries in spring 1071, and nothing after that was recorded | The passes run only once the budget is set (`kehillah_sf_repair_effect`) |
| A study partner who died sat on in his seat until the scheme's monthly check, and the scheme window read his mastery every frame: 21,000 lines in three seconds. The chance fell and the window said the seat was filled | His seat is emptied in `on_death`; a dead partner's aptitude is not read (`kehillah_agent_chavruta_aptitude_value`, `kehillah_study_chavrusa_bonus_value`) |
| The toast for a refused approbation showed the word DESCRIPTION (the cherem toast had the same gap) | Each has a line of text |
| "Spend [blank] gold" on a visit's copying option | The tooltip reads the price through the player, not ROOT |

Open, for Daniel or a later session:

- **No teacher on a visit.** The visit to Worms was offered because Rav Isaac knows Nezikin more deeply. In Worms, with him in the events, the Teacher place in the study window was empty ("No valid Characters found") and the chance was the same as at home. `kehillah_learn_torah_journey.0032` should seat him and its notice never came. The log was already dead, so the cause is not known; chapter 2 was asked to watch for it with a living log. In eight years no teacher could be chosen at all.
- **A book on loan counts as lost.** After Kodashim was lent to Paris the alert said it was missing and told him to buy one, and it weighs on Greatness. The letter says "We have no scribe of our own" although Troyes has a sofer.
- **"Read the Tanakh twice through" is ticked** on Future Works although the Prophets and Writings were never read in this game.
- **Donate a copy gives away the only copy,** the community that gets it cannot be chosen, and the piety is 100 in the tooltip and 110 in the event.
- **"Halakhot of the Rif, ."** in the news of a new book: a catalog work has no kind to name, so the sentence ends in a comma and a full stop (`kehillah_ledger_news.0001.desc`).
- **An option does nothing:** "Susskind can be our Keeper of Books" in A Place in the Quarter cannot be chosen, is not greyed and has no tooltip.
- **Jewish women wear crosses** (three seen, one a large white cross on a headcloth), and the Book Room's icon is a book with a cross.
- **"Reverend father"** is how two base-game events address the rabbi.
- **A ruling changes its name:** the tooltip for citing Leket Shlomo says "A Conciliatory ruling", the verdict says "innovative".
- **The yeshiva's condition "mastered every order"** stayed red after all six volumes had been read, and went away with the other condition at 65 in Talmudics.
- **The decisions list shifts.** When the community has too many families, two rows appear at the top and every row slides down by two; a click meant for Learn Torah landed on Step Down and Take to the Road.
- **Seek an Approbation** reads as if a book travels, but the answer comes at once and only as a toast.
- **Notices without the matter:** "A New Work Is Discussed" does not say which work; the Yeshiva Visit ends with a reward banner that says "None".
- **Names:** the first page of the Prophets gives its author as "Joshua ben Nun ben Nun".
- **Log:** 240 lines "character_var_equal ... inside an any trigger" from `kehillah_study_torah_has_accessible_library_trigger`; "Object of type 'character' is not valid for 'KehillahFutureTitle_work_...'" seven times each for several works.
- **Words:** "Parshanut experience 65" and elsewhere "aptitude"; "Chavrusa" once, "Chavruta" everywhere else; "Let the shelf choose" on the Learn Torah button is unclear; "Defend the passage with what I know" gives neither chance nor amount.
- **Small things.** Learn Torah asks for a click on the library first though there is only one; the chance in its list leaves out the chavruta; the Dayyan's council window offers the base game's "Grow Settlements in County"; some women's portraits are black for a second when an event opens.

### Corrections for the guide pages, from Rashi

Applied on 25 December to `scholarship.html`, `writing.html`, `library.html` and `bet-din.html`: the chance in the Learn Torah list is without the study partner; a second attempt starts higher; a visit can be offered after a course, and its courses are shorter; an approbation is answered at once and can be refused; giving away an only copy removes the work; another community can ask to borrow a book; a guest judge can take seven weeks to arrive.

## Rashi at Troyes, chapter 2: the commentary on the Torah

Wiki page: `docs/wiki/pages/play-rashi.html`, the same page as chapter 1, from "1074: a tenet, and a son-in-law" on.

- **Played:** 25 December 1073 to 2 December 1088, on commit `7d5cd6ca`. Saves `rashi-1076-daughters`, `rashi-1077-expert`, `rashi-1077-steward`, `rashi-1077-commentary`, `rashi-1082-to-rome`, `rashi-1088-more-time`. 118 pictures kept, 38 used.
- **Outcome:** he took the tenet Literalism and the perk Erudite, read the rest of Scripture, and became Expert in Peshat on the Torah on 5 February 1077, at the fourth try. Shlomo's Commentary on the Torah was finished on 16 October 1077 (quality 105, "the work history remembers"), Popular by January 1078 and Celebrated by January 1079. He reached twelve steps of Iyyun in Rome in August 1082, but the commentary on the whole Talmud was never offered. He wrote novellae on Moed (1085, quality 105, approved) and gathered his responsa (1084). His four eldest daughters married, and Ovadya Qalonimus, Yocheved's husband, became Rosh Yeshiva and next in line. King Philippe died in June 1086. Stability was Falling Apart in September 1087, after ten years without a sitting; the fourth sitting in January 1088 brought the pressure from 100% to 33% and Stability to Divided.
- **Systems seen working from start to end without the console:** a Personal Tenet that helps study; the ninth to eleventh Learning perks; the great version of a book, from its conditions to the shelf; a book's rise in the Ledger; approbations asked, granted, given and refused to others; Donate a copy, then Seek a copy by loan and our own scribe; Judge a Book; a controversy over a book, from the letters to its end; a Rosh Yeshiva appointed by the residents, students ordained; the candidates for succession and an endorsement; matrilineal and other marriages; Hebrew Lessons and A Child's Lessons as contracts; a Yeshiva Visit with a teacher in the course; sermons that hold and fall flat; Gather the Responsa; the third and fourth sittings of the Bet Din, with his own book cited against him; the slide of Stability and a first recovery.
- **Not seen, and why:** the commentary on the whole Talmud (its inspiration never came; see the first fault below); the yeshiva turned to Scripture (it needs a head with 65 in Parshanut, and the subject changes once in five years); an offer of the seat of Jerusalem (none is recorded in the journal); a visit to learn a way of reading from a master; the succession itself (he is alive at 48).
- **Nothing stopped play.**

The three checks the player was asked to make:

1. **A teacher on a visit.** In Rome the seat was filled. He opened the course from the host's event A Foreign Beit Midrash, with "Take up Talmud Bavli: Kodashim, the book I came for". The next event says that he reads "under the guidance of Rav Jehiel", and the chance was 76% against 53% at home. The journal copies no log lines about the seating events, so why the seat stayed empty in Worms is still not known. A visit offered in 1075, to Yehuda of Toledo, was not taken (eleven months on the road).
2. **The error log.** It stayed alive for all fifteen years. What repeats is listed under the faults below.
3. **The faults fixed after chapter 1.** The two log floods did not come back. The refused approbation and the price of a copy on a visit were not met again, so those two fixes are still not seen in a game. The toast for a granted approbation has a gap of its own (below).

### Faults found as Rashi, chapter 2

All open.

- **The great Talmud commentary cannot be started when everything is ticked.** The Ledger shows 12 of 12, every condition ticked and the yellow line "You could write it", but Write a Sefer stays closed: "Hold an inspiration for a book". The inspiration comes at 40% with each further step of Iyyun, and not at all while both Talmudics places are full. A player who does what the Ledger asks takes the twelfth step and gets nothing. The event says only "I already carry two of that sort".
- **Ideas for responsa block that book.** Answering she'elot plants "A collection of responsa on ..." again and again, and it takes one of the two Talmudics places. Nothing says that this cost the chance of the great book.
- **The Inspirations page shows places taken by nothing.** In June 1087 and February 1088, opened from the Ledger, it says "Talmudics 1 of 2" and "Parshanut 1 of 2" with "No inspiration yet" under both. In September 1087 it showed a book that had been let go in June 1086. The cross "Set this inspiration aside" shows no effect while the game is paused.
- **Parshanut 65 on the card, 30 in the trigger.** The card of the great Torah commentary shows "Parshanut experience 65" in red, but the trigger asks Rashi himself for 30 only. The same waiver explains the ticks for books he had not read (chapter 1's "Read the Tanakh twice through").
- **"A Book Rises" and "A Book Falls" have no book in them:** " is held in lower regard in your rite." The keys `kehillah_sefer_msg_standing_rise_d` and `kehillah_sefer_msg_standing_fall_d` call `KehillahSeferWorkName` on `ROOT.Char`; the log says "Object of type 'character' is not valid for 'KehillahSeferWorkName'" at the same moment.
- **Gather the Responsa ends in silence:** no window, no title, no message, only 350 prestige and 275 piety, and no new book was found in the Ledger. On 9 November 1084 "Word of Your Book Spreads" then named Shlomo's Commentary on the Torah, seven years old.
- **The toast "An Approbation Granted" has no text:** not which book, nor who granted it.
- **Raw keys.** `kehillah_study_gives_core_work_mekhilta` in "Fundamentals of Mekhilta de-Rabbi Yishmael"; `kehillah_temple_beit_midrash_03` in the closed option "Pay their scribes to copy it" of How Shall We Get It.
- **Donate a copy.** It offers one receiver only (Mahdia, of another rite), and the event does not name the book. After the gift the card says "No other known community holds this work", though Mahdia lends that very copy back. In A Copy for the Beit Midrash the author writes of his own book as of one he lacks.
- **"We have no scribe of our own"** in A Book on Loan, again, while Samuel is our Sofer and rated Excellent.
- **Portraits.** Rebbetzin Dina wears a chain or iron mask from 1074 on, though not in every window. The bride Tirtzah has a black demon's mask and a cross. The sofer sits at his desk in a helmet and mail collar, and so do Léon the toll collector, some suitors and the sage Abaye. Achinoam wears a cross.
- **Literalism "takes" the scholar trait.** The tenet promises "Gains the Religious Scholar Trait", and the toast then says "You lost the Religious Scholar Trait". The list of Personal Tenets also offers Human Sacrifice and Ritual Cannibalism.
- **The books offered as a fourth source have nothing to do with the case:** The Rulings of Yaakov of Rouen on Inheritance for a sukkah and for a poor fund, the Responsa of Yitzhak on Prayer for a witness. "The Marked Purse" turns on Lost Property and Oaths and the court rests on Nashim, while the tooltip credits Iyyun in Nezikin.
- **The chance beside a book in Learn Torah is not the chance of the course he wants:** Kodashim 23% in the list and 46% for Iyyun in the event, Berakhot 39% and 61%. The list seems to show the lowest of the ways.
- **Dina is in two places.** She is the study partner in Rome and stands in the last picture of the visit, while she is regent in Troyes with a newborn son.
- **Ledger, "Moved lately"** did not list the commentary after it had risen, and lists books that seem to have stood still since the start.
- **"the The Kehillah of Orléans"** in The Court Is Seated, 4 October 1077.
- **Windows open behind others:** A Copy for the Beit Midrash behind the Ledger, and the Beit Midrash behind the Quarter from the Ledger's "Open in the Beit Midrash". Both look as if nothing happened.
- **Time of year and place.** "The festival begins at sunset" in a case heard on 17 January; a Rosh Hashanah meal with the household while he was on the road in Italy; "Oil for the Winter" on 25 January says there is oil until the middle of winter. The guest judge from Vienna took four months, and the planner says "You're already here".
- **Log: `kehillah_ledger_assessment_-`,** data error in a loc string, 687 times: a written book's flag name is `-`.
- **Log: `kehillah_commentary_use_generated_effects.txt` lines 22 and 44,** a flag compared with a landed title, 253 times, when a written book is offered as a citation at the Bet Din.
- **Log: `kehillah_sofer_commission_effects.txt` line 57,** `kehillah_bm_pick_standing` not set, 53 times, while a tooltip is built.
- **The log stayed alive for all fifteen years** (about 13,500 new lines), so the two floods fixed after chapter 1 did not come back.
- **Small things.** Smaller log lines: `kehillah_writing_spark_generated_effects.txt` line 1623 (`local_var` not set, 54 times), `kehillah_crusade_triggers.txt` line 38 (`kehillah_coin_flip_trigger`, no randomization available), `kehillah_marriage_interfaith_override.txt` lines 28 and 46 (95 times). News and events repeat word for word (News from the Kehillah of Auxerre twice in two months, Honors for Sale, the sermon on Vayeshev, The Candle at Rosh Hashanah). A student who lives in Troyes "sends a letter". "Send it to Dina, my dear friend" of his own wife. A New Householder says families are short while the decisions say there are too many. "Verdict: A Room of Their Own" says the chest pays, and his own purse paid. In What Is Owed an option that needs a two-star contract looks open. The price is given twice in the tooltips of Seek a copy. The great book asks for no title, and its author is "Shlomo Rashi". A Child's Lessons goes over into the base game's tavern lessons on military angles. Coming home brings "Visited the yeshiva of Troyes", his own. The Yeshiva page does not say what an Academy still needs. The base game's Monetary Ministrations asks the rabbi's own purse, says "Reverend father", and ends in a grudge he cannot pay off. The Treves Company has a question mark for a coat of arms.

### Corrections for the guide pages, from Rashi, chapter 2

Applied on 26 December 2026, each checked against the script first, except the two marked as left out below.

- The post of Rosh Yeshiva fills by itself when "Let residents fill vacant posts" is ticked.
- The sofer cannot copy a book we already hold. "Seek a copy" on a book's Ledger card (with the Scholarly Circles perk) costs 30 and takes about two years. [Applied with the script's figures: that is only the search beyond the communities you know; buying takes one month at the same price, and the two ways of copying cost less and take nine to eighteen months. The prices scale, so the page gives 30 and 10 only as an example.]
- After Donate a copy, "Seek a copy" on the card gets one back: buy it (30, one month), or borrow it and let our own scribe copy it (10, about eighteen months).
- Other rabbis also ask you for approbations. Your own Seek an Approbation always sends your latest book, so it pays to keep it for the best one.
- An approbation costs 75 prestige and gives that rabbi a favour on you. It lifted a new book from Obscure to Popular in under three months; a year later it was Celebrated.
- A son-in-law who studies, holds an office and is ordained can pass everyone else in the community's list without any help from the leader.
- Reading the last of Torah, Prophets and Writings brings a siyum with 5 Parshanut experience.
- Your own book can be cited by another judge at your own Bet Din, against you.
- "Another Has Written It" tells you when a rival finishes a book you hold notes for. [Left out: `writing.html` already says it.]
- A failed sermon costs stress, and stress can end in a mental break. [Left out: `holidays.html` already says that a flat sermon costs stress, there is no `sermons.html`, and the mental break is the base game's own rule.]
- There are two places for inspirations in each field. Clear one before you take the steps that the great book needs, or its inspiration cannot come.
- The great Talmud commentary: say plainly that twelve steps of Iyyun are not enough. It also needs an inspiration, which can come only at a further step, so do not finish all six orders before you clear a place. Every she'elah answered may put a responsa idea into that place. [Applied with the script's rule: the inspiration has a 40% chance at each further step of Iyyun on an order of the Bavli, but only once three orders are at Learned, the third depth. It can come before the twelve steps are done. Only one responsa idea is held at a time.]
- "Study Books" with a teacher who has gone deeper than you: 76% against 53% at home, and three months against seven. The offer comes from "What shall I study next?".
- A caravan master from the community is worth the small fee even when the purse is empty; the fee can go into debt.
- "Cases wait unheard" is a main reason for falling Stability. Hold the Bet Din every second or third year; a scholar who writes for ten years without a sitting loses families. One strong sitting took the pressure from 100% to 33%.
- Gather the Responsa opens after enough answered she'elot (here, eighteen years). It gives prestige and piety at once.

## David ben Hezekiah, chapter 1: the road to Baghdad and the Exilarchate

Wiki page: `docs/wiki/pages/play-exilarch.html`.

Daniel's story: David ben Hezekiah's road from Granada to the Exilarchate. This chapter covers the road, the claim to Baghdad's seat, the restoration of the office and its first two years.

- **Played** on 26 December 2026, in three takes:
  1. **The road:** 15 September 1066 to 22 January 1069, on commit `3de448a8`. It ended in Game Over when the claim to the seat was pressed.
  2. **The second take:** from the save of 13 January 1069 (`exilarch-1069-baghdad`), claim pressed on 18 January, to 14 April 1069, on commit `44b9eb6b`. He got the seat, but the residents left and the chest was empty. Given up, and not told as story on the page.
  3. **The third take:** from the same save, claim pressed again on 18 January, to 17 May 1072, on commit `3da01951`.

  Nothing else was replayed. Saves `exilarch-1066-start`, `exilarch-1069-baghdad`, `exilarch-1069-the-seat` and `exilarch-1069-empty-quarter` (second take), `exilarch-1069-the-seat-3`, `exilarch-1070-three-hundred-gold`, `exilarch-1070-exilarch`, `exilarch-1071-the-dues`, `exilarch-1072-under-the-seal`. 127 pictures kept, 55 used (one of them from the second take).
- **Outcome:** he reached Baghdad on 4 December 1068 by way of Mahdia and Jerusalem, and became Parnas David II on 18 January 1069 with the residents, the posts and the chest (96 gold) in place. Fourteen months of contracts brought the chest to 314 gold. Caliph al-Qa'im named him Exilarch on 10 April 1070, and he was installed on 17 April. Greatness rose from Well Known to Far-Famed. The dues were 101 gold from 21 communities (2 January 1071) and 117 from 20 (2 January 1072). On 17 May 1072 he is 42, with 79 gold in the chest (+5.0 a month), Affluence Modest, Stability United, Greatness Far-Famed and Danger Calm. He married Noa and has a son and a daughter. The next Exilarch would be his brother Yitzhak, Nagid of Granada.
- **Systems seen working without the console:** the adventurer start and its camp; Visit the Jewish Community with its meal, its households, its question about the succession and its offer of a home (opened, not taken); letters asking him to stand for a seat; the road in stages by sea and land; the Gaon of Jerusalem; Press Claim to Community Seat, mended; appointing a council and posts; the contracts News of Another Lord, a Hebrew letter, goods for a lord, a physician, a loan with a pledge and the taxes; A Wagon for the Fair; Restore the Exilarchate, the caliph's answer and the installation; the change to Election by the House of David, and a vote in it; the Exilarch's dues twice; Grant a Reshut twice; two sittings of the Bet Din with a Gaon and a rabbi as guest judges; a new book by another community's Gaon, and its copying begun; the start of Sha'ar HaShamayim.
- **Not seen, and why:** the caliph's refusal and the petition by letter (he went himself and was granted it); the audience itself (it is an event for the host, and a computer plays the host); a leader's own petition for a reshut (none came in two years; see fault below); a new Gaon asking to be confirmed, and a Gaon who withholds the Exilarch's name (neither came up); the election itself (he is alive); Seek a Seat, Put my name forward and founding a community from the road (never open to him, or not tried); a claim that the leader or the host refuses (both liked him).
- **What stopped play:** the claim, in the first take. Nothing stopped the third.
- **The logs.** The road's error.log is kept in `D:\ck3-letsplay\work\exilarch1-error.log`, the second take's in `exilarch1b-error.log`, the third take's in `exilarch1c-error.log`. The third take, three years and four months as a community leader, added 189 errors to the log. Nearly all come from the base game's own merchant files (`gdp_merchant_*`). Nine are the mod's: `kehillah_minds_effects.txt` line 72 four times (`force_set_personal_tenet` on a character who is not playable), `kehillah_sefer_effects.txt` lines 680 (twice) and 806, `kehillah_revolt_effects.txt` line 658 (`kehillah_fallen_realm_found_effect`) and `kehillah_bet_din_benches_effects.txt` line 75. Smaller ones from the road: `kehillah_seek_seat_effects.txt` line 58 (36 times), `kehillah_david_story_cycle.txt` line 57 (27), `kehillah_candidacy_triggers.txt` line 14 (12). None is fixed.

### Faults found as David, chapter 1

**Fixed:**

| Fault | Fix | Seen in a game? |
|---|---|---|
| Press Claim to Community Seat ended the game: the camp was destroyed in the same moment, before he had a Quarter, and the Game Over check fired | `44b9eb6b`: the claim builds the Quarter with a scaffold title and only then destroys the camp | Yes, in the second and third takes |
| The residents left with the old leader: 0 at work, 22 vacant posts, 2 families | `0a76040e`: the old leader's courtiers, except his close family, are moved to the new leader's court and the posts are staffed again | Yes, in the third take: 24 courtiers, 15 at work, 7 posts vacant |
| The community's chest showed 0 after the claim, and its 96 gold landed in the claimant's purse | `0a76040e`: the sum is noted before the change, given to the new Quarter and taken back out of the purse | Yes, in the third take: chest 96 before and after |
| Two visit tooltips flooded error.log, about 28,000 lines in 28 game months (the whole log reached 176,000 lines, past the 100,000 entries after which CK3 stops writing): `kehillah_home_triggers.txt` line 38 and `kehillah_visit_effects.txt` lines 454 and 458 | `3bce6d2c`: both are guarded | Not yet |
| Find Books for a Community Library could not be finished by an adventurer who took it with Travel to Accept, and it lapsed without a word | `3bce6d2c`: a taker who is already at the library's seat delivers; a lapsed job sends a message | Not yet |
| "Parnas Ezra of Kehillah of Baghdad" in Arrival in Baghdad: "the" was missing | `3bce6d2c`: the text names the leader by title and first name | Not yet |
| All five council chairs were empty after a claim, with no notice; the posts were refilled badly (the head of the yeshiva was made Gabbai of the Synagogue and his own place stood empty) | `6daadd0d`: before the transfer the claim notes the old leader's five officers and every post each resident holds; after the residents are moved, the officers get their chairs again and each resident the posts he held, and only then are the remaining posts staffed | Yes, in a fourth press of the claim from the save of 13 January 1069 (save `exilarch-1069-the-seat-4`, notes `D:\ck3-letsplay\journal\exilarch-claim-4.md`): all five officers the same before and after, Rosh Yeshiva and Gabbai of the Synagogue the same, eleven other posts unchanged, 15 at work against 14 under Ezra, chest 96, nothing in error.log. Only the three posts of Ezra's own family came free. Still the same a month later |
| "restore the The Exilarchate" in The Seat and the Office | `5f97d360`: the text says "the Exilarchate" | Not yet |
| Restore the Exilarchate promised the office of Head of the Jews, which the Exilarch gets only where the ruler who confirmed him is independent | `5f97d360`: the tooltip adds "if he answers to no other ruler" | Not yet |
| Piety without limit: Break Bread and Pray gave 50 piety on every visit, at once and again | `5f97d360`: the piety and the leader's goodwill come once a year for each community; a second visit says so | Not yet |
| "Pay their scribes to copy it" was grey without a reason when asking another community for a book | `5f97d360`: the option says that the community that holds the book has copyists of its own | Not yet |

**Open**, for Daniel or a later session:

- **A leader cannot put his own gold into the community's chest,** and Restore the Exilarchate takes its 300 from the chest alone. In the second take it said "Missing 300" with 198 gold in his purse.
- **Nothing marks the takeover.** Ezra says nothing, no event tells how the families take the new leader, and The Seat and the Office comes two weeks later in two dry sentences.
- **Seen at the fourth press of the claim, small:** the old leader's trade route (the Baghdadi Jewish Sugar Route) does not pass to the new leader, who has 0 of 1; a "New Dayyan" notice comes for Rav Zutra, who was Dayyan already; Baghdad's title window says "You have no Claim on this Title" while Press Claim to Community Seat is allowed; and a resident who also held a post about the old leader's person (his physician, his caravan master) loses that one where the new leader brought his own.
- **Red notices on the day of the victory.** "Son is Losing" comes three times, once for "Kehillah Quarter", the temporary scaffold title that a player should never see, and with it the banner "No heir".
- **The audience with the caliph is two dry sentences.** "I will go before him myself" promises a hearing. A few days later there is only The Prince of the Exile. The audience is an event for the host, so a player never sees it when the computer plays the host. This is the high point of David's story.
- **The day of the office is not explained.** The game says "As the top Candidate, you have been appointed...", twice "Law Removed", and "New Heir: your brother". Nothing says that the seat of Baghdad now passes by election in the House of David.
- **"Put my name forward" is grey without a reason** in Choosing a Successor (`kehillah_candidacy.0001`, option a), although the script holds the reasons (`kehillah_sks_qualifies_tt` and others). **"Weigh Their Seat"** in the leader's menu is grey without a reason too.
- **The claim's window does not say what will happen** (that he becomes leader, that the camp is given up), and its title is wider than the window: the crown and the X lie on the words.
- **Raw keys:** `kehillah_book_supply_contract_desc_title` as the heading of the book contract; `task_contract_reward_effect_kehillah_bc_delivered_desc` in the same contract; `kehillah_temple_beit_midrash_03` in How Shall We Get It, beside "Kehillah of Jerusalem has Allows the decision to commission a copy for the Beit Midrash".
- **"Nothing happens"** stands under every outcome of the book contract's searches, though the outcome decides how good the books are, and under both outcomes of Where It Comes From, whether the goods arrive or are lost.
- **A House in Exile, David's opening event, shows a blond European with a horse and a church.** The text is about Baghdad and Granada.
- **Found a Jewish Community shows raw logic** as its learning condition: "Minhag Bavli has the Scripturalist Doctrine", "Rabbinic is not a Jewish Faith".
- **An answer that can no longer be chosen stays in the window, dead and without a tooltip:** "Chananya can be our Darshan" in A Place in the Quarter, 15 August 1070. The post had probably been filled while the event was open. Seen in the Rashi game too.
- **The emperor of China orders a feast from Baghdad.** Zhao Xu of Song offered the contract Rare Goods twice (15 August 1070, 16 May 1071), and the goods reach him in a day. The offers need a limit on distance.
- **"The quarter is crowded. Families will come again when there is room"** stood over a Quarter with 2 families and 22 vacant posts. The cause was people without work. "Let residents fill vacant posts" was ticked, yet nobody took a post from 20 January to 5 February. (Second take.)
- **The search for a Dayyan could be paid from an empty chest:** 49 gold, down to -49, without a warning. (Second take.)
- **No leader came to ask for a reshut in two years.** In the code each has a 10% chance a year, but only with 20 gold of his own. That may be rare.
- **Small things.** The Cart at the Ford came word for word three times in twelve months, Among the Booksellers twice, and The Yeshiva of the Town twice in five days. The toast "Books Wanted" is empty under its heading. Letters from Córdoba, Burgos and Palermo came within fourteen months and praise the learning of a man with 13; each refusal pays 75 prestige. The Yom Kippur event came on 1 September and speaks of a congregation and a bench aboard a ship. Choosing a Successor has double spaces. The death of a friend and of his Dayyan are only lines in the notices. The Heralding focus and the bodyguard's post ended after the claim without explanation. After Ask Around for Work, events open on top of an open decision window. How Shall We Get It gives the price twice ("You lose 30", "Spend 30"). A Letter Asks for Help: Machla lives in Kufa, but the notice puts the letter at Aezani in Anatolia, and no pin was found there. Sparks in the Lane had a pan catch fire in Sahl's house the day after he was at a sickbed in Rayy. "I have read no book that treats this matter" came at every case, and nothing points him to what to study. Names: Refael Katzenellenbogen is Gabbai in Anbar; a resident whose first name is Rav reads as a rabbi; "Mevorakh ben Saadya ben Saadya". Base game: "The Jew Path — Ascension" as a decision, Marital Recriminations speaks of his castle, and "Puppet Clerical Ruler" is offered on Gaon Sherira. Log: `force_set_personal_tenet` on a character who is not playable (`kehillah_minds_effects.txt` line 72, 5 times in the third take), `kehillah_sefer_effects.txt` line 680 twice, and `kehillah_candidacy_triggers.txt` line 14 (`var:kehillah_candidacy_target` not set) while Choosing a Successor is open. From January 1069 to May 1072 there were only a few hundred new entries, most of them from the base game's trade scripts.

### Corrections for the guide pages, from David, chapter 1

Applied on 26 December 2026, each after a check against the script, to `founding.html`, `bookmarks.html`, `institutions.html`, `households.html`, `economy.html`, `contracts.html`, `hosts.html` and `pillars.html`. Where the script said something else than the note, the page follows the script:

- Founding from the road costs vanilla's `massive_gold_value`, which was 40 gold for David and is more for a camp with a good income.
- Restore the Exilarchate costs 500 prestige. The 250 that David paid is the price at the last seat of the Exilarch, which is Baghdad in 1066 (`kehillah_exilarch_restore_seat_prestige_cost`). A refusal gives back the gold and not the prestige.
- The host's outlook on the Jews must be Indifferent or better. The game's text says only "not hostile".
- The Exilarch becomes Head of the Jews only where the ruler who confirmed him is independent (`kehillah_exilarch_nagid_link_effect`). A caliph under a sultan cannot give that office, which is why Baghdad's window still showed "Head of the Jews: None". The page said he always holds it.

The notes as the player wrote them:

- `founding.html`: "The price is high" for founding from the road. It was 40 gold.
- Visit Local Settlement is called Visit Castle Holding in a castle town such as Granada.
- `founding.html` and the start of David: the claim could not be recommended until the Game Over was mended. It is mended now, so the page can recommend it: 100 gold, 150 prestige, the leader's opinion at least -10 and the sultan's at least -25.
- `institutions.html`, Restore the Exilarchate asks: that no other prince is on his way to court for the office; that the community lies in a caliph's realm, or that you are Head of the Jews of an empire; that the caliph or emperor has an opinion of you of 0 or more and is not hostile to the Jews; that no Gaonate stands, or at least one Gaon has an opinion of 0 or more; that you were not refused in the last five years; and Greatness at least Well Known. It costs 250 prestige and 300 gold, which must be in the community's chest. By the script it is 450 gold under a ruler who is not a caliph. The gold comes back if he refuses.
- `institutions.html`: you choose to go in person or to write. If the caliph lives in your own city, the answer comes in about three days.
- `institutions.html`, what the Exilarch gets: the installation a week later (three ways to hold it when the chest can pay, otherwise two); Greatness at once (Baghdad went from Well Known to Far-Famed); the dues on 2 January (101 gold from 21 communities, 117 from 20); Grant a Reshut only after the first dues, for 150 prestige, once a year for all communities together. The other leader's community gains Stability, he gains 10 opinion, and he owes a hook.
- `institutions.html`: with the office the seat of Baghdad passes by election in the House of David. Vote in the title window of the Kehillah (Realm, Succession, the title, the fist button).
- `founding.html` or `households.html`: "crowded" means too many adults without work, not too many families. To bring families, first give everybody a post.
- `community.html`: the treasury stays with the community when the leader changes. After a claim this was wrong in the second take and is right again on the mended mod: the treasury and the residents both stay. No change needed.
- `economy.html`: contracts are the quick way to 300 gold. The chest went from 96 to 314 in 14 months. Ask Around for Work can be used every two years.
- The loan contract: look into the lord's debts first, then you may ask for a pledge, which gives a strong hook until he pays.
- The jizya cannot be waived by a Muslim host, whatever hook you hold.

## David ben Hezekiah, chapter 2: toward the Land

Wiki page: `docs/wiki/pages/play-exilarch.html`, the same page as chapter 1, from "17 May 1072: a second road, toward the Land".

Daniel asked for David "going on an adventure to become the Exilarch, and then maybe trying to conquer Israel or lead a Jewish revolt". This chapter is the second half: he looks for a road to the Land of Israel, steps down, and fights a war for Tiberias, which he loses.

- **Played** on 26 December 2026, 17 May 1072 to 28 October 1079, on commit `3da01951`, straight through from the end of chapter 1. Nothing was replayed or reloaded. Saves `exilarch-1079-so-be-it` (the end of the war) and `exilarch-1079-after-the-war` (28 October 1079, the place to go on from). 41 pictures kept, 34 used.
- **Outcome:** a defeat. As Exilarch he found no way to the Land: no casus belli, no soldiers, and 79 gold in the chest where the mercenary companies he priced cost 307 and 334. He took Messianic Hope as his personal tenet, then gave Baghdad to his brother Yitzhak the same day. The Exilarchate lapsed on 2 January 1073. The sultan would not sponsor an invasion below Illustrious fame. Sheikh Muawiyah of Ma'ab would not sell Kerak (-271, of which -200 for giving land of his faith to an infidel). On 24 September 1075 he declared Adventurer County Invasion on Sheikh Abd al-Rahman of Tiberias, for 225 prestige, and hired Captain Suleyman's 962 horsemen for 48 gold. The siege began on 28 July 1076 without siege engines. Prince al-Nizar took over the war on 10 January 1077. One battle was won and five were lost. He surrendered on 26 September 1079, for 150 prestige and the last of his gold. Losses: 1,200 in battle and 131 to hunger and sickness, against 2,900. On 28 October 1079 he is camped at Damascus with 526 soldiers, no gold, no provisions, 2,139 prestige and 1,587 piety. He holds no land, no seat and no office.
- **Systems seen working without the console:** the gates of Restore the Sanhedrin (opened and read); a change of personal tenet, which opened Proclaim a Messianic Mission (read, not taken); Step Down and Take to the Road, with the community passing to its heir, the chest staying and the prestige award paid; the camp it creates; the end of the host charter; the lapse of the Exilarchate and its notice; the repayment of a loan by the sultan; a ruler's Invitation to Settle; A Visit to the Kehillah by a wanderer, at Jerusalem and Damascus. From the base game, played by a Jewish adventurer: contracts, patrons, Purchase Land (refused), a patron's gift of men-at-arms twice, hiring another adventurer, Adventurer County Invasion, a siege, six battles, a liege taking over the war, camp buildings and a surrender.
- **Not seen, and why:** a won war and land in Israel (he lost); a rising (Baghdad does not keep the Jewish faith, so Prepare the Rising and Raise the Banner were not shown); the messianic mission (open, not taken); the holy war for a holy site (it wants a ruler with land); the Sanhedrin and Petition for Land in Eretz Yisrael (far from their conditions); an invasion sponsored by the sultan (his fame was too low); founding a community at Rayy (declined); an election by the House of David after a death.
- **What stopped play:** nothing.
- **The logs** are kept in `D:\ck3-letsplay\work\exilarch2-error.log` and `exilarch2-debug.log` (one game session, the third take of chapter 1 and all of chapter 2). In the seven years of chapter 2 error.log gained about 1,260 errors, most of them the base game's (the Hire tooltip above, the merchant scripts). The mod's own: `kehillah_commentary_use_generated_effects.txt` lines 44 (18 times) and 22 (5), `kehillah_minds_effects.txt` line 72 (7), `kehillah_sefer_effects.txt` line 680 (8), `kehillah_bet_din_benches_effects.txt` line 75 (3), `kehillah_kallah_effects.txt` line 393 and `kehillah_bet_din_ai_effects.txt` line 282 (2 each), and `kehillah_restore_track_*_effect` in `kehillah_scripted_effects.txt` (5 in all).

### Faults found as David, chapter 2

None is fixed. **Open**, for Daniel or a later session:

- **The Exilarchate goes to nobody when the Exilarch steps down.** David kept it as a second title of his camp and was still called Exilarch. On 2 January 1073 came "The Exilarchate Lapses ... until a son of David restores it", although his brother Yitzhak, a son of David and the elected heir, had led the Exilarch's seat since the day David left. The decision's window lists only "Nagid Yitzhak gets the Kehillah of Baghdad". Either the office should pass to a successor of the House of David, or the window should say that it will lapse. **Cause, from the log and the script:** Yitzhak already led Granada. He got Baghdad as a second title and Granada stayed his primary title (debug.log, three days after the handover: "seat succession check ... Yitzhak Ben David of d_kehillah_granada"). `kehillah_exilarch_seat_succession_effect` and the yearly check in `kehillah_exilarch_yearly_effect` both ask whether the man's *primary* title is the Exilarch's seat, so the first did nothing and the second ended the office as "deposed". By the same script the office should lapse at an Exilarch's death too whenever the House's choice already leads another community, as most princes of David who can stand do; that was not played. Nothing in the mod handles a leader who holds two communities (he has one Quarter). Not mended, because it needs a decision: the heir moves to the seat and hands on his old community, or the seat moves to him.
- **A loan made from the community's chest is repaid into the old leader's purse.** On 19 July 1072, two months after he had stepped down, "A Loan Repaid" said "The Gold is in the communal chest", but the 70 gold went into David's own purse (79 to 149). Yitzhak led Baghdad by then. The loan, and the hook on the borrower, should stay with the community.
- **A wanderer at war can ask a community for nothing.** At Damascus in 1078 the Parnas said "Then tell me what you need", and no answer let him ask for bread, money or men.
- **"A New Sefer" stops the game for every book finished anywhere,** about nine times between 1077 and 1079, twice in the last five weeks of the war. A notice without a pause would do for books in which the player has no part.
- **"A New Sefer" has a gap where the subject should stand** (31 August 1072): "Rav Yitzhak has finished a new book: Halakhot of the Rif, ." The log has "Object of type 'landed_title' is not valid for 'KehillahBookMatter'".
- **Step Down and Take to the Road says "You end your Muslim Host Charter contract",** but on the day itself the sultan was still shown as Suzerain, with the tribute rows in his menu. The charter ended within days, with the notice "The Old Host Charter Is Void". Its wording ("The charter stands only as sealed anew in the successor's name") is hard to follow for the man who left.
- **The camp made by stepping down starts with 0 of 2,500 provisions,** so the decision list opens with "Desperate Measures: Butcher Animals".
- **The perk Sanctioned Loopholes is of no use to a community leader.** Buy Claim is switched off for him, and he is offered better odds on Beseech Claim, which he can never use: it wants land and a clergy of his faith.
- **Holiday events do not know that he lives in a camp.** A Purim Basket (12 February 1074) speaks of servants crossing the street and of the community's poor, under a picture of tents in the desert. The Light in the Window, at Hanukkah, speaks of a window and a street.
- **Small:** the decision "The Jew Path — Ascension" has a title that reads badly (also noted in chapter 1).
- **Base game, not this mod's:** the Declare War window says that a liege may join "after 3 years using Protect Vassal", but the prince took over the war after fifteen months (a fault, or a rule to look up). The Hire tooltip of an adventurer band floods error.log with the missing text `I_MUST_BE_THE_WAR_LEADER` (680 times). "Camp Gossip" once showed "This week's ." with a gap. The shield over the field at Damascus said "You will probably win", 1,112 against 3,594, and he was beaten.

### Corrections for the guide pages, from David, chapter 2

The player's journal adds no corrections for this chapter. Four facts from it were checked and added:

- `founding.html`, Life on the road: the chest stays with the community, your own gold goes with you, and the new camp has no provisions. Applied. By the script (`kehillah_departure_effects.txt`) stepping down hands over the title and makes a camp; nothing gives the camp food.
- `founding.html`, Life on the road: a wanderer can declare the base game's Adventurer County Invasion (`ep3_laamp_adventurer_county_invasion`) for one county if his camp stands outside the target's realm, and Purchase Land (`purchase_land_interaction`) needs a lord he has worked for and counts heavily against a buyer of another faith. Applied, with a link to David's page. Both are the base game's; the page gives no figures.
- `institutions.html`, Who comes after you: the office lapses when the House's choice already leads another community. Applied as a note that names it a fault. Take the note out when the fault is mended.
- `landed.html` was left as it is: it is about the mod's own landed realms.

## Rashi at Troyes, chapter 3: the commentary on the Talmud, 1096, and old age

Wiki page: `docs/wiki/pages/play-rashi.html`, the same page as chapters 1 and 2, from "1089 to 1090: the last two orders" on.

- **Played:** 26 December 2026, 2 December 1088 to 7 January 1106, on commit `a09bc3c9`, straight through with no reload. Saves `rashi-1105-the-garden` and `rashi-1106-decree-and-council` (the place to go on from). 45 pictures kept, besides four of faults; 38 used, one of them a fault picture.
- **Outcome:** Kodashim opened on 16 April 1089 and Berakhot on 14 February 1090, and with Berakhot, the last step of Iyyun he could take, came the idea for the whole Talmud. Shlomo's Commentary on the Talmud was finished on 27 June 1090 (quality 105, "the work history remembers"), Popular four days later and Esteemed in January 1099. The commentaries on the Prophets (27 January 1092) and on the Writings (18 October 1093) are of the same quality, entered as original works; the second was put under the ban on 2 January 1099, and he submitted. The crusade of 1096 struck Béziers and Gerona and spared the Rhine; Palermo was attacked in 1097 and Auxerre in 1102. Troyes itself was never attacked. King Henri II cut its charter twice (June 1096, June 1102). Machla, his daughter, tried to murder Ovadya, his endorsed successor, in October 1097. Dina died on 8 October 1100. On 7 January 1106 he is 65, in good health, with Learning 16 (93 at best) because of Withering Mind. Affluence is Modest, Stability Falling Apart and Greatness Far-Famed, with 10 families, the pressure on the court at 100% and danger at 12%. The last sitting was in August 1102. Ovadya leads the candidates with 274.
- **Systems seen working without the console:** the idea for the great Talmud commentary, and the book from its first page to Esteemed; plain-sense commentaries on the Prophets and the Writings; the Ledger's standings in other rites; approbations refused twice and granted twice; copies given away and one bought back; a controversy over the player's own book, and a ban with the offer of a rite of his own; four sittings of the Bet Din, in two of which he cited his own commentary, once without success and once with it; a grandson as Dayyan who outvoted him; Gather the Responsa a second time; gates and a stone wall round the quarter; the danger tooltip before and during the crusade; the crusade's preachers, a host that goes from town to town, and the notices of each attack; charters revised by the king; calls for help as contracts, answered, lapsed and paid back; help for an accused neighbour; the Communities window of another realm; a great teacher remembered after his death; pilgrims and a letter from Jerusalem; wards; the Servants' Decree as a crisis, and a common petition; the letter that calls a council.
- **Not seen, and why:** his death and the handover to Ovadya (he is alive; a last short sitting is planned for this); an attack on Troyes (its danger stood at 1% through the crusade); a rite of his own (offered and refused); the council of Rav Yehuda of Auxerre and the end of the Servants' Decree (both still open on the last day); a book at Authoritative (it asks for thirty years and a dead author).
- **What stopped play:** nothing.

**The logs**

- The logs are kept in `D:\ck3-letsplay\work\rashi3-error.log` and `rashi3-debug.log`. error.log gained about 59,000 entries in seventeen years and never reached the 100,000 after which the game stops writing it.
- About 52,000 of them have one cause, the event "What Shall I Study Next?" (`kehillah_study_guidance.0001`). Its option to study under a teacher tests a destination and a teacher that were never chosen, on every frame while the window is open, and the test for a teacher then walks all 65 libraries: `kehillah_study_agent_triggers.txt` line 22 (42,250 entries), `kehillah_study_guidance_triggers.txt` lines 32 to 47, `kehillah_yeshiva_triggers.txt` lines 99 and 102, `kehillah_rite_tradition_triggers.txt` line 80. This is the journal's fault 93.
- `kehillah_library_journey_triggers.txt` lines 376 and 377, 912 entries each: a study result's option asks a sitting of the Bet Din for an option that only a study visit has.
- `kehillah_commentary_use_generated_effects.txt` lines 44 (818) and 22 (61), and `kehillah_sheelah_effects.txt` line 649 (70): a flag compared with a landed title, when a written book is among the works compared. The comparison is false either way, so these are noise; they do not explain the journal's fault 128.
- `kehillah_portrait_triggers.txt` line 53, 138 entries, all for one man, Menashe Guggenheim: the pointed hat's test asks a dead man for a variable.

### Faults found as Rashi, chapter 3

The numbers are the journal's (`D:\ck3-letsplay\journal\rashi.md`).

Fixed after the chapter, in `65aac633` (xTiger: nothing new but two guesses about a type; not yet seen in a game):

| Fault | Fix |
|---|---|
| An inspiration could take a place without being shown (83). `place_shown` in `gui/kehillah_spark_cards.gui` drew the card of the second place only when the first was filled. With the first empty and the second taken, the page said "Talmudics 1 of 2" and "No inspiration yet", and the idea could not be read, written or set aside. This explains the same riddle in chapter 2, and it nearly cost the campaign its great book | A second place that holds an idea is always shown (`scripts/kehillah_writing_sparks.py`, which writes the file) |
| "Set aside" on two cards removed only one (83). Both crosses wrote to the one variable `kehillah_spark_discarding` and fired `kehillah_spark.0003`; pressed one after the other, both events emptied the card pressed last | A second cross cannot be pressed while the first is being answered (the same script, `common/scripted_guis/kehillah_spark_generated_gui.txt`) |
| "What Shall I Study Next?" flooded the log while it was open (93): 52,000 entries | `kehillah_study_guidance_visit_available_trigger` asks about the destination and the teacher only when both were chosen |
| A study result asked a sitting of the Bet Din for an option that only a study visit has (1,824 entries) | `kehillah_on_book_visit_trigger` asks only of a study visit |
| A flag compared with a book written in play, in the commentary measure (879) and in a student's letter (70) | Both go through `kehillah_same_work_trigger` (`scripts/kehillah_library_catalog.py` and the three lines it and `kehillah_open_book.py` write; `kehillah_sheelah_effects.txt`) |
| The pointed hat asked a dead man for a variable (138) | `kehillah_portrait_pointed_hat_allowed_trigger` asks the living only |

The two generators were run in a scratch copy of HEAD first. Unchanged, they give HEAD back exactly, except that `kehillah_open_book.py` would also convert one comparison in `common/script_values/kehillah_motion_values.txt` (its `--check` says so in the checkout too). That file is another session's and was left alone.

**Open**, for Daniel or a later session:

- **An approbation does not depend on the book (91).** Two works of quality 105 came back refused (July 1090, November 1093). `kehillah_review_approbation_chance_value` (`common/script_values/kehillah_review_values.txt` line 148) counts the author's prestige and piety, the reader's view of the book and his opinion of the author, not the quality. The decision shows no chance and does not name the scholar, and the toast for a granted one still has no text.
- **"The Letters" does not know that the player wrote the book (92).** He is told "Nothing I believe settles it. I must judge the book by its arguments", and may condemn his own commentary.
- **A player's own book can be banned without his hearing of the quarrel (111).** For the commentary on Ketuvim there was no letter and no notice before "Our Own Way" and "The Controversy Ends" on 2 January 1099. The quarrels over the Talmud commentary and the Diwan did ask him.
- **The ban does not show on the book (112).** Eight days after "pronounced Anathema" the library's card says Obscure. The Ledger has no Anathema heading, and lists neither the commentary on Ketuvim nor the one on Nevi'im.
- **The commentary on the Talmud stood still for seven years (128).** January 1099 and December 1105 both show score 64 of 70 and "Cited 2 / 3". The cause is not known.
- **An attempt to murder the endorsed successor has no event (103).** Machla, the leader's daughter, tried to kill Ovadya in the leader's own community, and only the notice "Relations Damaged" told of it.
- **Calls for help are easy to lose, and the loss is laid at the player's door (100, 126).** An appeal is a notice and a pin on the map, with no pause. Gerona's letter was gone after ten weeks, and nothing said that it had lapsed; Palermo's says "within the year". "Died in Captivity" (13 July 1104) then says "we never wrote back", without saying who Yochanan was, or where.
- **"The Gold Comes Home" gives no reason (120).** The gift for Auxerre came back within about a month as "no longer needed there", six weeks after the attack (`kehillah_ap_too_late_title`, `common/scripted_effects/kehillah_mutual_aid_effects.txt` line 1098).
- **The king is "Protective" while he turns on the Jews (119, 130).** In June 1102 he abolished the office of head of the Jews, restricted settlement and cut two charters, and the Realm window still gave his outlook as "Protective · Protector". It said the same after the decree of 1105.
- **The silver against a decree comes from the leader's own purse (129).** Answer the Decree says "You do not have 30 gold" while the chest holds 240. A community's leader has 0 to 9 gold for decades.
- **"We have no scribe of our own" in A Book on Loan, for the third time (95),** while Avraham Frankfurter is the Sofer and there is a Sofer's Room.
- **A ruling's kind changes between the option and the verdict (84).** The tooltip of "Cite Shlomo's Commentary on the Talmud" says "A Conciliatory ruling", and the verdict says "innovative".
- **The sources offered at the Bet Din do not fit the cases (94, 108, 123).** A man who has written the commentary on the whole Talmud is told "I have read no book that treats this matter" (taxes and communal offices). A captive's ransom is rested on Berakhot, though the law is in Gittin, and other cases get rulings on Trade and on Inheritance.
- **The wrong people are cast in cases and events (90, 96, 105, 110, 117, 122, 124, 127).** One man is the defendant in two of three cases on one day. The partner of a cloth seller is a reigning duchess. A judge and the man who lost his house are both called Avraham, and so are the baby and the Shtadlan both Yefet. Gidon Trier "has not married" five weeks after the court shunned him until he divorced his wife. A sage passing through is the guest of a ruler in India. Ovadya's children are named after their mother.
- **Two books by the same author cannot be told apart (98).** The library cuts "The Commentary of Shlomo ..." for both the Prophets and the Writings, and calls both "Torah Commentary".
- **The Ledger's texts (88, 113, 114).** "Moved lately" runs out of the window over the map and names works that have not moved. The conditions for the next standing have no tick or cross, so a living author reads "Its author has died" about himself.
- **The receiver of a gift cannot be chosen (101), and the card then says "No other known community holds this work" (89),** though the community that received it has it.
- **Gather the Responsa shows an empty Effects box (106),** although it gives 350 prestige and 275 piety.
- **Texts repeat word for word (102, 109, 121).** A Share of the Wall came again five years after the wall was finished. News from the Kehillah of Auxerre came twice, and the second time the help no longer counts and nothing says so. The quarrel over the Diwan of Solomon ibn Gabirol was announced as over and opened again a year later.
- **Small things.** The insight on Nevi'im calls the prophet Nathan "Rabbi Nathan" (85). "Objections in the Margins" shows no odds, though "Gaps in My Sources" now does (87). "Send it to Dina, my dear friend" of his wife (97). "The Ruler Grows Colder" cuts off its reason, and Gerona is also written Girona (99). The dead Rebbetzin is "Rav Dina" (115). Machla wears a cross (104). "The Orphan's Trade" does not know that the court gave the boy to his aunt (107). A man from Yemen on the way to market goes a day out of his way to Troyes (116). The Community Frays says two families have left, while the count is three higher than in 1102 (131). "Meir ben Samuel ben Samuel" (132). Speyer "held against the armed host", and no notice had told of a host (133). Base game: "Reverend father!" in Coveted Literature (86), and a seneschal as cook in Alone in the Kitchen (125). Log: "Object of type 'character' is not valid for 'KehillahSeferWorkName'" again (118, 134), `kehillah_bet_din_benches_events.txt` line 446 through `kehillah_bet_din_scripted_effects.txt` line 3885, and a missing picture `gfx/interface/icons/situation_types/.dds` three times (134).

### Corrections for the guide pages, from Rashi, chapter 3

Applied on 26 December, each checked against the script first (`writing.html`, `library.html`, `contracts.html`, `crises.html`, `succession.html`, `rites.html`, `hosts.html`, `interface.html`). Where the script said something else than the note, the guide follows the script:

- A commentary on the Prophets or the Writings asks for Learned in one way of reading when the rite esteems no such book yet; Targum Jonathan and Sefer ha-Shorashim are demands of the famous historical work, not of a better tier.
- The last condition for Authoritative goes by the book's field: cited in rulings for law and Talmud, preached from for a commentary on Scripture, minds changed for a book of thought.
- A call for help waits up to a year, and goes sooner when others meet the need or the captive dies.
- "The second help only wins friendship" has no rule behind it: help counts only while the agitation lasts.
- "Our Own Way" goes to the most learned defender of the book, who need not be its author.
- The office of head of the Jews ends, and every charter is rewritten, when the realm's law falls to Restricted.
- Figures of this one campaign (350 prestige, 3 of 100, a danger of 1%) were left out of the guide.

The notes as the player made them:

- "Talmudics 1 of 2" could hide an idea in the second place (fault 83, mended). The journal says that both places must be free before a success in Iyyun can bring the idea for the whole Talmud. By the script one free place is enough: the idea goes into the first place if it is free and otherwise into the second (`kehillah_writing_spark_generated_effects.txt`, the store rule after `kehillah_spark_measure_effect`). The play page says so.
- The idea for the whole Talmud is a chance of 40% at a success in Iyyun on the Talmud, once three orders are at Learned. Each order gives at most as many tries as it has steps, so the chances run out.
- A commentary on the Prophets asks for Learned in Peshat on Nevi'im. The better tiers also ask for Targum Jonathan and Sefer ha-Shorashim.
- From Esteemed to Authoritative a book needs a score of 70, thirty years, a dead author and three citations. The Ledger's card lists them, and "In other rites" shows its standing everywhere. (The card of the Torah commentary asks for three sermons, "Preached 2 / 3", in place of citations.)
- After a commentary is finished, Gather the Responsa can be done again: 350 prestige and 275 piety. The gift of a book (Donate) goes to a community that the game chooses.
- The menorah on any ruler's character window opens the Communities window for that realm: each community's danger, its charter and the news of the last ten years.
- A call for help after an attack is a contract: a pin on the map, and a share to choose or "all that is needed". It is open for weeks, not a year, and the money can come back ("The Gold Comes Home"). Unanswered calls for captives can end in the captive's death.
- "News from the Kehillah of ..." comes when a neighbour is accused. The first help adds 3 of 100 toward Spared; the second time it only wins the leader's friendship. A nearby community can follow the crisis window but has no action in it.
- The danger tooltip in 1096 lists the faith on crusade (+15) and what its preachers left behind (+9) beside wealth, prominence, charter, walls and the Shtadlan.
- In this campaign the crusade of 1096 struck Béziers and Gerona and left the Rhine alone. (The journal's list adds Palermo, which was attacked in April 1097.)
- The score of a candidate for the succession: Learning first (up to 96 here), the endorsement 30, an office 25, Stewardship 20, a record in the Talmud 20, a rabbi 15, a son of the leader 15, and about 10 each for the board's regard, piety, age and being a member of the community.
- When a book of the leader's own is put under the ban, "Our Own Way" offers him to found a rite of his own over it, or to submit.
- Withering Mind can take three quarters of a leader's skills within eight years. He still leads, and the Bet Din and Stability suffer for it. Convene the court yearly, or stand down in time.
- A king who grows colder can end the office of head of the Jews, restrict settlement and put Royal Appeal in the charters of communities that were not attacked.

## Rashi at Troyes, chapter 4: the last years and the handover

Wiki page: `docs/wiki/pages/play-rashi.html`, the same page as chapters 1 to 3, from "January 1106: the king calls our bluff" on. After Rashi's death it is told by Rav Ovadya.

- **Played:** 26 December 2026, 7 January 1106 to 23 September 1110, on commit `65aac633`, with no reload. Saves `rashi-1106-to-auxerre`, `rashi-1107-the-skull`, `rashi-1108-close-to-the-end`, `rashi-1109-infirm`, `rashi-1109-ovadya` (the day of the death) and `rashi-1110-ovadya` (the end). 26 pictures kept, besides those of faults and repairs; 20 used. The campaign is finished.
- **Outcome:** the king did not believe the threat to leave (34%), and the Servants' Decree was enforced on 17 April 1106. The synod at Auxerre carried its question by seven to one on 2 March 1106: Minhag Ashkenaz dropped Asceticism and took Religious Legal Pronouncements. The court sat in July 1106 (an adequate docket, the pressure from 100% to 63%) and in December 1107, when Rashi, Incapable and with Learning 0, gave the only exceptional ruling of the campaign. Stability rose from Falling Apart to Settled by March 1108. Rashi died on 18 July 1109, aged 69, of a seizure, after 43 years. Ovadya Qalonimus, his endorsed son-in-law, took over; the charter, void that day, was sealed in his name on 21 July. He read both great commentaries and wrote a haskamah for each. On 23 September 1110 he is 55, with Learning 49. Affluence is Modest, Stability Settled and Greatness Far-Famed, with 9 families, the pressure on the court at 58% and danger at 1%. Both commentaries are Esteemed: the one on the Talmud needs ten more years for Authoritative, the one on the Torah one more sermon.
- **Systems seen working without the console:** a decree as a crisis, from proclamation to enforcement, with a threat that failed; a synod as a guest, from the invitation to the vote, and a core tenet of the rite changed by it; two sittings of the Bet Din, one of them under an Incapable leader, and an exceptional ruling; his own commentary cited, with the count of citations in the Ledger met; a courtyard added to the synagogue; a jurisdiction cut in 1102 given back by the king; "Know Thyself"; the end of a stipend granted three years before; death in office, the succession window and the handover to the endorsed candidate; the charter void and renewed; the bonus to Stability for a new leader; two sermons, one that failed and one that was heard; a sitting in Paris as a guest judge; lessons for a prince; the reading of a book written in play, "A Way of Reading" and "A Haskamah".
- **Not seen, and why:** a decree withdrawn or laid aside (the petition had failed, the silver was not there and the threat was not believed); a book at Authoritative (ten years short); a leader who stands down (he led to his death); an attack on Troyes (the danger stood at 1% at the end); "Announce a Revelation" (on offer to Ovadya, left alone).
- **What stopped play:** nothing.

**The logs**

- The logs are kept in `D:\ck3-letsplay\work\rashi4-error.log` and `rashi4-debug.log`. error.log gained 13,857 entries in four years and nine months.
- 7,655 of them came from the synod's question (`kehillah_sitting.0130`) while its window stood open: `kehillah_motion_triggers.txt` line 358 (5,919) and line 363 (1,736). The option triggers ask who brought the matter and who is accused, and each asks for a variable that a matter brought by nobody, or accusing nobody, does not have. This is the journal's fault 165. Mended after the sitting in `60d85e54` (xTiger: nothing new; not yet seen in a game).
- "What Shall I Study Next?" (fault 93 of chapter 3) wrote nothing in this sitting, and the flag-against-book comparison in the commentary measure fell from 879 entries to 64; the 64 that are left come from a book written on another book written in play, and are mended in the same commit, with a like comparison between an idea for a commentary on a commentary and the one already held (9 entries).

**The repairs**

- "What Shall I Study Next?" (93): mended. It was opened on 23 November 1109 and on 30 March 1110, with no new line in the log after ten seconds either time.
- The second place for inspirations (83): mended. For Rashi on 12 July 1106 the page said "3 of 6" and drew every idea on its own card; for Ovadya on 18 July 1109 it said "2 of 6" and drew two cards. A small rest: for Rashi the empty place, "No inspiration yet", stood above the filled one.
- Not asked for, but seen: the commentary on the Talmud, which had stood at "Cited 2 / 3" for seven years (128), had its third citation after the sitting of July 1106.

### Faults found as Rashi, chapter 4

The numbers are the journal's. Except for 165 and part of 166 (see The logs), all are open.

- **The death of the leader has no event (150).** The succession window names the heir, and then come a banner and eight notices about laws and budgets. There is no funeral, no eulogy, no letter and no mourning in the community, for a man of Far-Famed Greatness with two great commentaries.
- **The notices of that day tell of changes that did not happen (151).** "Law Removed: Salary Budget Allocation 35% / Military Budget Allocation 55% is no longer valid", "Son is Losing Kehillah of Troyes", and "New Dayyan" for Yehonatan, who had been Dayyan for ten years.
- **An Incapable leader goes on as before (145).** Every skill was 0. There was no regent and no notice in plain words. He convened the Bet Din and presided over it, while Learn Torah, Tzedakah, Ask Around and Send Out Settlers were grey. "The Community Chest" still asked him for new allocations.
- **An answer to a decree that has been used stays in the list (135).** Yefet's petition looks like the others, has no tooltip, does nothing when pressed and does not say why.
- **The crisis window mixes its sides (136).** After the threat failed, "Catalysts towards Enforced" listed what pushes toward Withdrawn. No notice says that the bluff was called.
- **"The Decree Is Enforced" says "No immediate effects" (137),** although Stability takes a major blow, Affluence gets "The lord's decrees keep us from trade" and danger rises by 3. The new cause under Stability has no words, only an arrow and "(major)" (138).
- **Costs fall on the leader's own purse (139, 141).** "After the Decree" costs 25 gold of his own (he had 4, the chest 219), and the decision was gone after a month without a word. "The Community Pays", in the case of the priest's portions, says that the chest pays and takes 10 from the leader, into debt.
- **The Bet Din cannot sit while a decree is open (140),** although nobody is attacking. The decision says only "You do not fulfill all the requirements"; the activity prints "The community is not in crisis" as the unmet line.
- **"Its author has died" never leaves the Ledger's card (152).** It stands under "Next: Authoritative" a year after his death, in the same colour as the conditions that are missing, while every other line disappears when it is met.
- **A new leader who is away from home is not told so (154).** Ovadya took over while a guest in Paris. "Convene the Bet Din" was grey with "You do not fulfill all the requirements", yet he could preach in Troyes that day and open a book of its library.
- **The new leader's study partner was a Christian bishop (153).** "Suffragan Bishop Yehoshua" of Geisenhausen had converted, and the partnership did not end until Ovadya became leader.
- **A sermon ignores the preacher's Learning (156).** With Learning 43 it stood at 7% moved, 16% heard and 77% flat; only Diplomacy and the ways of reading count. The preacher cannot choose what he quotes, although the Ledger asks for "Preached 2 / 3".
- **"Announce a Revelation" is offered to any leader with Learning 12 and Devotion 2 (155),** with an alert that does not go away.
- **A guest judge never hears a verdict (162).** He votes three times, and the next case simply opens.
- **The office of Rosh Yeshiva was filled by the game while the alert asked for a choice (158),** with no notice.
- **A king's request lapses unseen (148).** King Henri's "A Translation" cost 5 opinion; only a pin on the map and a notice had shown it.
- **Log, items that repeat (166).** `kehillah_commentary_use_generated_effects.txt` line 44 by way of `kehillah_din_citation_effects.txt` line 64 (64); `kehillah_din_argument_effects.txt` lines 41 to 43 (23 each); `kehillah_bet_din_benches_events.txt` line 446 (23); `kehillah_bet_din_scripted_effects.txt` line 3885 (17); `kehillah_bet_din_ai_events.txt` line 56 (12); "Object of type 'landed_title' is not valid for 'KehillahBookMatter'" and "'KehillahBookKind'" (once each, on opening Learn Torah).
- **Small things.** Citing his own commentary is offered as "Conciliatory" and the verdict calls it "innovative", again (142). "A Share of the Wall" came for the third and fourth time (143). A man from Basra goes to the Land of Israel by way of Troyes (144). The Affluence tooltip says "Our trades are thriving" and "Business is poor" together (146). The king's outlook stayed "Protective" through the whole decree (147). "A New Sefer" stops the clock five times a year or more (149). The sermon's requirement says a year, its effect 6 months (157). "Reading Completed" for the Talmud commentary says "you" in the middle of "I" (159). "You lost the Religious Scholar Trait" came without a reason (160). "What Shall I Study Next?" offered only Targum Onkelos, twice (161). The piety in the tooltip of "Never mind" in "Interpreting The Torah" has a cross for its icon (164). Base game: "My Beloved Daughter" reached a rabbi (163).

### Corrections for the guide pages, from Rashi, chapter 4

Applied on 26 December, each checked against the script first (`crises.html`, `institutions.html`, `bet-din.html`, `succession.html`, `library.html`, `scholarship.html`). Where the script said something else than the note, the guide follows the script:

- A decree: silver and a believed threat fill Laid aside, not Withdrawn; silver is worth 55 when the town's merchants pressed for the decree; a refused petition gives 10 toward Enforced; the clerks add at least 4 a month (`kehillah_decree_values.txt`).
- A synod: a carried tenet changes the rite's readings at once, not from the next 2 January; the notice of that day was not traced.
- The pressure on the court: ten families alone add about 16% a year; the 20% seen in play fits quarrelsome heads of families.
- That the officers stay under a new leader rests on play; no script was found that carries them over.

The notes as the player made them:

- A decree of the lord: each answer can be given once. The Shtadlan's petition is worth 35 toward Withdrawn, the petition of the communities 30, silver 40 (30 gold of the leader's own purse); a threat brings 45 or costs 20. After 120 days the decree is settled by whichever side leads. If it is enforced, "After the Decree" is open for about a month. The Bet Din cannot sit until the crisis is over.
- A synod of another community: the invitation comes as an alert at the top. One question, one conversation on the benches, one vote. A tenet that is voted in changes which readings the rite favours from the next 2 January.
- In a ruling, the depth of what a judge has studied does not go down with his skills. A judge with Learning 0 and forty years of study still has "There is another way to read this" at 55%, 17 of them for an exceptional ruling; a judge with Learning 46 and few books has 70% and no chance of one.
- When a leader dies the game goes on as the candidate with the highest score. The charter is void on that day and was sealed again three days later. The new leader gets a major bonus to Stability. The library, the chest, the buildings and the offices stay; the purse, piety, prestige, focus, inspirations and what he has read are the new leader's own.
- An heir with a high Learning need not have read much. Let him study the community's own books before he takes over: a scholar who has read a work can write a haskamah for it, which raises its standing.
- For Authoritative a book needs a score of 70, 30 years, a dead author, three citations and, for a commentary on the Torah, three sermons that quote it. (Chapter 3's check against the script says that the last condition goes by the book's field: citations for Talmud and law, sermons for Scripture.)
- After reading a commentary the leader may take the tenet behind its way of reading as his personal tenet, and that reading is then favoured for him.
- One adequate docket took the pressure on the court from 100% to 63%. With ten families it grows by about 20% a year.

## David ben Hezekiah, chapter 3: the second attempt

Wiki page: `docs/wiki/pages/play-exilarch.html`, the same page as chapters 1 and 2, from "28 October 1079: a second attempt".

- **Played** on 26 December 2026, 28 October 1079 to 19 June 1091, on mod commit `60d85e54`, straight through from the end of chapter 2. Nothing was replayed or reloaded. Saves `exilarch-1084-the-sultan`, `exilarch-1088-before-the-war`, `exilarch-1091-tiberias-gate` (6 March 1091, 40 gold, the founding decision open) and `exilarch-1091-settled` (the end, and the place to go on from). 43 pictures kept, 35 used.
- **Outcome:** a second defeat, and then a community. He made the camp Swords-for-Hire, bought onagers, and lost his first army in the marshes at Al-Qatr in December 1080 on a contract worth 26 gold. By December 1082 he had 632 men again. By February 1083 Tiberias was under Caliph al-Mustansir. Sultan Alp Arslan refused to sponsor the invasion on 21 July 1084 (-14) and agreed in October 1087 (+7), for 750 prestige. David's son and heir Hezekiah was murdered by the champion Ibrahim on 28 April 1088. War for Tiberias was declared on 22 May 1088, for 225 prestige, with 642 men and 900 of the sultan's. He lost at Baalbek, Zaiza and Madyan. Two hired bands (70 and 38 gold) did not reach him: one was at sea, and the other besieged Tiberias alone and was destroyed. He surrendered on 15 October 1089, for 150 prestige and his last 6 gold. Losses: 2,400 against 2,300. No engine reached the walls. He put his name forward at Damascus (255 prestige, first of 21), earned 31 gold at Acre, asked its sheikh for 10 more, and founded the Kehillah of Tiberias on 6 March 1091. On 19 June 1091 he is 61, with Fragile Bones and not in good health, Parnas under Sultan al-Mustansir II of Syria (opinion +79). Purse 0, chest 21, 1,414 prestige, 2,270 piety, 538 soldiers, 46 people of the camp, five buildings, a full council. Hasdai ibn Shaprut is first in line and his daughter Elisheva fifth.
- **Systems seen working without the console:** letters from communities that ask a wanderer to stand for the seat, declined and accepted; Choosing a Successor and a name put forward from the road; Seek a Seat's list of communities; A Visit to the Kehillah, with a household recruited at Isfahan; Found a Jewish Community from the road, with the followers, the soldiers and the new Quarter; the first charter of a Muslim host; the council filled from the camp; a sermon by the Dayyan on the peace of the city, and the visit of the lord's steward; the search for leaven before Passover; The Seat by the Ark. From the base game, played by a Jewish adventurer: a camp purpose, siege weapons, contracts of several kinds, requests for gold to patrons, an invasion sponsored by a sultan, a war against a top lord with allies, hired adventurer bands and a surrender.
- **Not seen, and why:** a won war and land in Israel (he lost); a siege with his own engines (they never reached the walls); a rising, the messianic mission, the holy war for a holy site and the Sanhedrin (not tried in this chapter); David's death and what follows it (he is alive); what happens to Tiberias if Damascus falls to him (Parnas Shmuel is ill but alive); a check of "Where I Stand" (no synod, council of the rite or vote of rabbis came).
- **What stopped play:** nothing.

**The logs**

- The logs are kept in `D:\ck3-letsplay\work\exilarch3-error.log` and `exilarch3-debug.log`. error.log gained 12,250 entries in eleven years and eight months.
- 6,351 of them came from the letter that asks a man to stand for a community's seat ("A Letter from the Kehillah of ...", `kehillah_candidacy_events.txt` line 160) while it stood open: `kehillah_candidacy_triggers.txt` line 14 reads a variable that is not set. This is the journal's fault 65. Mended in `81c7e32e` (xTiger: nothing new; not yet seen in a game): the trigger compares only when the variable is there.
- `kehillah_seek_seat_effects.txt` line 58, by way of `kehillah_candidacy_events.txt` lines 126 and 326: 120 entries, written while the tooltip of the option that opens the letter is built. Mended in the same commit.

### Faults found as David, chapter 3

The numbers are the journal's. Fault 65 is mended (see The logs); the rest are open.

- **"A Letter from the Kehillah of ..." floods error.log while its window is open (65).** `kehillah_cand_declared_for_trigger` (`common/scripted_triggers/kehillah_candidacy_triggers.txt` line 14), called from an option's trigger in `kehillah_candidacy.0001` (`events/kehillah_candidacy_events.txt` line 160), reads `kehillah_candidacy_target` when it is not set. The immediate of the same event (line 126), and `kehillah_sks_measure_effect` (`common/scripted_effects/kehillah_seek_seat_effects.txt` line 58) from `kehillah_candidacy.0040` (line 326), add about 60 entries each. See The logs.
- **The day of the founding looks like a loss (70).** A red banner says "No heir", and notices say "Daughter is Losing Kehillah of Tiberias" and "Daughter is Losing David's Wayfarers". No window marks the founding itself; the first is the charter, three days later. The line of succession exists (Hasdai, Zutra, Noa, Ima, Elisheva). Whether the game goes on after the founder's death was not played.
- **The window of Found a Jewish Community does not say what it does (69).** It lists only that the title is destroyed and that government and law change. It does not say that followers and soldiers come along, that the tents are lost, or that your child stops being your heir. Its picture is a swan boat with a king and a lady before a European castle.
- **The letters come too often and say the wrong thing (68).** About nine boards in four years (Isfahan, Nahavand, Constantinople, Sura, Pumbedita, Fustat, al-Gharbiya, Damascus and others) told a man who lives by war that they had heard of his learning. Fustat, the first community in the world, wrote in the middle of a battle. Each refusal pays 75 prestige, so they are also a small income.
- **The founder stays a candidate for another seat (74).** His name still stands at Damascus after he has founded a community of his own, and no window warned of it.
- **The founder keeps his mercenary army (73):** 538 men, among them 300 camel riders and 30 onagers. Perhaps meant, but no text says so.
- **Two texts assume an old community.** The first charter tells a community of three days "Your people have served the treasury well and kept the peace of the city" (71). "The Seat by the Ark", three months after the founding, speaks of a seat that "has stood empty since its owner died without sons" and of years that count; it needs a community of some age (72).
- **"A Letter from the The Kehillah of Pumbedita" (67),** in the title and in the text. The seat's own name already begins with "The": five community titles carry an article of their own (`d_kehillah_pumbedita_article`, and the same for Kaifeng, Orléans, Rouen and the Rodom traders), and every text that writes "the [title.GetName]" doubles it for them. The other communities have no such key.
- **A log line never prints its names (66):** "Could not find promote for 'kehillah_invite_seat'", in `KEHILLAH_CAND: [kehillah_invite_seat.GetName] sends for [kehillah_invite_candidate.GetName]`.
- **Small things.** Seek a Seat lists Baghdad and Granada with the same leader, Parnas Yitzhak, "in Wilayah of Garnatah" (75; chapter 2 found that Yitzhak holds both). "Choosing a Successor" has double spaces, and a tooltip writes "kehillah of Damascus" with a small k; "A Visit to the Kehillah of Isfahan" speaks of a gate and a courtyard in front of a throne hall (76). "A New Sefer" stopped the game at least eleven more times, several in the weeks of a battle (77).
- **Base game, not this mod's.** "You have gained a Excelled at Contract Hook"; Captain Robert's letter about his wages once asks for the debt to the Sons of Qutalmish, and its answer adds you to his Roll of Patrons twice (78). Hired bands do not follow the man who hired them: one sat at sea for months, the other besieged Tiberias alone without engines and was destroyed (79).

### Corrections for the guide pages, from David, chapter 3

Applied on 26 December to `founding.html` and `holidays.html`, each checked against the script first. Where the script differs from the note, the guide follows the script: only a lifestyle focus reserved for adventurers ends at the founding; the founder's child may still stand as a candidate; a sermon on the peace of the city gives the lord's opinion and a better outlook on the Jews, and Stability comes from any sermon that does not fall flat only where the rite holds Covenant Community or Communal Identity; the lord's steward comes only when the congregation is moved. "The five best of the camp stand at the top of each list" was not found in the script and was left out; the campaign's own figures (the 40 gold from one contract and one request, the troop counts) were left out as well. The player's notes were:

- `founding.html`: the founder needs 40 gold, ten Jewish followers, Learning 12 (or to be a rabbi), and a camp in a county that is at peace, has no community, has Prosperity 8 or more, and whose top lord lets Jews settle. For a player the rule "a community is near" in the tooltip does not apply. It works in Tiberias.
- `founding.html`: all followers, all soldiers, prestige and piety come along. The tents, the provisions, the camp's law and officers, and the wanderer's lifestyle focus are lost. The council must be filled at once; the five best of the camp stand at the top of each list.
- `founding.html`: the shortest way to the 40 gold is one contract (about 30) and then Make a Request, For Gold, to the same lord (100 prestige).
- The page on sermons (`holidays.html`): a sermon on the peace of the city, in the first week, raises Stability and the host's opinion, and the host's steward may come. The Dayyan can preach if the leader is no rabbi.
- A page on war, if there is one: an adventurer's sponsored invasion of one county brings the whole realm of its top lord, not the lord of the county. For Tiberias that was 1,541 against 3,800 in the first month, and 7,000 to 11,000 in the end.

## The king of France, 1178: a ruler who restricts and expels

Wiki page: `docs/wiki/pages/play-king.html`.

The counterpart of the first ruler's campaign. The player was asked beforehand to play the harder hand, so that the wiki shows what the mod does when a ruler takes from his Jewish communities, restricts them and expels them. The page reports the course and does not recommend it.

- **Played** on 26 December 2026, 1 October 1178 to 2 January 1188, on mod commit `81c7e32e`, straight through with no reload. Saves `host2-1178-start`, `host2-1179-paris-struck`, `host2-1184-before-the-ban`, `host2-1186-one-left` and `host2-1188-no-menorah` (the end). 45 pictures kept plus 4 of faults, 35 used, some of them cropped.
- **Outcome:** seven communities at the start, none at the end. King Louis VII raised the tribute of Paris to Heavy (150 prestige, -10 with every other leader), borrowed 85 from Narbonne and repaid 122, and lowered the law to Restricted on 22 November 1178. Crusaders struck Paris (August 1179) and Orléans (September 1179); he did not call his men, and both communities were destroyed early in 1180. He kept a second loan (45) as a gift, denounced a third (30) as usury, sealed the decree of the badge, and refused the petition for the baptized each time it came. He passed Jews Banned on 1 May 1184 for +50 piety. It had been open since 22 November 1183; the player let the clock run past the date. Three communities pleaded on 8 May; he kept Lunel's 56 gold and let the edict stand. Posquières, Troyes, Lunel and Narbonne left in 1185. Béziers stayed in defiance; Rav Aharon fled a failed arrest on 3 January 1186, Parnas Rava followed him, and the community was driven out later that year. From the communities the king kept 151 gold in nine years; his income was 31.8 a month before the ban and 31.6 after. At the end he is 68 and alive, with 3,244 gold and 1,833 piety.
- **Systems seen working without the console:** the starting policies of 1178 on the map (France, England, Castile and the Empire); the overview with seven communities; the powerful vassals' veto on the Status of the Jews, twice; Impose Contract Change; Ask the Community for Help, granted and refused; The Loan Arrives; Repay Loan; Denounce a Usurious Loan; the law's fall to Restricted and to Banned; a crusaders' crisis from the Sovereign's side; Order after the Unrest and The Agitator's Fate; A Petition for the Baptized; A Decree in My Name and its enforcement; A Plea from the Jews, with a ransom kept; the departures eleven to twelve months after the edict; a community in defiance, with grounds for arrest and the leader's flight; the map's memory of lost communities; the communities the exiles founded in Spain; a Jewish physician at a Christian court.
- **Not seen, and why:** a head of the Jews (the game offers the office only under Jews Favored); a change of king (Louis lived); Defend the Jews carried out (seen on the menu, not chosen); the departure notices of Lunel, Narbonne and Béziers; where the leaders of Troyes and Béziers went; a repeal of the edict (not chosen); calling communities back (the law could not reach Tolerated before May 1194).
- **What stopped play:** nothing.

**The logs**

- The logs are kept in `D:\ck3-letsplay\work\host2-error.log` and `host2-debug.log`. error.log gained 351 entries in nine years and three months of play, with no flood. None of the repeating ones comes from this mod's files. 75 of them, on 30 November 1186, are "Script system error!" with no source given.
- Three small ones do touch the mod:
  - The base game's `pam_valid_excommunication_target_trigger` (`common/scripted_triggers/pam_scripted_triggers.txt` line 4771, from `request_excommunication_interaction`) reads the capital province of a character who has none, when the king opens the menu of a community leader: 57 entries. It is the base game's trigger and the base game's interaction; open.
  - `kehillah_expulsion_depart_effect` (`common/scripted_effects/kehillah_expulsion_effects.txt` line 305) ends a journey whose Torah study then asks for `scope:owner.primary_title`: 6 entries. Mended in `ef443e02`, not yet seen in a game: `kehillah_study_torah_has_accessible_library_trigger` now asks whether the title is there before it reads its library.
  - `kehillah_found_community_here_effect` (`common/scripted_effects/kehillah_exiles_effects.txt` line 17) reaches the base game's `on_title_gain` without `scope:previous_holder`: 4 entries. Open.

### Faults found as the king of France

The numbers are the journal's. Faults 3, 23 and 24 were mended in `7de1e92c` (xTiger: nothing new) and seen working in the game the same day, from the saves `host2-1179-paris-struck` and `host2-1186-one-left`; the picture `D:\ck3-letsplay\shots\host2\faults\06-mended-charter-ended-and-orleans-gone.jpg` shows two of them. The rest are open.

- **The king is not told when a community of his is destroyed (3).** Paris, his capital, and Orléans were destroyed in January or February 1180 without an event, a notice or a line in Realm News. The only sign was the banner "The Old Host Charter Is Void" for Orléans, which speaks of a successor. **Mended:** when a community cannot rebuild after an attack, its sovereign now gets a notice, "The Jews of Orléans Are Gone" (`kehillah_crisis_tell_sovereign_gone_effect`, called from `kehillah_dissolve_community_effect`), in the same voice as the notices for the start of the unrest and the strike on the Quarter. Seen on 21 January 1180 in a replay. Realm News still has no line for it.
- **The crisis passes the king by (4).** Its start, the war and the striking of the Quarter are small notices, and the clock does not stop at any speed. The crisis window lists him as Sovereign with an empty Actions heading. The one thing he can do, Defend the Jews, is under "3 more..." on the parnas's own menu.
- **"The Jews Have Left" is an empty scroll (23).** It has a title and a portrait and no text, drops over whatever event is open, and is replaced within seconds, so two of four were seen. It is all the king is told of the expulsion he ordered. **Mended:** the text existed (`kehillah_expulsion_done_msg_desc`), but the message type `msg_kehillah_expulsion_done` printed effects only (`desc = event_message_effect` in `common/messages/kehillah_expulsion_messages.txt`). Every other message type of the mod was changed for the same fault on 2026-10-12; this file was missed. Seen in a replay on 24 April 1186: "Kehillah of Béziers has left your realm. What the community could not carry, and every debt owed to it, now belongs to the crown." It is still a scroll of a few seconds that drops over whatever is open.
- **"The Old Host Charter Is Void" follows it (24)** and speaks of a former leader, a successor and a new seal, about a community that has just been driven out (`kehillah_charter_lapsed_title`). **Mended:** `kehillah_dissolve_community_effect` marks the leader for a year before the community is taken apart, and the notice then reads "has ended. There is no community left to hold it" (`KehillahCharterLapsedTail`). Founding a new community removes the mark. Seen in a replay for Orléans.
- **Béziers was driven out in 1186 and no word of it was seen (34).** The menorah on the king's window disappears with the last community, and with it the only known way to the overview.
- **The king seals a charter for the community he has expelled (31).** "A Charter for My Jews" (`kehillah_settlement_conditions.0005`) came ten days after Parnas Rava took over Béziers, with the realm Banned and the edict in force.
- **A king who bans the Jews stays "Well-disposed" (25).** His outlook on the day is +29, with +14 for "their history with Jewish communities", after two loans kept, a badge, two communities destroyed and an edict. The good outlook also takes 10 off the Danger of the communities he is expelling.
- **"You are good to the Jews: +20" (15, 25)** still counts in Ask the Community for Help after the restriction, the gold kept, two Quarters struck and the ban.
- **The restriction and the ban are told to nobody (12, 26, 27).** No event, no notice, no line in Realm News and no change of opinion, though the law's tooltip says "The realm's communities hear of every change". The departures do not enter Realm News either; in January 1186 its latest line is the badge of 1181. The tooltip says that lowering the status earns piety, but not how much (50).
- **No list of answers to the edict (29).** Nothing told the king that Béziers had stayed when its year ran out, or that he had grounds for arrest.
- **One failed arrest ends the king's hold on a community in defiance (30).** The new leader of Béziers has no Imprison and no Tributary lines on his menu.
- **The charter window and the overview contradict each other on the first day (1).** The overview says Free to Build, Licensed Watch, Bet Din Discipline and Unrestricted Study; Impose Contract Change shows Forbidden, Disarmed, Local Court and Proscribed. From 4 October both agree. A ruler who changed a charter in the first three days would work from wrong terms.
- **The restriction raised a term (13).** Afterwards the charter window shows Security Recognized, where it was Licensed. The journal says the overview went on saying Licensed Communal Watch; the pictures show it reading Recognized in July 1179 and Licensed in October and December.
- **A preacher in prison goes on leading the host (6)** and starts new attacks (Orléans, Troyes). "The Agitator's Fate" then asks about him again, without the arrest option, as though he were free.
- **Building notices after the fire (5).** Four days after "Houses are burning" in Paris, eight green notices on one day say "Prayer Hall Constructed", "Cheder Constructed", "Jewish Dyeworks Constructed" and so on.
- **"The The" (7):** "Danger to the The Kehillah of Orléans" and "The danger to the The Kehillah of Orléans is over", the same cause as fault 67 of the Exilarch's third chapter. The pleas write the other names correctly.
- **"Denounce a Usurious Loan" begins with a blank (8)** where the creditor's name belongs, in the decision and in the alert. It is the base game's: its text reads a variable `loan_holder` on the borrower, which no base game script sets.
- **Order after the Unrest (9):** "Offer renewed protection in return for a payment" and "Forbid further disorder" both show "No immediate effects". The payment was 20 gold from Orléans and nothing from Paris and Troyes, and the king cannot know that beforehand.
- **"The usual interest" does not say how much (11).** It was 122 for 85; the king learns it after sealing.
- **The decree of the badge in the king's window (17, 18)** speaks in the community's voice ("We threatened to leave the realm, and the lord told us to go"), has an empty Actions heading, and is filed under Natural Disaster. An option's tooltip says "in the The community under the decree Region".
- **The badge is offered again (19)** nine months after it was enforced, for "every Jew of my lands", and refusing the second one costs 50 piety.
- **The petition for the baptized returns word for word (20)** in July 1180, July 1181, May 1183 and May 1184, the last time three weeks after Lunel was told that the edict stands. The first option's tooltip names one of the baptized and tells the king that he keeps a secret faith.
- **The three pleas come on one day (28),** one behind the other, and two of the three use the same words.
- **The law touches communities only, and nothing says so (33).** Jewish merchants still ask a king who has banned the Jews for leave to hunt, and he may appoint a Jewish steward.
- **No event looks back on the expulsion (36),** in the realm or at court, up to January 1188, and no vassal's opinion, county or income line mentions it.
- **Small things.** "Local lord: you, Well-disposed" and "Click to open you" in the overview (2). The Ask for Help window does not name the community that is asked (10). "You haven't asked them in the last year" is shown in red as an unmet requirement and reads as its opposite (14). Each crisis adds "Could not find texture gfx/interface/icons/situation_types/.dds" to error.log (16). "A Charter for My Jews", after a succession, does not say which community (21). A lender whom the king robbed still lends to him fifteen months later, at +4 (22). "Hears 1 communities, 0 of them Tense or worse" (32). A Sway scheme on a community leader runs on after he has been expelled and has settled in another kingdom (35).

### Corrections for the guide pages, from the king of France

Applied on 26 December to `hosts.html` (with a new short part, "When you ban the Jews"), `crises.html` and `founding.html`, each checked against the script first. Where the script differs from the note, the guide follows the script: a worse charter also costs 30 opinion with the leader concerned; a request is refused by the leader's opinion (above -30 for a ruler whose outlook is Well-disposed or Protective, above -10 for an Indifferent one), and this game's figures were left out; interest is a quarter at least, and more where the community has bankers or a pledge chest; Denounce a Usurious Loan needs a rite that forbids interest, a loan at interest and the clergy's support, once in ten years; the ruler's soldiers join a community's defense unasked only when it has won a promise of his men, which also corrects a lesson on `play-host.html`; a plea needs a Shtadlan and a ransom only gold; a repeal withdraws every edict in the realm and restarts the five years; and a community whose leader escapes arrest is not out of the ruler's reach, because the edict still runs and it is driven out within another year. The player's notes were:

- `hosts.html`: a ruler can appoint a head of the Jews only under Jews Favored; the page does not say so.
- `hosts.html`: a leader's bad opinion can make him refuse a request for help. A Christian king starts at -32 to -47, and needs more than -30 while his outlook is Well-disposed. One community can be asked once a year. A gift to a leader costs a king 150 and gives +23.
- `hosts.html`: a worse charter for one community costs 10 opinion with every other community leader in the realm, and 150 prestige. Keeping a loan costs 15 with every other, and 40 with the lender.
- `hosts.html`: Repay Loan and Denounce a Usurious Loan stand under Major Decisions, and only while a loan is owed.
- A king defends a community from its leader's menu (Diplomacy, "more", Defend the Jews), not from the crisis window.
- Interest was 43% on a loan of 85 and 50% on a loan of 30. Denouncing a loan costs 60 opinion with the lender alone and earns 50 piety.
- The ban needs Restricted for five years and no powerful vassal below 0. It earns the king 50 piety and costs nothing on the day.
- The pleas come a week after the edict, and only from communities with a Shtadlan as far as was seen. "Repeal the edict" sets the law back to Restricted at once, free, although the Laws tab is closed for five years. A ransom may be kept without repealing.
- The expelled leave eleven to twelve months after the edict. A community may stay in defiance: +15 Danger, and its leader can be arrested without tyranny. If he escapes, the community passes to his heir and is out of the king's reach.
- The Jewish Communities map remembers each lost community: the year, how it ended, and how long it stood.
- Jews at court (physician, merchants) are not touched by the ban.
- The way back is long: Banned to Restricted (100 piety, five years after the ban), and only the next step, Tolerated, lets new communities be founded. By law it takes ten years.
- The expelled leaders found new communities elsewhere: here in Viscaya, Salamanca and Plasencia within two years. They arrive with a chest.

## Rav Yahya of Lunel, 1184: the ban from the other side

Wiki page: `docs/wiki/pages/play-exile.html`.

The counterpart of the king's campaign: the edict of 1 May 1184 from the seat of a community leader, played twice from one save. In the first take he stays and waits for the king's answer; in the second he leaves. The takes are two answers to one edict and not one history.

- **Played** on 26 December 2026, both takes on mod commit `7de1e92c`, without the console.
  - *Setup.* The game continues the king's campaign from its save `host2-1184-before-the-ban`, which opens on 24 April 1184. Count Thibaut of Blois was won over again with 110 gold and a new contract, and the ban was passed as the king on 1 May. The player meant to take the seat of Rav Avraham of Posquières. Posquières and Troyes left on the same day, before the clock had moved, so the player took Rav Yahya of Lunel instead, with the game's own Switch Character. From then on the king was the computer's.
  - *First take, staying:* 24 April 1184 to 6 June 1185. Saves `exile-1184-the-edict` (1 May 1184, the change of seats), `exile-1184-the-ban-lifted` (8 May 1184) and `exile-1185-orvieto` (the end). 36 pictures kept and one of a fault.
  - *Second take, leaving:* 1 May 1184 to 26 January 1185, from `exile-1184-the-edict`, loaded again on purpose. Saves `exile2-1184-albenga` (the eve of the founding) and `exile2-1185-savona` (the end). 35 pictures kept (numbers 50 to 104).
  - Within each take no save was loaded again. The page uses 39 pictures, nine of them cropped. Six of the second take's pictures do not show what the journal's captions say, and were left out: 96, 99, 100, 101, 102 and 104.
- **Outcome, first take:** Lunel's ransom of 56 gold had been offered by the computer before the change of seats; Rav Yahya added the plea. On 8 May the king refused the plea, took the ransom and withdrew the ban for the whole realm; the law went back to Restricted. Lunel, Béziers and Narbonne stand in June 1185. Lunel has 116 gold in the chest, five families and a Danger still Perilous. The exiles of Troyes founded Pavia on 8 March 1185 (leader 131 gold in debt, chest empty) and those of Posquières founded Orvieto on 8 May 1185 (two gold in the chest).
- **Outcome, second take:** Rav Yahya left on 1 May 1184. The crown took 16 of 104 gold; 88 gold and forty followers went with him. The ban was withdrawn by 13 May, without Lunel's gold and without word to him. He founded the Kehillah of Savona, under Genoa, on 23 July 1184 for 4 gold, with 79 in the chest. On 26 January 1185 it has 331 gold, five families and 41 people, and is still Struggling. Rav Avraham and Rav Yitzhak are still on the road.
- **Systems seen working without the console:** Switch Character to a community leader; the edict of expulsion from the community's side; Answer the Edict, with a plea and a ransom answered separately; a repeal for the whole realm; Leave in Good Order; two communities of exiles led by the computer that settled again; the map's memory of lost communities; Petition the Host; a lord's request for a loan left unanswered; the petition for the baptized granted, with the Pope's letter and an arrest after it; A Person for the Court, for a fee; the wanderer's camp, provisions and travel; the map mode Status of the Jews; Found a Jewish Community at the exiles' price; the first charter by letter; the first council; Appeal for Communal Aid answered in full; the contract A Translation; Seek a Rabbi; the search for books; Yom Kippur in a new community; Demand Courtier refused.
- **Not seen, and why:** the pleas and the departure of Rav Avraham from the inside (he left before the seat could be taken); The Year Is Up, and hiding (the ban fell after eight days in the first take and by 13 May in the second); a favor spent on one more year or on a town; the king's answer to the ransom reaching an exile (it never came); a holiday other than Yom Kippur at Savona; what became of Lunel's sixteen books (none came along, and nothing was shown); a Bet Din at Savona (no judge).
- **What stopped play:** nothing stopped either take. The first could not take the seat it was meant to take.

**The logs**

- First take: no repeating `kehillah_` errors in play. Two entries, one for each founding by exiles: `scope:previous_holder trigger [ Failed context switch ]` in the game's `title_on_actions.txt` line 1395, called from `kehillah_exiles_effects.txt` line 17. One line near the edict, `gfx/interface/icons/situation_types/.dds` not found. Many lines "Object of type 'character' is not valid for 'KehillahFutureTitle_work_...'", seven for each book, all from loading. Changing seats added two lines of no weight.
- Second take: error.log reached its limit of 100,000 entries on 13 May 1184 and stopped (fault 19). It cannot say whether the founding of Savona wrote errors. The departure itself wrote none. After the repair below the founding was played once more from `exile2-1184-albenga`, in a game that was not kept: error.log gained no entry on the day (the log is kept as `D:\ck3-letsplay\work\exile-retest-error.log`).

### Faults found on the road from Lunel

The numbers are the journal's; 14 is the log, above. Faults 1 to 13 are from the first take and 15 to 28 from the second. Faults 19, 16 and 2 were mended in `ef443e02` (xTiger: nothing new); the rest are open.

- **Learn Torah floods error.log for an exile without a library (19).** Hovering over the grey row Learn Torah in the wanderer's decisions list wrote 95,059 entries in some seconds. All come from `kehillah_learn_torah_decisions.txt` line 159 (`kehillah_learn_torah_decision:is_valid_showing_failures_only`), through `kehillah_library_generated_triggers.txt` lines 624 to 667 (`kehillah_study_torah_has_readable_work_trigger`): "Event target link 'scope' returned an unset scope", "scope:selected_item trigger [ Failed context switch ]", "Undefined event target 'selected_item'". **Mended** in `ef443e02`: the decision's last condition asked every work of the catalogue about a library that had not been chosen, on each frame of the tooltip; it is now asked only once a library is chosen. The third red line of the same row was the raw key `kehillah_learn_torah_decision_no_item_selected` (16), a text the game expects of every decision with a list to choose from; it now reads "No library chosen". Seen in the game from `exile2-1184-albenga`: six seconds on the row, the tooltip with its three lines, and no new entry (picture `D:\ck3-letsplay\shots\exile\faults\19-mended-learn-torah-no-flood.jpg`). A community leader never met this, because his own library is always chosen for him.
- **Leaders leave at the moment the ban becomes law (1).** Posquières and Troyes were gone on 1 May 1184 before the clock had moved; in the king's own campaign they left after eleven or twelve months. In the script a computer leader chooses at once between plead 60, ransom 30, wait 20 and leave now 10. Rav Avraham was at sea at the time. A king cannot reckon on the year he has given, and a player cannot pass the ban and then take a seat of his choice.
- **Leaving dissolves the second marriage (15).** At the moment of Leave in Good Order: "Spouse Invalid: Your Faith or Culture's values mean that Sol is no longer your Spouse". She was pregnant. She could be married again at once, free, as a secondary wife.
- **An exile hears nothing of the repeal (20).** The ban that drove him out was withdrawn between 1 and 13 May 1184, with no notice and no letter. It can be seen only on the map mode Status of the Jews.
- **Nothing says what the king seized (18).** The decision says "a small share" with no figure, and no message follows. About 25 scrolls "Position Vacated" run one after the other, some minutes long, and hide the ones that matter (the charter is void, the title has changed).
- **An order for a building can wait for ever without a word (3).** "Queue Fortified Quarter" took the order and vanished. After two months nothing was paid or begun, and neither the building's window, the overview nor the Domain tab shows the order or the reason. The building needs a Captain of the Watch and two charter rights; which one was missing was not found out.
- **Plea refused and ransom accepted on the same day (4).** "The Jews of the Kehillah of Lunel must still leave" lay on the table under the scroll that says the ban is over.
- **"Answer the Edict" states its requirement the wrong way round (2).** The ticked line reads "The community has already pleaded and offered a ransom" when a ransom had been offered and no plea made (`kehillah_answer_edict_exhausted_tt`). In the event the ransom is closed with "You have not already offered a ransom against this edict", when it had been offered (`kehillah_exp_not_ransomed_tt`). **Mended** in `ef443e02`, not yet seen in a game: the first line said the opposite of what the decision tests, and now reads "The community can still plead or offer a ransom". The second was left: it is the game's usual form, a requirement stated and marked with a cross when it is not met.
- **"Living under King Louis VII", in Savona (22).** On the day of the founding and still on 1 August the foot of the Domain tab named the king of France, while the head of the same window named Gonfaloniere Edigio as suzerain. On 3 October it was right.
- **"It was founded by exiles who carried their books" (23),** says the Greatness column. They carried none: Lunel's sixteen stayed behind, and Savona began with seven basic ones. Every founding by exiles gets this line (`kehillah_exiles_effects.txt`, legacy kind 111).
- **The forgery comes before the dealer (24).** "A False Description" said that a manuscript supplied by Master Enrico was false; only the next window, "A Dealer in Books", brought Enrico in, and it said "The copies are sound". By the script it is one visit, told in the wrong order.
- **Seek a Rabbi offers the leader's own Gabbai (25).** "I wrote to other communities": the renowned scholar was Chananya, a member of the council, for 108 gold. "The student seeking a first post" was 56, married, and a gatekeeper in Alexandria. The tooltips say "Court Chaplain" where the rest says Dayyan.
- **Petition the Host shows a chance that is closed (29, found in the script after play).** After the repeal the task's tooltip gave 1.7% a month to raise the Status of the Jews. `task_kehillah_petition_host` (`common/council_tasks/kehillah_council_tasks.txt`) rolls that chance only when the realm's law is not within five years of its last change (`kehillah_policy_review_on_cooldown_trigger`) and the host's opinion of the leader is 0 or more; the tooltip has neither test. The repeal of 8 May 1184 was a change, so the Shtadlan sat at the court for a year for nothing.
- **Realm News does not know the ban (5).** In June 1185 the rows in view are the same as before 1 May 1184: no ban, no departures, no repeal.
- **A new community can start deep in debt (6).** Rav Yitzhak founded Pavia with -131 gold and an empty chest.
- **Small things.**
  - *First take.* The notice "Modified Subject Contract" with Count Thibaut was still on screen in Lunel after the change of seats (7). The king's letter says he "has run out of money" while he held roughly 1,450 to 1,650 gold (8). "Whom Do I Send?" offered two different men, both only "Chananya" (9). "A House and a Place at the Table" came about four weeks after the man was sent, twice, the second time after the king had complained of him (10). The Pope's letter in June and the bishops' in July say nearly the same; in November the king arrested the man he had pardoned, with only the plain notice and no reason (11). The banner for a new head of the Provençal culture came again and again, because the place passes between Yahya and Menahem of Narbonne (12). The alert "A Seat Will Soon Be Open" sends a rabbi of Lunel to Samarkand (13).
  - *Second take.* A raw key, `kehillah_learn_torah_decision_no_item_selected`, is the third red line of the grey row Learn Torah (16). "Rank Gained: You are now a mighty Rav" on the day he loses everything (17). "The The Exiles of Montpellier Salt Route has been dissolved"; the decision "The Jew Path — Ascension"; a swan boat and a castle as the picture of Found a Jewish Community; the decision "The Travels of Rav Yahya of The Exiles of Montpellier" runs under its picture (21). The Character Finder shows a living Yitzhak of 157, company physician of Master Yitzchak's company at Praha (26). On the Jewish Communities map only the barony where the community sits answers; the other baronies of Béziers and Carcassonne say "No Kehillah lives here" and, two lines below, "Established in 1066 (119 years old)", and the good tooltip shows raw numbers, 491 and 511 (27). The charter of 26 July praises people "useful to our realm and quiet in it" three days after they arrived; "1 years old"; "Stability is now Settled" though it was Settled before; Arrange Marriage lists men as wives for Rav Yahya, perhaps by a game rule (28).

### Corrections for the guide pages, from Lunel

Applied on 26 December to `crises.html`, `founding.html` (with a new short part, "The first weeks"), `quarter.html`, `council.html` and `economy.html`, each checked against the script first. Where the script differs from the note, the guide follows the script: the monthly chance of Petition the Host to raise the law is closed for five years after the law last changed and while the host's opinion of the leader is below 0, so the 1.7% shown after the repeal could not come true (fault 29, below); one envoy a year holds only for the January audience about the host's outlook; a ransom is a sum that grows with income plus a quarter of the Treasury; a favor helps only when the year is up, from the ruler who expels (one more year) or from a lord outside his realm (a town), and a favor from one of his vassals does neither; the charter by letter, and the bar on new buildings until it comes, hold under Christian and Muslim lords; an exile's price is a tenth of the usual one, 4 gold here; and the usual lifestyle focuses are closed to an adventurer by the base game, which is why the focus was lost twice. Left out as one game's events or the player's judgment: how long the computer's exiles took, the lifestyle focus cleared by changing seats, the second wife, the seven books and the three levels of a new community, and the advice to build a trade before the Prayer Hall. The player's notes:

- A community may leave on the very day of a ban. "Within a year" is the limit, not the date.
- The plea and the ransom are two petitions with two answers, and either can win. Lunel's ransom was 56 of its 103 gold.
- A repeal holds for the whole realm and brings the law back to Restricted. It does not bring back those who left, and under Restricted no new community may be founded.
- Petition the Host had a chance of 1.7% a month here to raise the law. A realm hears only one Jewish envoy a year.
- Exiles led by the computer took 10 and 12 months to found again, outside France, with 0 and 2 gold in the chest.
- Changing seats clears the lifestyle focus of the leader you take. Choose it again at once.
- A favor from a count is no shelter from the ban of the king above him. (The player's reading; not tested.)
- The last wall level (Fortified Quarter) needs a Captain of the Watch and charter rights. A queued order does not say that it is waiting for them.
- The ransom is only a promise. The gold is taken on the day the king answers, and a community that leaves before that day keeps it.
- Leave in Good Order takes 15% of the chest and the leader's purse together (16 of 104). No window gives the figure or reports it afterwards.
- What goes along: the rest of the gold, the families and most of the courtiers (forty people). What does not: the buildings, the charter, all the books, every office, the leader's lifestyle focus, and one or another courtier (here the Dayyan, who refuses an invitation).
- A second wife is no longer a wife after the departure. She can be married again at once, free of charge.
- A repeal reaches no exile. Look at the map mode Status of the Jews. After a repeal the realm is Restricted, so there is no way back.
- Founding by exiles costs 4 gold in place of 40. The conditions speak of ten followers, but what decides is the place: a lord at peace, Prosperity of at least 8, a law that is Tolerated or better, and no other community in the county.
- A new community has a Quarter of level 1 with five small buildings, seven books, no council, Stability Settled, Affluence Struggling and Greatness Little Known. The money that was carried goes into its chest.
- The charter arrives by letter three days later. Until then nothing can be built and nothing can be asked of the lord.
- The first weeks: council, focus, leadership style (the first choice is free), Appeal for Communal Aid. The appeal is open at once because of Struggling. It asked for 300 gold, all of which came within six months, and the greatest giver got a favor.
- Workshops give no work by themselves. The trade inside them does, and the building queue takes one thing at a time. Put the trade before the Prayer Hall.
- Other exiles may still be on the road after nine months, and their camps change (Rav Yitzhak's became Swords-for-Hire).
