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

