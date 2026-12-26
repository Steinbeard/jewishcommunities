# Let's-play run for the wiki, 25 and 26 December 2026

**Status: in progress (2026-12-25). Records campaigns played for the player wiki's "Let's play" pages, the faults they found, and what was fixed. Supersedes nothing. The wiki pages cite this note as their source.**

Daniel asked for let's-play guides made by really playing: Joseph ibn Naghrilla at Granada, Rashi at Troyes, David ben Hezekiah's road to the Exilarchate, and a non-Jewish ruler with Jewish communities. This note says how the campaigns were played, what each one covered, and every fault met on the way.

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
