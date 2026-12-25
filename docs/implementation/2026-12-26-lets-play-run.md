# Let's-play run for the wiki, 25 and 26 December 2026

**Status: in progress (2026-12-25). Records campaigns played for the player wiki's "Let's play" pages, the faults they found, and what was fixed. Supersedes nothing. The wiki pages cite this note as their source.**

Daniel asked for let's-play guides made by really playing: Joseph ibn Naghrilla at Granada, Rashi at Troyes, David ben Hezekiah's road to the Exilarchate, and a non-Jewish ruler with Jewish communities. This note says how the campaigns were played, what each one covered, and every fault met on the way.

## How the campaigns were played

- **A frozen copy of the mod.** The game read a `git archive` of one commit, kept outside the checkout (`D:\ck3-letsplay\mod`), so that other sessions' edits could not change a campaign in progress. Chapter 1 of Granada used commit `0c263d54`.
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

Fixed on 25 December (see the commit that adds this note's fix list):

| Fault | Fix |
|---|---|
| The contract "News of Another Lord" showed the raw key `task_contract_reward_effect_kehillah_ct_told_on_desc` under Potential Failures. | The key now exists (empty, like its neighbour; the effect's own first line is the heading). |
| "An Account of What Befell Us" began a sentence with a small letter: "the ruler forbade the recitations". | `kehillah_summary_emir_ban` capitalizes the name. |
| The Gatekeeper's description said he closes the gates "on Christian feast days", also in Granada. | Now "when there is trouble in the town". |
| "Chaviva has come from Kehillah of Jaén." | "from the Kehillah of ..." in both arrival texts. |
| Qasmuna, the emir's seneschal, belonged to vanilla's own Samuel ha-Nagid family, beside a dead second Yosef. The mod already retires vanilla's copies of Joseph, his wife and his son at game start, but had left her. | At game start she becomes the daughter of the mod's Samuel and joins his house (`kehillah_granada_duplicate_on_actions.txt`). To be looked at in a new Granada game. |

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

From play at Granada, to check against source before changing a page:

- `council.html` says new councillors start on Petition the Host. At Granada the Shtadlan started on Foreign Affairs.
- `interface.html`: the notice "An Appeal Is Waiting for an Answer" was not among the alerts while León's appeal stood unanswered.
- `crises.html`: "Only one task can run at a time, so start early." In play most answers settle at once. Only an answer that takes days fills the task slot, and all three tasks were used on one day. The page could also mention the vizier's own answers at Granada.
- `hosts.html`: the jizya share was 25% at Granada while a Nagid sat at court. Present a Gift is paid from the leader's own gold. When the lord dies, favors he owed die with him, the office at court is given anew, and the charter carries over.
- `bet-din.html`: "The court then hears one case a month." At Granada three cases were heard within a week.
- `community.html` or `getting-started.html`: most next buildings need a post filled first, so set Newcomers to Recruiting early.
- `contracts.html`: a loan at interest lowered the borrower's opinion.
