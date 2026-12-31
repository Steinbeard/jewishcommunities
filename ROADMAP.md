# Roadmap

**Beta 0.9.0 is PUBLIC on Steam since 2026-12-31, Daniel's go-ahead**, as an update of the [old item](https://steamcommunity.com/sharedfiles/filedetails/?id=3841299043) with its 151 subscribers, built from `ad0144e0` (tag `v0.9.0`). From now on an update there reaches players at once; [Publishing a release](docs/release/publishing.md) has the steps. **One crash is unexplained:** the first of six starts of the release build closed the game as Fez (1066) came on screen (access violation in a worker thread, `ck3.exe+0x252dd47`, no log line). An exact repeat and four other starts in 867, 1066 and 1178 were fine. Look for that address if players report a crash at the start. Booting and playing the release build found faults that are fixed here: vanilla props lost for every character, the Temple story that could not begin, computer-led courts without their quiet vote, 23 people of 1066 alive in 1178, church icons on six buildings, a white bookmark tab, and other languages losing vanilla's own texts. A campaign as the Rambam found more (the Raavad without a robe, blocked answers without a reason, a flood of errors when a leader dies in the aftermath of an attack); the small faults it left are [listed here](docs/implementation/2026-12-31-rambam-campaign-open-faults.md). **Left for Daniel:** the posts.

**The 1178 map, corrected, 2026-12-31, Daniel's request. No new xTiger reports but the usual naming tips; not played; needs a new game.** New in 1178: Trier, Metz, Würzburg, Frankfurt, Arles, Verona, Aden and Qus; Tiberias and Auxerre are back; Ascalon is led by a Rabbanite, with a Karaite at his side; Bari, razed in 1156, is gone. New in 1066: Trier and Regensburg. The Almohad towns are now said to be broken up by forced conversion, with some living as Jews in secret. [Sources, what was left out, and what to look at](docs/implementation/2026-12-31-the-1178-map.md).

**Every sitting of the Bet Din uses the case flow, and the old screens are gone, 2026-12-31, Daniel's request. In master. Played at Fustat in 1178 for the release (three cases, with a book cited), no xTiger errors of its own.** No console switch: Judgment, Bench and Verdict for the head, Judgment and Verdict for an ordinary or guest judge, and one hidden event a case for computer-led courts. The year's wait and the charter's limit on authority apply again. The 77 cases the court no longer drew keep their text in `scripts/kehillah_din_undrawn_cases.py`. Open: no case leads to a refusal or an appeal, though four effects promise fewer of them. [Note, with the list of what was removed and how to test](docs/implementation/2026-12-31-bet-din-case-flow-default.md).

**Smaller rewards for answering she'elot and for reading books, 2026-12-31, Daniel's request. No new xTiger reports; not played.** An answered letter pays 15 Prestige, or 30 from the sources and 15 more from a book you have read (it was 75, 150 and 75), and 1 Dayyanut experience when you answer it yourself. Finishing a book pays about a third of the Piety it did: 25 for an Authoritative one (was 75), 50 for the Torah (was 150). Steps of depth pay 15 Piety for each depth (was 25). [Numbers](docs/spec/2026-12-14-study-rework.md), in the addendum of this date.

**Lessons for a first crisis, for books and study, for a first Bet Din and for a first Yeshiva Visit, 2026-12-31, Daniel's request. One new xTiger warning, a false one; not played; needs a restart.** Four lessons open by themselves like the first steps: when your own community is first in danger (it opens the crisis window and names its parts), when a library or the Ledger of Sefarim is first on screen, when a court you convened is first seated, and when you first arrive on a Yeshiva Visit. The game shows one lesson at a time, so each waits while another is open. The Bet Din lesson was rewritten the same day for the case flow, in five pages. [Note, with nine things to check in play](docs/implementation/2026-12-31-crisis-and-sefer-lessons.md).

**Bookmark cards name the right rite, and the leaders wear hats, 2026-12-31, Daniel's request. Not seen in game; needs a restart.** Every Rabbinic card said Minhag Bavel; the rites in play were already right. [Note, with three things to look at](docs/implementation/2026-12-31-bookmark-rites-and-hats.md).

**The first steps of a Kehillah leader, and a quiet first year, 2026-12-30, Daniel's request. Played at Worms 1066 only; for Daniel to read.** The eight-page welcome is now a lesson that opens by itself and has the player choose a style, fill the council, order a building and open a book. Lords offer a player no work in the first year, and less after it (30 in 100 a quarter, was 40). [Note, with what to look at](docs/implementation/2026-12-30-first-steps-lesson.md).
**The Bet Din in large windows, with a closing screen that shows its reasons, 2026-12-30, Daniel's requests. On the branch `bet-din-court-polish`; no new xTiger reports; played in a test game; a second round the same evening (breakdowns in rows, Court Pressure in place of waiting cases) also played, except the last fix to an ordinary answer's Details; needs a restart.** Every screen of a sitting is one wide window with the bench at the right. A ruling eases the pressure on the court by a fixed amount (3, 7, 12, 18 or 25), changed only by the court's authority. Texts say tiers and strengths in words, with the numbers in the hovers. The closing shows bars for the court's authority and pressure, before and after, and its hovers name the ruling, the reading and the book behind each change. The windows also do much less work in each frame. Hovers show chances and final amounts first, and what they are made of under Details, as a total and rows that come to it. Seen: a whole sitting with the new flow, two ordinary ones, two that went badly; the benches and the guest judge's verdict only by script; a court that starts Ignored or Revered not seen. Also fixed: the study partner's help was worked out eleven times over, five times in every frame, on the map too. [Walk through, with what is still awkward](docs/testing/2026-12-30-bet-din-sitting-playthrough.md). [Note, with the figures](docs/implementation/2026-12-30-court-large-windows.md).
**Four numbers are no longer worked out every frame, 2026-12-30, Daniel's request. No real xTiger reports, not played or timed; needs a restart.** The danger chance, the chances in Learn Torah, the figures of the Economy tab and the Budgets window, and the options of the Talmud's trial. An audit put them at about 6, 70, 16 and 13 ms a frame. What is shown should be as before. The note lists what else was found, and how to avoid it in new windows and events. [Note, with six things to look at](docs/implementation/2026-12-30-per-frame-costs.md).

**The Ri is Rashi's great-grandson, and is called the Ri, 2026-12-30, Daniel's request. Not played; needs a new game.** His mother Hannah, daughter of Rashi's daughter Yocheved, is in the history files, and Rabbenu Tam is Yocheved's son, with his brothers Rashbam, Rivam and Solomon the grammarian. [Note](docs/implementation/2026-12-30-documented-pedigrees.md#the-ri-and-rashi-2026-12-30).

**The Bet Din case flow and the Dayyanut track, 2026-12-30, Daniel's request. In master since 2026-12-30, and the only way since 2026-12-31 (above). No new xTiger reports. Played in a test game; needs a restart.** It replaces the argument flow. The judge chooses the book he rests on, in a slot at the right with a list of what he has read and the topics each covers, and the answers it covers turn gold. What he has studied in that book acts: Aggadah reconciles the people in the case, Pesak builds the court's authority, and Iyyun gives experience in Dayyanut, a new track of the Rabbi trait. A well-known book strengthens the ruling; a little-known one pays the judge. The screens are large windows, and the bench at the right shows which answer each judge stands with, and the strength and style of his case; the chance to convince a colleague is one strength against the other, and the strongest case behind a ruling moves the docket's score. Two screens, or three when a colleague disagrees, for the forty cases of the draw, and only from the console: `event kehillah_din_flow_debug.1`. On the branch `bet-din-cases-draft`: text for all forty ([reading copy](docs/spec/2026-12-30-bet-din-case-drafts.md)), a second and a third screen that can be read without the one before, colleagues who answer by temperament, and an angered colleague who answers the argument that was made (tests pass, no new xTiger reports; not yet seen in the game). In every game: the Bet Din's Rabbi experience goes to Dayyanut, and the court's authority sets how much pressure on the court each ruling relieves, shown when a sitting opens and closes and in the domain view. [The rules, how to play it, and what to look at](docs/implementation/2026-12-30-bet-din-argument-flow.md).

**Visitors can help in a crisis, 2026-12-30, Daniel's request. Not played; needs a restart.** Jewish adventurers and merchants near a community in danger are listed in its crisis, get an alert, and can help once in each of its two stages by visiting. The visit's texts follow the cause, the stage and what came of the help. Not built: joining the war against the host, help after an attack. [Note, with eight things to look at](docs/implementation/2026-12-30-visitors-in-a-crisis.md).

**Minhag Ashkenaz and Minhag Sepharad can be founded in play, 2026-12-30, Daniel's request. No real xTiger reports, not played; needs a restart.** For starts before 1000: two major decisions, or each rite forms in its own time, with Hasdai ibn Shaprut (940-960) and Rabbenu Gershom (990-1000). Ashkenazi culture emerges before its rite or with it. [Note, with four things to check](docs/implementation/2026-12-30-founding-the-minhagim.md).

**Ten great works give their author a modifier of his own, and his house a smaller one, 2026-12-30, Daniel's request. No real xTiger reports, not played; needs a restart.** Among them the Kuzari, the Mishneh Torah, the Guide and the Zohar. Every other historical work now counts toward Posek, Darshan or Philosopher as an illustrious book, which closes the gap named in the entry on authors below. A dynasty legacy earned by writing waits. [The ten, and what to look at](docs/implementation/2026-12-30-author-modifiers.md#the-ten-great-works).

**Authors keep one modifier that grows with their books, 2026-12-30, Daniel's design. No real xTiger reports, not played; needs a restart.** *Posek*, *Darshan* and *Philosopher* join into one name as an author takes up new genres, scaled by how many books he wrote and how good they are. Historical great works don't count yet; their own modifiers and a dynasty legacy wait. [Note, with four things to look at](docs/implementation/2026-12-30-author-modifiers.md).

**Middle Eastern courtroom, 2026-12-31, Daniel's request. Not played; needs a restart.** Hearings outside Europe show a plastered alcove with the judges' divan, lattice cupboards and lattice light in place of the bare half-timbered one. See [court and synagogue rooms](docs/implementation/2026-12-27-court-and-synagogue-rooms.md).

**Interior of the Bet Din, 2026-12-30, Daniel's request. Not played; needs a restart.** European hearings show a furnished Rhineland courtroom with the judges' table closer to the viewer, a clerk's desk and a clear space for the characters. The picture follows the host's region, as in the activity window.

**Exterior of the Bet Din, 2026-12-30, Daniel's request. Not played; needs a restart.** The European sitting's activity window looks onto a Rhineland communal entrance courtyard, with outdoor light and ambience. The Middle Eastern activity background and the indoor hearing scenes remain unchanged.

**Communal taxes and study are merged modifiers, 2026-12-30, Daniel's request. One new xTiger report, a false one; not played; needs a restart.** One Communal Taxes modifier replaces the lines for each workplace, and six at most replace those for each book and reading. Skill totals are as before; study experience is now +3% in every lifestyle per level, was +5% in one. The rewards for writing a book come next. [Note, with six things to look at](docs/implementation/2026-12-30-merged-modifiers.md).

**Goods by region and alerts for errands, 2026-12-30, Daniel's request. Not played; needs a restart.** A community's trader offers furs, amber, sugar, incense, spices, silk or gems where the land yields them, else wool, each with its own price and risk. Alerts show where letters and goods have to go and by when, and a message says when time has run out. [Note, with six things to look at](docs/implementation/2026-12-30-goods-and-errand-alerts.md).

**Binyamin of Tudela is alive in 1178, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a new game.** He leads a small camp at Tudela, and his *Massa'ot* is still a finished book of 1173. History has him dead by 1175 at the latest; his later years are invented. [Note](docs/implementation/2026-12-13-historical-sefer-authors.md#binyamin-of-tudela-alive-in-1178-2026-12-30).

**Jewish merchants visit the quarter, 2026-12-30, Daniel's request. No new xTiger reports on our files, not played; needs a restart.** A Jewish trading company can call at a community from Visit Holding: the greeting, the leader's table, the synagogue, letters, and wool in larger lots. No provisions and no households. [Note, with six things to look at](docs/implementation/2026-12-30-merchants-visit-the-quarter.md).

**Visiting a community costs more, 2026-12-30, Daniel's request. Not played.** A household for the camp costs 75 gold in 1066, was 10; provisions in the quarter cost twice the town's price. [The prices](docs/implementation/2026-12-27-visit-greetings-and-home-offer.md#2-rewards).

**The other stories explain their steps and end in a reward too, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a restart.** Eldad's, Petahiah's and the Rambam's story windows now say what to do next, what follows, and which modifier finishing gives for life: *The Man from Dan*, *Traveler to Far Communities*, *The Great Eagle*. Rashi's window has the steps too, but keeps his rewards a surprise. [Numbers and what to look at](docs/implementation/2026-12-30-story-windows-and-rewards.md).

**David's story explains its steps and ends in a reward, 2026-12-30, Daniel's request. xTiger reports nothing on the touched files, not played; needs a restart.** The story window showed only a bar from 0 to 3. It now lists the three steps, says what to do for the one you are at, and names the reward: *Restorer of the Exilarchate*, for life. A David who is Exilarch already gets it at the next yearly check. [Note](docs/implementation/2026-12-16-david-exilarch-story.md#the-window-and-the-reward-2026-12-30).

**The Exilarchate restored: one large window, 2026-12-30, Daniel's request. Not played.** A week after the ruler agrees, *An Exilarch in Baghdad* takes the place of the old installation and of David's last event. Other communities now hear of it: their leaders welcome the Exilarch or resent him, and the window names them. [Who reacts, and what to look at](docs/implementation/2026-12-30-exilarchate-restored-one-window.md).

**A term at your own community's yeshiva lasts the term, 2026-12-30, Daniel's report. No new xTiger reports, not played.** It ended a day after it began, and a student already enrolled there could not begin another. Now it holds him as a yeshiva elsewhere does, and a next term is offered. [The note](docs/implementation/2026-12-29-yeshiva-visit-quiet-weeks-and-rosh.md).

**One Sanhedrin title, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a new game.** The Great Sanhedrin, held from Hillel to Gamaliel VI, is the one head-of-faith title of a restored Sanhedrin too. It stands beside an ordinary Kehillah, in history (Yavneh, Usha, Beit She'arim, Sepphoris, Tiberias) and in play. [Note, with test commands and steps](docs/implementation/2026-12-30-one-sanhedrin-title.md).

**Documented pedigrees, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a new game.** The Rambam's line goes back six generations beyond his father and the Patriarchs' to Hillel. Most Geonim and about twenty scholars have the fathers whom sources name; none is invented. [Note, with what was left out and five things to look at](docs/implementation/2026-12-30-documented-pedigrees.md).

**The 1178 Exilarch has his full pedigree, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a new game.** Shmuel of Mosul descends father by father from the Exilarch Josiah, and so from King David. Four men between are invented. Zakkai of Mosul is now his uncle and his rival David his cousin. [Note, with sources](docs/implementation/2026-12-30-samuel-of-mosul-pedigree.md).

**Claim the Leadership: one window and a reminder, 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a restart.** Asking for a seat and disputing it are one interaction, open to every adventurer with a claim. A refusal leads to an event where he can still dispute the seat. Alerts remind the player of the communities he can claim. [Note, with seven things to look at](docs/implementation/2026-12-30-claim-the-leadership.md).

**The books in "What Shall I Study Next?", 2026-12-30, Daniel's request. No new xTiger reports, not played; needs a restart.** The book just studied and the one suggested stand above the choices, each with its card on hover and a click to the Ledger. The event is now in the study. [Note](docs/implementation/2026-12-29-study-events-show-their-scheme.md).

**The leader of Sura in 1066 is Rav Netanel, not Gaon Sherira, 2026-12-30, Daniel's request. Not played.** He is invented, and his old name read as the real Sherira Gaon of Pumbedita. Sura's leaders in 1066 and 1178 are now styled Rav until the vacant seat is filled; Sura's historical Geonim, and any later Gaon, keep the style after death. The name needs a new game. Look at: Sura's leader in 1066 and 1178 (Rav), Amram in 867 (Gaon), and Sura's past leaders in the title history (Gaon).

**No "Completed" messages when a new leader's Quarter is rebuilt, 2026-12-30, Daniel's report. No xTiger problems beyond a known false positive, not played.** Taking over a community put up one message for every building the script restored. Buildings added by script (seeded, mended or rebuilt) are now silent; what you build yourself is still announced. This needed a copy of vanilla's `common/on_action/domicile_on_actions.txt`, because an on_action takes only one effect block.

**Winning a seat: two windows, not seven, 2026-12-30, Daniel's request. Not played.** Who wins a seat by a dispute, or is given it by its leader, meets his officers in *The Seat Is Mine* and then has his first Shabbat; the repeated announcements are gone. For David at Baghdad the Shabbat also brings up his father's office. [What went where, and what to look at](docs/implementation/2026-12-30-winning-a-seat-fewer-windows.md).

**A book's court topics where you look at your books, 2026-12-29, Daniel's request. No new xTiger reports, not played. In master since 2026-12-29.** The Learning window's Books tab and "Your study" in the Ledger's card now say what a book is "Cited at court on", each topic with its tooltip; books written in play have the line too, and a book no court cites has none. Open: a new book of law or responsa is cited on a whole order of the Mishnah besides its own topics, which the spec did not intend. [Note](docs/implementation/2026-12-29-court-topics-on-books.md).

**Seek New Books always lists our Sofer, 2026-12-29, Daniel's request. No new xTiger reports, not yet seen in game.** Without a Sofer's Room, or with nobody in the post, "Commission a book from our Sofer" is greyed out and says which is missing; it used to be hidden. Worms has the room, but its Sofer post was empty in two saves: the one staffing pass at the start fills the trades and most other offices first. That order is unchanged. [Spec addendum](docs/spec/2026-12-11-sofer-suggestions.md).

**The yeshiva visit: no empty banner, and the rosh teaches, 2026-12-29, Daniel's request. No new xTiger reports, not played.** A week without news no longer raises an empty banner titled "None", in any activity. A student who comes to a yeshiva with a book already open now gets its rosh as his teacher and a partner, and a monthly check fills an empty teacher's seat. [Cause and what to play](docs/implementation/2026-12-29-yeshiva-visit-quiet-weeks-and-rosh.md). **Semicha** now takes 30 points: 10 for each successful course at the yeshiva, 1 for each month there, no minimum of terms, and ordination within the month ([rule](docs/spec/2026-12-29-semicha-by-courses.md)).

**Seek New Books always lists our Sofer, 2026-12-29, Daniel's request. No new xTiger reports, not yet seen in game.** Without a Sofer's Room, or with nobody in the post, "Commission a book from our Sofer" is greyed out and says which is missing; it used to be hidden. Worms has the room, but its Sofer post was empty in two saves: hiring filled the trades and most other offices first and ran out of workers. The Sofer is now hired first, at the start and in later hiring, so another post may stay empty instead. [Spec addendum](docs/spec/2026-12-11-sofer-suggestions.md).

**Forced converts and the Jews, 2026-12-29, Daniel's request. No xTiger reports on the change, not played.** A Jew forced into Islam and the Jews now regard each other 40 better, as if the convert's rite had Jewish Syncretism. Converts to Christianity had this already, as Conversos. Asking a forced convert of your court to return can now be discovered for ten years, like a quiet return. [Note](docs/implementation/2026-12-06-apostasy.md).

**One window at a time when a book is finished, 2026-12-29, Daniel's request. No new xTiger reports, not played; needs a restart.** A book that teaches a way of reading asks about it in the result window itself, and a teacher's lesson or "A Scholar's Life" waits its turn. [Note](docs/implementation/2026-12-29-study-events-show-their-scheme.md).

**Three ways of arguing in the Bet Din, 2026-12-29, Daniel's request. In master since 2026-12-29 and played by Daniel that day; the follow-up Daniel asked for is in master since the same day. No new xTiger reports, the follow-up not played.** Each answer is argued from settled law, from another reading of the text, or as a practical arrangement. Pesak and codes carry the first, Iyyun and Aggadah the second, and Stewardship or Diplomacy, counted twice, the third, which cites no book. An answer's hover shows its real chance, every point that feeds it, and what the judge has not studied. The follow-up: each case has one answer for each skill again, study of the other kind counts by half, and the hover reads in one order. A judge has one screen now: choosing an answer cites the book its hover names, and the choice of a source is gone, the lesser book with it. [What a player sees, the numbers, the 120 answers, and what to test](docs/implementation/2026-12-29-bet-din-ways-of-arguing.md).

**Working through a library, 2026-12-30, Daniel's request. No xTiger reports on the change, study tests pass, not played; needs a restart.** "What Shall I Study Next?" offers to read a library's unread books one after another. Each finished book then sends a message, and a window opens only when there is something to decide. The decision "Choose My Own Books" ends it. [What it does and what to look at](docs/implementation/2026-12-30-work-through-a-library.md).

**Books are read faster, along a curve, 2026-12-29, Daniel's request. Lengthened 2026-12-30 after he played it and had to choose a book too often; the new lengths are not played and need a restart.** A course takes about 180 days at 5 Learning, 126 at 10, 74 at 20 and 55 at 30, a few more at greater depth, and never under 42. Bonuses from perks, visits and teachers are smaller to match. [The curve and what to look at](docs/implementation/2026-12-29-study-pace.md).

**No paying twice for a book being copied, 2026-12-29, Daniel's request. No xTiger reports on the touched files, not played.** A dealer's Buy option is locked while that book is being copied for the library or is on its way, and dealers no longer bring such a book. If another copy still gets there first, the event is called "A Second Copy" and says the new one is put away. The locked options for a visiting dealer, the search fee and a book's price now give their reason in words; the first had shown a raw variable check.

**Bet Din choices that matter, 2026-12-29, approved by Daniel. No new xTiger reports, not played.** Each answer in a case rests on a topic, so what you have studied favors one answer over another, and its hover says by how much and what the ruling would do. A judge who persuades sways those who speak after him, and the verdict says who followed whom. A book's hover counts the rulings it carried. [Numbers, the forty cases' topics, and what to test](docs/implementation/2026-12-29-bet-din-answer-topics-and-sway.md).

**Bet Din cases fit the community's tradition, 2026-12-29, Daniel's request. No new xTiger reports, not played.** Twelve cases that rest on Rabbinic law no longer come before Karaite, Samaritan or Beta Israel courts, and nine more are kept from one or two of those. A Karaite court has 28 cases, a Samaritan one 24, a Beta Israel one 21. [Note](docs/implementation/2026-12-29-whose-court-hears-a-case.md).

**Future Works shows who else has an inspiration, 2026-12-29, Daniel's request. No new xTiger reports, seen in game; the quills were moved a little afterwards.** A grey quill marks each kind of book another living scholar has in mind, and the kind's card names them, with where they are and how near they are to writing it. Record and what to check: [who else has an inspiration](docs/implementation/2026-12-24-books-as-objects.md#who-else-has-an-inspiration-2026-12-29).

**A change in the Status of the Jews is an event, 2026-12-29, Daniel's request. No new xTiger reports, not yet seen in game; needs a restart.** When a ruler eases or tightens the law, each player's community learns who moved him and why, what the law was and is, and which terms of its own charter changed, and can answer with a gift, thanks, or by opening its charter to ask for other terms. The laws of the realm now weigh on his answer to a petition over the charter. A ruler somebody plays is asked before a Shtadlan's petition changes his law. The old banner named no one and said wrongly that the charter stayed as it was. [What changed, and what to play](docs/implementation/2026-12-29-policy-change-event.md).

**Study events show their scheme, 2026-12-29, Daniel's request. No new xTiger reports; the result window is seen in game, the rest is not.** A course of study now ends in the game's large scheme window, with a banner for success or failure, the book, and whoever read with you. Scenes in the middle of a course carry a strip with the scheme's book, progress and chance. They take place in a study. A finished book, a siyum, semicha and the yeshiva examination also use the large window. [What changed, and what to look at](docs/implementation/2026-12-29-study-events-show-their-scheme.md).

**The Quarter's entrance and the specialisation cards, 2026-12-29, Daniel's request. No new xTiger reports but unknown 1.21 trade tokens, not yet seen in game.** The entrance, gates and walls can no longer be demolished; their annexes still can. Every specialisation's card now names the goods it needs and makes, or what a builder does for the Quarter; the newer producers and workshops also get the older ones' small bonus on their own good (2 percent, then 4 more). The Dyers' card said dyes and now says textiles, which is what they make. Sixteen trades have icons in the older set's style. Specialisations cost 20 and 55 instead of 12 and 34, on values of their own (`kehillah_specialisation_cost_1` and `_2`). The Watch House, Strong Room and Refuge Tower now hang from the entrance and still need the gates (the Tower, the Quarter Wall): the game had refused them at load since the open entrance was added, because an annex must hang from a base building. Check at the next start that error.log no longer names them.

**A finished copy of a book, 2026-12-29, Daniel's request. No new xTiger reports, not yet seen in game.** "A New Sefer" now takes place in a study. Our Sofer brings the copy they wrote; a bought or distant copy has its own text; a flawed one is owned up to. The book is shown as in the news of new books, with its card on hover and a click to the Ledger. [What changed, and what to look at](docs/implementation/2026-12-29-new-sefer-event.md).

**Contracts: opinions in proportion and large windows, 2026-12-29, Daniel's request. No new xTiger reports; the large windows are played, the second round is not.** A remark to a lord now moves his opinion by 5 and a deed by 10, fading in two to four years; before, one course of lessons could swing it by 75 for decades. The scenes use the game's large window, as its own copying and teaching contracts do, with the people of the scene standing in it and a row that shows the part of the work. Ten unclear lines rewritten. Second round after Daniel played it: rare goods come from outside the lord's own lands, the payment knows whom we sent, and the icons are in one style. Third round: one contract for a lord at a time, and every contract event has an orange header, a sealed scroll and the contract's name in its title. [What changed, and what to look at](docs/implementation/2026-12-29-contracts-polish.md).

**Rashi's story opens his game, 2026-12-29, Daniel's request. Loads without errors, not yet seen from a new start.** "What I Brought Home from Worms" comes on the second day instead of the seventy-fifth, with his years on the Rhine, his mother and his daughter, and each choice now has its own effect for ten years. [What it does and what to look at](docs/implementation/2026-12-27-how-stories-open.md). Built the same day, not yet seen in game: a story in the journal with one scene for each commentary and a reward for both. Every community of his rite gets the two books, he is called Parshandata, and his house keeps a gift for learning. [The story and what to look at](docs/spec/2026-12-29-rashis-story.md).

**The study scheme no longer halves the frame rate, 2026-12-29, reported by Daniel. Played.** While you read a book the game worked out your chance several times a frame, about 5 ms each; it is now kept and worked out again when something changes. His save went from about 30 to 60 frames a second or more. [Cause, numbers and what is untested](docs/implementation/2026-12-29-study-scheme-frame-cost.md).

**One details page for a sefer, 2026-12-29, Daniel's suggestion. Played the same day; three faults found and fixed.** All details in the library opens the book in the Sefarim ledger, whose card now also has its living masters, the other libraries that hold it, donating a copy, and a reviewer's haskamah or cherem. The library's own crowded page is gone. [Note](docs/implementation/2026-12-23-sefarim-ledger-usability.md).

**Faith and position icons, 2026-12-29, Daniel's picks, not yet seen in game.** Nine new faith and rite icons carved like vanilla's (Bavel and Yerushalmi corrected to match), and a painted object for each of the 99 court positions in place of repeated art and line drawings. Notes: [faith icons](docs/implementation/2026-11-12-jewish-rite-icons-and-names.md), [position icons and checklist](docs/implementation/2026-12-29-position-icons.md).

**Decrees of a whole realm, 2026-12-28, approved by Daniel. No new linter findings, not played.** The badge, the ghiyar and the servants' decree are now laws of a realm: one crisis holds all its communities, one of them carries a common plea, and the ruler's one answer holds for all. A computer ruler rolls once a year; a player ruler passes the law on his laws tab. The Christian badge begins in 1215. A repeal reaches the whole realm. One town is expelled only when its own lord asks and there is a story behind it, and a community can buy leave to stay after the common plea fails. The Community Safety tab shows Danger as four pressures, the lord and one total. [How it works, every number, what to test, what is left](docs/implementation/2026-12-28-realm-wide-crises.md). *Later the same day: the mark and the servants' decree became two separate laws, each on or off, and one can be struck out without the other (not played).*
**A ruling in five steps, 2026-12-28, Daniel's decision. Built by reading only: not linted, not played.** A Bet Din ruling is weak, narrow, sound, strong or excellent, worth -1 to 3 points, and settles 5 to 50 percent of the waiting cases. Excellent needs all three judges persuaded, or two with an exceptional argument from a book. [Every number, where each step comes from, and what to test](docs/implementation/2026-12-28-five-step-ruling.md).

**Decrees of a whole realm, 2026-12-28, approved by Daniel. No new linter findings, not played.** The badge, the ghiyar and the servants' decree are now laws of a realm: one crisis holds all its communities, one of them carries a common plea, and the ruler's one answer holds for all. A computer ruler rolls once a year; a player ruler passes the law on his laws tab. The Christian badge begins in 1215. A repeal reaches the whole realm. One town is expelled only when its own lord asks and there is a story behind it, and a community can buy leave to stay after the common plea fails. The Community Safety tab shows Danger as four pressures, the lord and one total. [How it works, every number, what to test, what is left](docs/implementation/2026-12-28-realm-wide-crises.md).

**The lord of the town, and refuge with a priest, 2026-12-28, asked for by Daniel. Not linted, not played.** Under a decree of the realm a community may turn to its own lord, who may speak for it at court or look away in his own town. With an armed host coming it may ask the lord's priest for shelter as well as the lord, at the risk of broken doors or of being asked for its faith; and when a rising reaches the street the leader chooses a door before the blow. [How it works, the numbers, what to test](docs/implementation/2026-12-28-realm-wide-crises.md).

**Stability and Affluence, rebalanced, 2026-12-28, approved by Daniel. No new linter findings, not played.** In forty years without a player everything rose and nothing fell. Buildings and council now give about half, care follows the number of members, and eight things weigh on Stability while they last: a cold lord, a new lord, a new leader, an attack, decrees, crowding, different customs, fear. Affluence climbs more slowly, and deeds last longer. 1066 opens as before. A quarter wall now needs a charter that grants a walled quarter, and few charters do; nearly every community had a wall. Needs another run from 1066. [Tables, what to expect and what to measure](docs/implementation/2026-12-28-pillar-rebalance.md).
**Communities founded in play can hold land, 2026-12-28, Daniel's request. Its core worked once in the game; this build is not played.** A founded community no longer gets an adventurer's title, which the game destroys when its holder gains land. Petition for Land is open to it. Communities founded in older saves stay refused. [What is built, what failed first, and what to test](docs/implementation/2026-12-28-founded-community-title-type.md).

**Titles of landed Jewish rulers, 2026-12-28, Daniel's choice. Linted, not played.** A Jewish baron is a Parnas, a count a Sar, a duke an Aluf, a king a Melekh; a tribal count or duke is a Shofet; emperors stay Emperor. Offices, wanderers, Beta Israel and Khazars keep their own titles. [The women's forms, who is left out and what to look at](docs/implementation/2026-12-28-landed-jewish-titles.md).

**Cost rebalance, 2026-12-28, approved by Daniel. Built by reading only: not linted, not played.** Standing for a seat starts at 250 prestige; disputing one costs 150, 350 or 750 by the community's rank; either side of a dispute may once spend prestige for support; deeper study costs a player up to 50 piety; a player's books cost 250, 500, then 1000. The computer pays what it paid. [Before and after, and what to test](docs/implementation/2026-12-28-cost-rebalance.md).

**More communities at the three starts, 2026-12-28, Daniel's request. Built by reading only: not linted, not played.** Twenty-two new communities and five older ones at new dates, in Iraq, Khurasan, the Caucasus, southern Italy and Byzantium: 12 more in 867, 16 in 1066, 17 in 1178. Nineteen invented leaders were renamed, so that no two leaders of a community share a first name between starts. [How it was built and what to look at](docs/implementation/2026-12-28-more-communities.md); [the towns, leaders and sources](docs/scenarios/2026-12-28-more-communities.md).

**Repeal of a decree, 2026-12-28, approved by Daniel. Built by reading only: not linted, not played.** An enforced badge, ghiyar or servants' decree no longer has to run its years. A new lord keeps it or lifts it; the leader may petition his lord, with silver or a favor, and waits five years after a refusal; five good years with the lord let it lapse. Terms are 10, 15 or 20 years instead of 20, 30 or 40. After a move or a change of sovereign everything the decree left now ends together. [How it works, what was decided and what to test](docs/implementation/2026-12-28-decree-repeal.md).

**The Exilarch's return, 2026-12-28, approved by Daniel. Built by reading only: not linted, not played.** David hears at the start why his house fell. The leader of Baghdad, the two academy heads and the caliph each have a view of him, different in each game, that sways, gifts and favors can move. He asks for the seat or disputes it, then petitions the ruler for the office; the petition shows its reasons, and a refusal can be tried again after five years. The office can also return in an emperor's or a head of faith's capital. [What was built, what was left out, and how to test it](docs/implementation/2026-12-28-exilarchs-return.md).

**Headgear under a decree, 2026-12-28, Daniel's request. Built by reading only: not linted, not played.** While a badge decree is enforced, the men of the community wear a pointed hat in the decree's colour under a Latin lord, or a yellow turban under a Muslim one. It ends with the decree, or when a man leaves. [Who wears it, how it ends and what to look at](docs/implementation/2026-12-28-decree-headgear.md).

**Notification audit, 2026-12-28, Daniel's request. Built by reading only: not linted, not played.** Icons fit their subjects; peaceful news of other communities needs range and dealings; an attack, expulsion or persecution elsewhere is an event in diplomatic range and a line in the feed outside it. New alerts for an affordable upgrade and a waiting inspiration. [Every message, before and after, and what to look at](docs/implementation/2026-12-28-notification-fixes.md).

**Names of initials, fathers and unique book names 2026-12-28, Daniel's requests. Built and seen in the game.** An author whose book becomes Celebrated is called by his initials, as Rashi and the Rambam are, and some of his later books by that name: *Hiddushei ha-Rashbam*. No two books get one name: 378 written in one game had 378 names. Our historical men have fathers, 191 of them new, since the names need one; 56 men stay without. Not seen yet: how often it happens in a long game, and older saves. [Rules, fathers and checks](docs/implementation/2026-12-28-names-of-initials.md).

**A man we sent writes home, 2026-12-28, Daniel's request. Built by reading only: not linted, not played.** Six to fourteen months after one of our people takes a post in another community, one letter comes: he does well, he does badly or is miserable, or they want to keep him. Which one follows from his Learning, his traits and the town. [How it is drawn, what was decided, and what to test](docs/implementation/2026-12-28-sent-man-follow-ups.md).

**Members of a community are courtiers again, 2026-12-28. Built by reading only: not linted, not played.** The mod's copy of `is_playable_character` was true for every courtier of a community leader, so a leader's own people were never asked to his feasts and the base game treated them as rulers in prison, wardship and marriage. It is now true for the leader only, and for a dying player leader's successor. The mod's own rules on books, study and guests keep today's behaviour. **Play the bookmark start and a succession before release.** [The reasoning, the audit and what to play](docs/implementation/2026-12-28-playable-character-override.md).

**Hebrew forms of names 2026-12-28, Daniel's decision. Built by reading only: not linted, not played.** The historical Jewish characters, the bookmarks and the texts about them use the Hebrew first names of the name lists: Yitzhak, Shmuel, Moshe. Joseph ibn Naghrillah is Yehosef. Name lists, reserved names and the game's name equivalents follow. [The table, the exceptions and what to look at](docs/implementation/2026-12-28-hebrew-forms-of-names.md).

**Taxes, accounts and goods, tuned, 2026-12-28. Built by reading only: not linted, not played.** After a hand-played test, sixteen scenes were reworked so that each choice pays in a different coin, and the leader can send one of his people who is better at it. Towns remember how we collected there; a squeezed town has consequences on the road, before the lord and in the next job; a clerk proved a thief is judged; the fee moves with how the work went. Dealers in books wait until the leader is home. [Each scene, the variables, what is left](docs/implementation/2026-12-27-taxes-accounts-goods-pass.md).

**Buildings, attacks, size and disputes, balanced, 2026-12-28. Tuned by reading only: not linted, not played.** In the same long run 45 of 59 communities had the greatest Synagogue by 1100, members tripled and the sitting leader won 11 disputes of 12. The upper building levels now cost years of income, take longer and ask for more; a struck Quarter loses more; recruiting is slower and a Quarter has a comfortable size; unlikely claimants seldom open a dispute, and a real one can win. Needs another run from 1066. [Note](docs/implementation/2026-12-28-balance-buildings-size-disputes.md).

**Balance after the first long run 2026-12-27, by reading only: not linted, not played.** Counted 1066 to 1100 without a player: the cases waiting for the Bet Din rose to 87 of 100 and its standing fell to 4; five Messianic movements began. Now each further member adds less Pressure, a computer leader looks twice a year whether to sit, a crowded docket alone no longer takes a court's standing below Heeded, and fewer movements arise, fewest in the twelve years after another. [Causes, tables, what to count next, and two reports on buildings, members and seat disputes](docs/implementation/2026-12-27-balance-after-the-first-long-run.md).

**How a story opens 2026-12-27, Daniel's request, not yet seen in game.** The first events of David ben Hezekiah and Petahiah were fullscreen pictures with one empty button. Each is now a scene with a second person in it and three choices: set out, wait and prepare, or decline the story. [The note, the pattern and what to look at](docs/implementation/2026-12-27-how-stories-open.md).

**A courtroom and synagogues 2026-12-27, Daniel's request, not yet seen in game.** About 600 of our events, 490 of them Bet Din cases, stood in vanilla's empty stone church. Sittings of the Bet Din now have a painted courtroom, and other `faith` events of a Jewish character a painted synagogue, European or MENA. Seven decisions lost awkward vanilla pictures. Note and checklist: [court and synagogue rooms](docs/implementation/2026-12-27-court-and-synagogue-rooms.md).

**The rebuilt Temple 2026-12-27, Daniel's request, not yet seen in game.** Three painted backgrounds (the outer court, the great altar, the heikhal) for the chain of [the rebuilt Temple](docs/implementation/2026-12-27-temple-rebuilt.md), into which this session's own three events were joined, and for pilgrimages to Jerusalem once it stands. A Jewish pilgrim there may now bring a bull or a lamb, serve as a Kohen, or watch. [The note and test list](docs/implementation/2026-12-27-temple-backgrounds.md).

**Translations and lessons, redesigned, 2026-12-27, Daniel's request. Built by reading only: not linted, not played.** Translating a book, Hebrew lessons and a child's lessons were still three quizzes in a row. A translation now needs a real book of the library system, a partner at the lord's court who stays in the world, and choices that each cost something else; how deeply our leader has studied the book sets the odds. Lessons are about one pupil, who may remember us years later. [Each window, what was left out, and what to look at](docs/implementation/2026-12-27-scholarly-contracts-redesign.md).

**The contracts, rebuilt, 2026-12-27, Daniel's order.** Every kind of work for a lord is now a journey with three parts, played where it happens (92 scenes), with progress you can see, trouble when a roll fails, and a reward of its own besides the fee. Loans have a purpose, a pledge and a day they are due. Fewer offers, smaller fees, and kinds you never had come first. No real new xTiger errors, unit tests as before; not yet seen in game. [What was built, what was decided, and what to look at](docs/implementation/2026-12-27-contracts-rebuilt.md).

**Daniel's notes of 26 and 27 December, 2026-12-27.** Built, no new xTiger errors, unit tests as before; not yet seen in game. Fewer notices (sittings, new books, householders, aid, ignored work); shorter courses and a real stay with a teacher; ideas for Rashi's commentaries and the Guide of the Perplexed; the language of a book as a choice; eighteen more communities in 867; Eldad's story, the visit to a community and the ruling told to everyone, all reworked; no crosses on Jews; a picture of its own for Seek a Seat. [What was built, and what to look at](docs/implementation/2026-12-27-daniels-notes.md). **Waiting for Daniel's yes:** [Contracts as real work](docs/spec/2026-12-27-contracts-as-real-work.md), with loans, and [Making the case worth reading](docs/spec/2026-12-27-reading-the-case.md).

**Guest judge ruling feedback, 2026-12-26.** The first attempt did not show Daniel a result in play. A revised guest event copies the host's case-specific outcome and records the judges' positions and persuasion before the docket advances; it is sent the next day. Its timing and presentation still need live verification.

**New Sefer announcement preview, 2026-12-26.** Replaced the plain ledger-opening button with a compact 440×84 manuscript card: the work's existing portrait, title, subject, standing, and an explicit ledger-click label. Hover uses the shared Sefer tooltip in the player's rite (no other library's owner line). Clicking retains the announcement's existing non-resolving ledger navigation. Ten source checks pass; xTiger totals are identical to the baseline (0 fatal, 3,366 errors, 3,628 warnings). A delegated live test was blocked by the process-ownership query, so the layout is not yet verified in-game. Shared worktree only; Git metadata is read-only.

**New Sefer event navigation, 2026-12-26.** The announcement now includes an Open in the Sefarim Ledger button, which selects the announced work (including an original work written during play) in the player's rite and opens its card without resolving the event. It uses the existing ledger open, pick and raise handlers and resets the page to Books and the default card tab. Nine source checks pass; xTiger reports no new errors (0 fatal, 3,366 errors, one additional instance of the pre-existing `kehillah_future_open_effect` strict-scope warning for the new ledger opener). Live rendering and returning to the unresolved event remain unverified: process ownership could not be queried. Shared worktree only; Git metadata is read-only.

**Scholarly schemes visibility, 2026-12-26.** Jewish characters now see the scholarly scheme group even when it is empty, with directions for starting study or writing. Where political schemes are also available, the shared group is labeled for both. The empty-state category is highlighted and links to the scholarly and scheme tooltips, matching vanilla. Source checked; in-game rendering remains to be verified.

**Community visit flow 2026-12-26, Daniel's request.** Community choices now return to their menu and then the settlement hub; an additional page keeps choices within the window limit. Eldad gets an immediate verdict, and a rejecting community bars him for five years. Source checks only; in-game presentation and navigation remain to be tested.

**The quarter as a place 2026-12-27, Daniel's request, not yet played.** An adventurer visiting a community walks between the leader's house, the synagogue and the market street, each with its own picture and its own rolls, and the tavern has its row back. [The note](docs/implementation/2026-12-27-the-quarter-as-a-place.md). A study house is left for later.

**Greetings, fair rewards and an offer of a home 2026-12-27, Daniel's request, not yet played.** No page of a visit to a community shows more than four choices. Its rewards are the size of the base game's and share its cooldowns. The leader greets a visitor by who he is: a claimant, kin, a rival, of another rite, of the House of David, a sage, famous or unknown. A player is now asked before a community becomes his home. [The note](docs/implementation/2026-12-27-visit-greetings-and-home-offer.md). Read only: xTiger and the unit tests still have to run.

**Community visit window 2026-12-26, Daniel's request.** The community welcome and introductions now use the same settlement visit window as the surrounding adventurer events. Source-checked; visual verification in game remains pending.

**Bookmark description contrast 2026-12-26, Daniel's request.** From installed CK3 1.21.2, change only the two bookmark overview layouts: opaque dark backplate (vanilla Background_Area_Solid), lower decorative illustration opacity (0.8 to 0.18), and high-contrast text with the same black glow as the title. All bookmarks benefit, with map artwork and prose unchanged. The new whole-file GUI override is generated by `python scripts/kehillah_bookmark_contrast.py`; rerun after CK3 updates and refresh the vanilla override checklist once tracked. Generator check verifies exactly the intended six edits, and xTiger totals are unchanged from the baseline (0 fatal, 3,366 errors, 3,627 warnings). Live rendering unrun: process ownership could not be verified safely. Uncommitted in the shared worktree.

**Bookmark narrative review 2026-12-26, Daniel's request.** Applied the reviewed descriptions for all three bookmarks and all 19 highlighted characters, written from the perspective of their start date rather than revealing later historical outcomes. Renamed the 1178 bookmark to For the Sake of Heaven, with an introduction framing the competing scholarly traditions in their political and religious setting. Wiki heading updated; bookmark IDs, character data, art and gameplay unchanged. All 22 descriptions resolve once with balanced formatting. xTiger baseline ran; the post-edit run exhausted memory, so a full validator comparison and live rendering remain pending. In the shared worktree, uncommitted.

**1178 scholarly families and Rambam likeness, 2026-12-26.** The Rambam's bookmark and household use Maimonides (a familiar later form, adopted as a CK3 dynasty name); Petahiah and his father Jacob and brother Isaac use ha-Lavan; Shmuel ben Eli and his newly recorded father Eli ha-Levi use the attested epithet Ibn al-Dastur as a dynasty, and both have the Levite trait. Other 1178 dynasty labels remain as before. The Rambam's bookmark portrait and inherited DNA have rounder cheeks and a heavier brow; live appearance, bookmark display, dynasty inheritance and generated patronymics remain unverified. Birth and death dates for the added relatives are estimates.

**Hidden Return 2026-12-29, Daniel's request.** Built, not played. A forced convert who returns to Judaism without the ruler's leave now carries a secret instead of the Apostate trait; the trait comes only when it is exposed, and never when the ruler gave leave. A player who leads a community is told when a courtier is arrested or escapes arrest. [Notes and test steps](docs/implementation/2026-12-06-apostasy.md).

**Recovered Claude work 2026-12-26, Daniel's request.** Applied the 15 approved commits from `worktree-agent-a48badba581acc7e7` (`e38ff2dc` through `e04eb682`) to the shared main worktree: historical Jewish names and expanded women's/family names for all seven lists; Forced Convert trait, icon and return cleanup; historical Rhineland crusade routing; kin exclusion on the Bet Din bench; burial, return of converts, aftermath supper, morning prayer, settling art and first-charter flavor. xTiger before/after identical (0 fatal, 3,366 errors, 3,626 warnings on the older validator); 37 of 38 selected source tests pass, with the remaining crisis test asserting the pre-refactor contents of an unchanged trigger. Not live-tested. Kept `keep/bet-din-no-wait` aside by design (it would remove the engine cooldown shortened by the Dayyan); kept the already-shipped Dec 25 [activity art](docs/implementation/2026-12-25-activity-art.md) instead of overwriting it with `art/kehillah-activities`. Git metadata is read-only in this session, so this is a working-tree integration, not a merge commit or push.

**Rambam and bookmark round 2026-12-26.** Claude had already copied the approved [Rambam story](docs/spec/2026-12-26-the-rambams-story.md), family/history and likeness changes, the 867/1178 bookmark maps and text, and the adventurer arms into the shared worktree before its session ended; the six story source tests pass. The story has not been played, the portrait has not been tuned in-game and the three bookmark portrait sets still need retaking. The separate Eldad opening-event revision is also present (five source tests pass). All these files remain uncommitted; preserved as found. The ten Dec 26 design proposals are present as drafts only ([initial index](docs/spec/2026-12-26-spec-round-index.md)); the expanded index combining both rounds was unfinished, and the proposals still await approval.

**Pillar budgets 2026-12-27, Daniel's request ("Please build that instead then merge it and add it to the testing queue").** Built, merged, **in the testing queue**; no new xTiger reports; not yet seen in game. The chest has three budgets, one for each pillar, and each pays real people: Affluence the poor and those who care for them, Stability the court and the watch, Greatness teachers and students. A budget pays half, the usual, double or triple (since 2026-12-29; before, shares of the income, where 10% and 20% often came out the same), set once a year. A raised budget lifts its pillar's reward from every job, and those it pays like the leader more; underpaid ones work worse and like the leader less. A chest that cannot pay everything cuts every bill by the same share. All numbers are first guesses. Since 2026-12-30 they are set in the treasury budget window (Your Realm > Manage Treasury Budget); the Community Economy panel keeps one line that opens it. Test steps: [the pillar budgets](docs/implementation/2026-12-27-pillar-budgets.md#to-test-in-game).

**Let's plays for the wiki 2026-12-26, Daniel's request ("create let's play guides to the wiki by actually playing the game and taking screenshots").** Played and published; no new xTiger reports. Seven campaigns were played by hand, with mouse and keyboard, in a copy of the mod without debug mode or console, and each is a page of the wiki's new "Let's play" section: Yosef ha-Nagid at Granada twice (the danger turned aside; the Quarter struck and rebuilt), Emir Badis as a ruler who protects, King Louis VII of France as a ruler who restricts and expels (1178 to 1188), Rav Yahya of Lunel under that king's ban (once staying, once leaving and founding a community at Savona), Rashi at Troyes from 1066 to his death in 1109 and a year as his successor, and David ben Hezekiah from 1066 to 1091 (the Exilarchate, two lost wars for Tiberias, a community founded there). The guide pages were corrected from each campaign, every point checked against the script. Fifteen commits mend what play found: three faults that ended or emptied a game (pressing a claim to a community's seat), five that filled error.log, and about forty smaller ones. Not played: a won war for land, landed rule, a rising, the messianic mission, the Sanhedrin. The pages, the repairs, what was not seen in a game and the questions left for Daniel are in [the run record](docs/implementation/2026-12-26-lets-play-run.md), under "Where the run stands".

**The stars and the Passion play 2026-12-25, Daniel's request.** Built and seen in game: the base game's "Staring at Stars" has its own text for Jews, so a rabbi is no longer told to leave the sky to the rabbis, and the event about a famous playwright's Passion play no longer comes to Jews. [Spec, section 18](docs/spec/2026-11-23-kashrut.md).

**Travel for contracts, first version 2026-12-25, Daniel's request ("Please go and build the travel work").** Built, no new xTiger reports, unit tests as before; not yet seen in game. You can go yourself for goods from far away, or send someone, who now makes a real journey on the map. The offer says roughly how long the road is, and the contract window says who is where and by when to expect word. The waits of nearly every contract are shorter: after your last choice the lord usually settles up within three days. Still to build: journeys for Hebrew Lessons, then the poem and the letter, the Taxes from town to town, the physician, and a child's lessons. [Build note and what to check](docs/implementation/2026-12-25-travel-work.md), [spec](docs/spec/2026-12-25-work-done-in-person.md).

**Choose your she'elah 2026-12-25, Daniel's request.** Built, no new xTiger reports, unit tests as before; not yet seen in game. Send a She'elah no longer sends a secret random case. It opens three matters before our court, one easy, one middling and one hard, and the leader picks one or writes nothing. The harder the question, the larger the Stability and the smaller the chance of a helpful answer, which also depends on the character of whoever is asked, their opinion of us, whether they taught us, and their books. The reply comes in three days and recalls the question. Letters about a passage take three days too. [Spec and checklist](docs/spec/2026-12-25-choose-your-sheelah.md)

**Repairs to the landed Kehillah, the rising and the High Priesthood 2026-12-25, Daniel's request ("document a spec, review autonomously, iterate, and then implement and validate live").** Built and played, no new xTiger errors, unit tests as before. This is stage 0 of the larger design [From community to kingdom](docs/spec/2026-12-25-from-community-to-kingdom.md); nothing after it is built, and its seven questions wait for Daniel. The leader of a won rising is free of the king he beat, has a five-year truce, and has soldiers as any duke does. A claimant to be Messiah can declare the war for Jerusalem he promised. An ally keeps his own Jewish town. A landed leader has one purse, gold, and the community's chest comes back if the land is lost. Every restored High Priesthood passes to a Kohen, and the restorer's rite no longer splits from the Rabbinic faith. Not played: a rising fought with armies, and a save from an older version. [Spec](docs/spec/2026-12-25-landed-kehillah-repairs.md), [as built](docs/implementation/2026-12-25-landed-kehillah-repairs.md)

**Player wiki rewritten 2026-12-25, Daniel's request ("create a new wiki based on the latest state of the game").** Built and checked by the builder (32 pages; every link, picture and source); no game launch, since no script, text or interface file changed. The 0.2.0 wiki of 2026-11-26 was too far behind to patch, so every guide was written again from the files and the test records: 24 guides and a glossary, a new home page, What's new since 0.2.0, questions and answers, and an About page. Each guide ends with what has been played and what is only built. Pages are now one file each in `docs/wiki/pages/`, ordered by `docs/wiki/nav.json`; `articles.json` is gone, and the old Rashi playthrough is kept as an archive page. The building table reads both building files (100 rows), and the book table shows place names where it printed raw keys. Fourteen current pictures from the December tests were added to `docs/images/`. The landed realms page lists the rising's known faults as open: update it when the repairs land. Found on the way and not fixed here: the advice lesson names a decision that no longer exists ("Set the Community's Goal") and still ties building tiers to pillars; the Oria bookmark promises a decree that is not built; one Bet Din tooltip still names the conciliatory style; README's feature list dates from 1.20. [How the wiki is built](docs/wiki/README.md).

**Choosing the guest judge 2026-12-25, Daniel's request.** Built and tested in game, no new xTiger errors. You pick one guest judge in the Bet Din planner; your Dayyan always has the second seat, and presides as Av Beit Din if you are not a rabbi. Other leaders are no longer sent invitations: a sitting is open, and whoever wants to can come. A visitor who follows the docket says how they would rule in each case and learns more if the court agrees. Bring a Complaint is hidden until it is done properly. In five and a half years of AI sittings all 65 had a full court. [What was built and tested](docs/implementation/2026-12-25-guest-judge-build.md).

**One kosher filter 2026-12-25, Daniel's request.** Built and seen in game (campfire, street vendor, dream; the dishes picked for all 176 kosher rulers of 1066 are clean): every "not kosher" choice now asks for the kashrut doctrine instead of the Jewish religion, and three gaps are closed: the traveller's pork at the campfire, the street vendor's skewers, and hare, eel, lamprey, swan and the like in the base game's lists of dishes. The base game's Divine Focus, in which a rabbi could pray to the evil eye, has its own text for Jews, "The Same Dream". [Spec, sections 16 and 17](docs/spec/2026-11-23-kashrut.md).

**More kinds of work 2026-12-24, Daniel's request.** Built and played, no new xTiger errors, unit tests as before. Our own ruler can send us abroad as an Envoy: to end a war, to bring a captive home, or to carry the first gifts to a distant court. The leader can make the journey himself. A lord can ask for a poem if we have a poet who speaks his language. A translation can now be of a book somebody here has Read, and be paid with a book our library lacks. A child can be taught every subject, in the base game's own lesson scenes. Eight rare goods come from where the game says they are found, and somebody has to fetch them. [How it is built, and how to test it](docs/implementation/2026-12-24-more-kinds-of-work.md).

**Leadership styles, council tasks and perks 2026-12-24, Daniel's request.** Merged into master and played the same evening, no new xTiger errors, source tests as before. Still to play: ten years of yearly sittings, a game without Silk and Silver, an older save ([test record](docs/testing/2026-12-24-styles-council-perks-live-test.md)). Each style now does three plain things: more of its own work on the board, one ability, and its own kind of successor. **2026-12-25:** the first choice of a style is free, a change costs 300 prestige with a five-year wait that ends with a new leader, the game asks first, and the computer keeps its style unless in danger (checked in source, not yet played). The Scholars study and write at once, the Parnasim run two personal schemes, the Merchants get a Profit Route, or two voyages without Silk and Silver. Study and writing no longer take the place of a personal scheme for anyone. Every Bet Din may sit once a year, and buildings take two to three times as long. Three council tasks are new: Carry Out the Rulings, Keep Our Counsel and Seek Out Sefarim; Farm the Lord's Revenues is retired. Six perks reach contracts, loans, sermons, collections and the court, and nine have communal names. Oversee Construction and the carpenters had made building slower; they now speed it up. [What is built](docs/spec/2026-12-24-perks-styles-and-council-review.md#7-as-built-2026-12-24), [checklist](docs/testing/2026-12-24-styles-council-perks-checklist.md).

**Favors only for larger work 2026-12-24, Daniel's decision ("limiting favors to 2 and 3 stars is the right call").** Work of one star now leaves gold and no favor: at the end of a job, for a loan, for an unpaid debt, from a lord who can't pay, and for the communities the computer leads. A favor was worth far more than a one-star fee of 20 gold. Seen in the game; no new xTiger errors, unit tests as before. [Spec, section 14](docs/spec/2026-12-24-kehillah-contracts.md#14-favors-only-for-larger-work).

**Work for every community, and how often 2026-12-24, Daniel's request ("Build all five").** Built and played; no new xTiger errors, unit tests as before. Lords offer the community we play work about three times a year, up from 1.6. Two game rules set the pace: *Work Offered to Your Community* (Rare, Normal, Often) and *Work for Other Communities* (Off, Rare, Normal, Often). The communities the computer leads now work for lords too, one job every two to three years each: only real needs, one roll, paid from the lord's own gold, no pins or events. We hear of it when it was our own lord. Ask Around for Work, a new decision, brings an offer for 75 prestige once in two years. Twenty years without a player: no crash, no community at the end of the Greatness scale any more, and the lords can afford it. [The design](docs/spec/2026-12-24-kehillah-contracts.md#13-how-often-and-work-for-the-other-communities), [the numbers](docs/testing/2026-12-24-pillars-and-contracts-playtest.md#work-for-everyone-and-twenty-years-again).

**Regional community arms 2026-12-25, Daniel's request; source built, not yet seen in the game.** Eight regions each have their own frame, palette, lamp and lesser charges. All 97 named communities are restyled, newly founded ones draw from the pool of the region they are founded in, and the four menorahs are new drawings. The Gaonate's new Crown of Torah is also the Hakhamim badge. `event kehillah_coa_debug.2` refreshes an old save (untested). This replaces the look described in the next entry. See [Regional community arms](docs/implementation/2026-12-25-regional-community-arms.md).

**Community heraldry 2026-12-24, Daniel's request; source built, testing left to Daniel.** Authored communities have varied fields and editorial local emblems, with approximate regional palettes; France favors blue. Newly founded titles draw once from regional palettes and varied fields, usually with a menorah. Existing saved generated arms are not rerolled. Four custom seven-branched menorahs join the vanilla emblem for both named and newly founded communities. The two angular lamps, a sharp V and a tiered fan, share the angular slot in the founding pool. All four custom silhouettes show seven tips in 32px shield previews. Paris and Rouen have small fleurs-de-lis. Damascus and the Fustat Shamiyyin have rosettes. One in eight Francia or Middle Eastern and North African founding templates uses these accents. [Details and review points](docs/implementation/2026-12-24-community-heraldry.md).

**Pillars and contracts, twenty years and a second review 2026-12-24, Daniel's request.** No new xTiger errors, unit tests as before, the fixes seen in game. Beyond 700 a point of Greatness now counts for half, since three communities had reached the end of the scale in twenty years. A lord short of gold owes a favor only when he can't pay half. An Exilarch caught in a lie loses the same lord's Nagid office too. A ruler's request ends properly when he dies or when another community said yes first. Offers of work come about 1.6 times a year to the community we play, 2.1 at a ruler's own seat; the later changes didn't slow that. [The numbers](docs/testing/2026-12-24-pillars-and-contracts-playtest.md#twenty-years-and-the-last-fixes).

**Pillars, contracts, the Nagid and the ruler's requests played together 2026-12-24.** One playtest of everything built today, at Granada and Sura. Working in game: offers that name who will mind and what it could cost, the Nagid's favor and his dismissal, and all three of a ruler's requests from asking to end. Fixed on the way: a favor is no longer spent without asking, a favor isn't promised where the game allows none, and three tooltips. No new xTiger errors; unit tests as before. [What was tested](docs/testing/2026-12-24-pillars-and-contracts-playtest.md).

**A ruler asks a community for help 2026-12-24, Daniel's request.** Built as a first version, no new xTiger errors, not yet seen in game. A ruler we play can ask a community in his realm for gold from its chest, a physician, or a teacher for his child, when he has that need. He settles the terms, makes one choice along the way, and pays, owes a favor, or keeps their man at his court. It is an interaction with the community's leader, and a button in the realm view. Next: one playtest of everything built today. [How it works](docs/implementation/2026-12-24-ruler-asks-a-community.md).

**The Nagid at court 2026-12-24, Daniel's request.** Built, no new xTiger errors, not yet seen in game. A Nagid adds 40 Greatness while he holds the office, and his fee comes from the community's chest. His ruler asks him twice as often for what he does at court, and never for what he already has in him. If he works for that ruler's enemy, denies it and is caught, he loses the office, unless a favor saves it. A favor can also found the office or confirm an Exilarch. The tribute part of the draft isn't built. [What is built](docs/implementation/2026-12-24-nagid-at-court.md).

**Contracts: who will mind, and lords pay 2026-12-24, Daniel's request.** Built, no new xTiger errors, not yet seen in game. An offer names the lord who would resent it, what he is to us, and what it may cost if he hears. Only that lord can blame us afterwards. The asker pays from his own gold and owes a favor for what he lacks. Next: the Nagid, then contracts a ruler can start. [How it works](docs/implementation/2026-12-24-kehillah-contracts-stage-2.md#who-will-mind-before-you-say-yes).

**Greatness follows who sits here 2026-12-24, Daniel's request.** Built, no new xTiger errors, not yet seen in game. The Exilarch's 200 Greatness goes with the man who holds the title, not with Baghdad. A Gaon's community gets 100 in place of the 80 for the head of a rite, and other heads keep their 80. Leaders and Dayyanim of great learning are remembered when they die, on one line with the town's old teacher. Hovering that line, or the lines for rulings, gatherings, stands, rulers served and communities founded, names each with its year. Several event texts were mended. [How it works](docs/implementation/2026-12-24-three-pillars-step-3.md#the-offices).

**Pillars, twenty years on 2026-12-24, Daniel's request.** A 20-year run showed Stability only ever climbing: half of all communities were above 800, some past the top of the scale. Later tiers of the Synagogue and Hekdesh now add less than the ones before, a loss that has been made good no longer leaves a bonus behind, and nothing passes 1000. In the new run communities sit at every level, some up and some down, and the 1066 start is about the same. Four small log errors went too (book dealers and wanderers who had died, books burned in a pogrom, a founder moved to where he already was). [The numbers](docs/implementation/2026-12-24-three-pillars-step-1.md#after-twenty-years).

**Pillars and contracts, review and repairs 2026-12-24, Daniel's request.** All six steps reviewed, played again and mended; no new xTiger errors. A leader's death no longer loses the gold and people sent out on a job. Exiles take the community's chest with them, less the share the ruler seizes, and it opens the next community. The ransom against an edict comes from the chest. An edict withdrawn at the last moment no longer drives us out. A lord who promised a town finds another if he loses it. Choices already used up give a readable reason. [What was mended](docs/implementation/2026-12-24-kehillah-contracts-stage-2.md#after-the-review).

**Kehillah contracts, stage 2 2026-12-24, Daniel's request.** Built, no new xTiger errors, seen in game. Three new kinds of work: the overlord's taxes for a town or for two years, a post in another community, and news of a distant realm through its own Jews. Lords now collide: one may hear that we served his enemy, and an heir remembers whom we served. A loan left unpaid for three years can be recovered, sold or forgiven. Four new uses of a favor: a year before an expulsion, a town after one, a word for another community, and backing for a seat. Yearly visitors no longer all come on one January day. [What is built](docs/implementation/2026-12-24-kehillah-contracts-stage-2.md).

**Three pillars, step 3 2026-12-24, Daniel's request.** Built, no new xTiger errors, seen in game, nine years soaked. Greatness is now what the community is known for: its teachers, scholars and shelves while they are here, and a record that never fades of books written, students who lead elsewhere, rulings others cite, gatherings held, accusations answered and communities founded. Each further one counts for less. No event adds points any more. A known community gets guests: a trader, a pilgrim on the way to the Land of Israel, a scholar with a book we lack. Questions of law go to teachers, rite heads, communities others follow and greater yeshivot nearby, never to fame. The Dayyan's teaching task brings a student, a follower, a sermon or a siyum. Contracts' stage 3 is part of this. [What is built](docs/implementation/2026-12-24-three-pillars-step-3.md).

**Three pillars, step 2 2026-12-24, Daniel's request.** Built, no new xTiger errors, seen in game, four and a half years soaked. Affluence is now a picture of the community: what its trades earn, families without work, the charter, war and debts. Events no longer add points to it. Instead the trades earn more or less for a while, in gold too; the Gabbai's fair doubles one named trade; a pogrom leaves "The Quarter was plundered" for five years; and a good sermon opens the families' purses for your next gift. The hidden 0 to 100 wealth score, its assessment and the old household window are gone. The jobs panel's tooltips show their numbers again; they had been blank since 2026-12-10. Next: step 3, Greatness as a record of achievements. [What is built](docs/implementation/2026-12-24-three-pillars-step-2.md).

**Kehillah contracts, stage 1b 2026-12-24, Daniel's request.** Built, no new xTiger reports, seen in game, four and a half years soaked. When another community is in need, its appeal stands on your map. You decide what to send and who pays: the chest, or a collection from the families, which covers more the wealthier they are. Then news comes that changes the picture: a captor who raises his price, a letter behind the leader's back, a town with silver but no flour. At your own door come the hungry, a learner who needs a patron, and the emissary from the Land of Israel. Every gift gives Piety, more from a poor community. The "Name for Giving", the shares, the letters and the yearly reminder are gone, and AI communities take up collections too, so most needs are met. To check in play: the Send Aid interaction on another leader, and an appeal left alone for a year. Next: pillar step 2, Affluence as a picture of our trades. [What is built](docs/implementation/2026-12-24-kehillah-contracts-stage-1b-appeals.md).

**Kehillah contracts, stage 1a 2026-12-24, Daniel's request.** Built, no new xTiger reports, seen in game. Lords post work as pins on the map: a loan, rare goods, a translation, Hebrew lessons, a person for the court, news of another lord. Your leadership style decides which kinds come most, and one pillar for each kind decides how great the work and the sum are. Each has two choices, the second after news of how the first went, and ends in a fee or a favor. A favor now also makes the overlord drop a demand or answer for you against an accusation, and lets a neighbor take the quarter in when a mob comes. The old yearly offers, tutor and translation events are gone, and loans come from the community's chest. To check in play: the great ruler from far away, and a leader outside Christian Europe. Next: appeals for help with the new giving rules, then pillar steps 2 and 3. [What is built](docs/implementation/2026-12-24-kehillah-contracts-stage-1a.md), [the spec](docs/spec/2026-12-24-kehillah-contracts.md).

**Three pillars, step 1 2026-12-24, Daniel's request.** Built, no new xTiger reports, seen in game: the building limits and 24 of the 25 pillar locks are gone, and a tier asks for a filled post instead; threats from outside count in Danger, not Stability; each pillar has its own five names; each Domain card shows a level, three reasons and one consequence; when someone refuses a ruling the leader decides what to do about it; and a united community accepts a new leader sooner. Tuned over two fifteen-year runs: levels now move both ways, except Greatness, which only climbs until step 3. Communities nobody plays now hold court off the map. Next: the contract board, then appeals with the new giving rules, then steps 2 and 3. [What is built](docs/implementation/2026-12-24-three-pillars-step-1.md), [the census](docs/testing/2026-12-24-pillar-census.md), [the spec](docs/spec/2026-12-24-three-pillars-three-behaviours.md).

**Books as objects 2026-12-24, Daniel's request.** All three stages built and seen in game. No kind of book is ever full: a commentary, a commentary on the whole Talmud or a code must go deeper than the deepest one the author's own rite esteems, and every other kind takes any number. A book written in play is now an object of its own with its own name and facts, instead of one of 100 fixed slots, so there is no limit on how many a game may have; saves from the old rules are carried over when opened. This also mends a fault stage 1 shipped: the Ledger's groups would not fold and its filter strip never went away. A chronicle, a book of customs, a disputation, a book of verse and a book of rulings are now about something in the game: a town, an attack, a lost community, a crusade, a faith, a season, a person or a point of law. The subject names the book (*The Chronicle of Paris*), decides what it is for, and is never treated twice by one author. **2026-12-25:** a book of thought can argue for any tenet its author or his rite holds, where it was one of fifteen (built, and played on 2026-12-26 in a new game and an older save). **2026-12-28:** no two books are called the same, and the Hebrew titles no longer run out: 70 openings for an author's name (*Divrei Isaac*, *Iggerot Isaac*) and about 3,650 phrases (*Lev Tov*, *Sha'arei Binah*). Built; the check in the game is still to do. Design: [books as objects](docs/spec/2026-12-24-books-as-objects-and-open-genres.md); record: [what is built](docs/implementation/2026-12-24-books-as-objects.md).

**Sefarim ledger catalogue and Future Works 2026-12-24, Daniel's request.** Built, no new xTiger reports, seen in game: the ledger is a catalogue under a heading for each standing; a coloured scale shows what a standing means (red censured, grey obscure, gold earned by its readers, tekhelet canon) and how far a work can climb; Room to Write is now Future Works, a chart of texts and readings with a card for each kind of book. Record: [the addendum](docs/implementation/2026-12-23-sefarim-ledger-usability.md#addendum-2026-12-24-the-catalogue-layout-the-standing-scale-and-future-works).

**Sefarim ledger usability pass 2026-12-23, Daniel's request.** Built, no new xTiger reports, seen in game: every work names its author; the column heads sort; the filters are plain toggles with a Show all, and gathered sets obey them; Room to Write is a page of its own; a work's card shows its place on the canonicity ladder, the climb to the next tier and what has raised it, with other rites and connections on their own tabs and its actions always in reach. Seek, Watch, Disputed and Moved lately still need a try in play. Record: [the ledger usability pass](docs/implementation/2026-12-23-sefarim-ledger-usability.md).

**Scheme panel moved to CK3 1.21 2026-12-23, Daniel's request.** Built, no new xTiger errors, not live-tested: our copy of the scheme panel was still 1.20's, so it hid vanilla's Push for Advantages button on merchant trade schemes. It is now rebuilt from 1.21.2 with every addition of ours kept. To check live: the button on a merchant's trade scheme, and the Studying Torah panel unchanged. [Note](docs/implementation/2026-12-23-sefer-portraits.md#addendum-2026-12-23-the-panel-moved-to-ck3-121).

**Ancient royal heraldry 2026-12-23, Daniel's request.** Judah (`k_kehillah_judah`) has a golden Lion of Judah on red, echoing Genesis 49:9–10 and the Ben David arms. Israel (`k_israel`) retains the vanilla seven-branched menorah, now gold on blue, as an emblem of the united and restored kingdom rather than of the northern kingdom alone. A bull would suit a separate northern Israel/Ephraim title (Deuteronomy 33:17). These are editorial heraldic designs, not claims to historical coats of arms. No title mechanics or history changed; live rendering pending.

**Sefarim portraits 2026-12-23, Daniel's request.** Built in the shared worktree, xTiger baseline unchanged and 70px art checked, live rendering pending: 36 painted manuscript portraits mapped across 219 works, with dedicated Torah, Samaritan Torah, and Orit forms and stable variants for the other manuscript families. The study-scheme target, shared work cards, and individual book rows use the same art; shelf spines and book mechanics are unchanged. [Build record and checklist](docs/implementation/2026-12-23-sefer-portraits.md).

**Taking communal money 2026-12-23, Daniel's request.** Built, not live-tested: Withdraw Gold (the arrow beside the Treasury) no longer asks a Kehillah leader for vanilla's 750 Prestige. It costs 250 Piety and a major Stability penalty instead. The amount, the two-year wait and every other government are vanilla. Override: `common/decisions/dlc_decisions/tgp/zz_kehillah_treasury_withdrawal_override.txt`. To check live: the arrow is lit with 150 in the Treasury, and the decision lists both losses.

**Decision art and the Ben David icon 2026-12-23, Daniel's request.** Built, xTiger-clean, not live-tested: fifteen paintings, in a European and a MENA set, now illustrate 26 decisions, chosen by where the community lives. Ben David has a Lion of Judah icon. [Note and live checks](docs/implementation/2026-12-23-decision-art-prompts.md#built-2026-12-23).

**Script values shrunk 2026-12-23, Daniel's request.** Built, xTiger-clean, live-tested: script values went from 37 MB to 24 MB, so a debug game freezes about 28 seconds instead of 54 when one of those files is saved. No number changes in play. What was shared, how, and what is left: [script value size](docs/implementation/2026-12-23-script-value-size.md).

**Ben David trait icon 2026-12-23, Daniel's request.** Replaced the Star of David with a gold rampant Lion of Judah. After comparison with vanilla Sayyid, Augustus, and the mod's Kohen and Levite icons, the initial ornate blue medallion was revised to a simpler painted lion on a muted green circle. Daniel's in-game screenshot confirmed the first green version rendered, but its background star was hard to see. The revised icon has a slightly smaller lion, a more pronounced sage-green Magen David inscribed behind it with all six points inside the circle, and a lighter background closer to vanilla inherited traits. It retains the circular backing of ancestral fame traits such as Sayyid and Consecrated Blood instead of the diamond used by congenital traits. The same icon serves Bat David. The saved source and 120×120 RGBA DDS were verified, including a 40×40 preview; the latest revision has not been checked in-game. No trait mechanics or lineage history changed.

**Decision list split in two 2026-12-23, Daniel's request.** Built, xTiger-clean, not live-tested: the old Community Decisions are now Kehillah Decisions and Torah Study Decisions (group `kehillah_study`, open to any Jew who qualifies). Teshuvah and alms for Zion moved to Religious Decisions, and Found a Community to Adventurer Decisions. Seven decisions have new vanilla art. Seek a Rabbi is hidden while a Dayyan sits, and Send Out Settlers while the quarter has room; the outlook line that said an invitation opens the latter was wrong and is corrected. To check live: the two headings, the row art, and both hidden decisions appearing when they apply.

**Pressure button beside Danger 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: the domain tab shows the cases awaiting the Bet Din as a dial with a size and percent, with their cost and causes on hover, and a click opens the planner. The Bet Din notice no longer shows at game start; the one that remains appears when the cases are Heavy. [Addendum and live checklist](docs/implementation/2026-11-29-court-pressure-and-population.md).

**Fourteen more Bet Din cases, forty in all, 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: the docket now draws the forty rewritten cases before the 77 older ones, and seven rewritten cases no longer open on a screen about their old version. See [the build record](docs/implementation/2026-12-22-bet-din-ruling-rework-plan.md), which lists the debug events for testing.

**Hunt and University Visit gated 2026-12-22, Daniel's request.** Built, not live-tested: a non-landed Kehillah leader can't host a hunt, and can host a University Visit only with the Open-Minded perk (moved 2026-12-23 from Anatomical Studies, which the game favours as a starting perk; a leader may still sometimes start with Open-Minded). Landed Jewish rulers are unchanged, and a leader can still join someone else's hunt. In its place, each good yeshiva term has a slim chance to raise a Learning education. The Bet Din also has its own icon, scales over a scroll. See section 9 of [the lifestyle perks spec](docs/spec/2026-11-24-kehillah-lifestyle-perks.md).

**Sermons in two events 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: you or the Dayyan (asked only when both may preach), then the subject, then the result. Every level the preacher holds in the relevant readings counts, on any book; the books quoted are picked automatically; and there are three outcomes. This reverses two rules: that only Midrash counts, and that sermons use Scripture only. [What was built](docs/implementation/2026-12-22-sermon-delivery.md); [checklist](docs/testing/2026-12-22-sermon-delivery-test-checklist.md). To tune: one point a level was chosen without knowing how many levels leaders start with.

**Seek Semicha removed from the Bet Din 2026-12-22, Daniel's request.** Built, not live-tested: guests choose among four intents, and semicha is earned at a yeshiva. A Lamdan may now enroll again: mastery is kept, the years start over, and AI Lamdanim return only when sent. To check live: a player sent home can plan a new term.

**First-reading odds 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: a first reading of a core text has its own base chance and no method rows, the frontier penalty looks at the whole faith, and study is seeded after every rite is peopled. [Note and live checks](docs/implementation/2026-12-22-first-reading-odds.md).

**Broad books at court 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: a book on 29 or more topics (the Mishnah, the great codes) gives 8 points a depth in a ruling instead of 10, and says "Broad" on its card, its hover and the citation tooltip. This replaces the Mishnah's "one depth lower". See the addendum in [the ruling rework plan](docs/implementation/2026-12-22-bet-din-ruling-rework-plan.md).

**Bet Din screens and co-judges 2026-12-22, Daniel's request.** Built, xTiger-clean, not live-tested: the source screen opens with what the judge argued, topics have short names with fuller tooltips, and the toasts are plainer. Also built: [the verdict screen](docs/spec/2026-12-22-ruling-and-closing-screens.md), which replaces the ruling screen's text in every case. Proposed, awaiting Daniel's choices: the closing screen in the same doc, and [what the benches and visitors do](docs/spec/2026-12-22-co-judges-and-the-benches.md). Specced 2026-12-24, not built: [the guest judge, and who is Av Beit Din](docs/spec/2026-12-24-guest-judge-and-av-beit-din.md), Daniel's design: the host, the Dayyan and one invited guest judge, with the Dayyan presiding when the host is not a rabbi. Known issue: since the majority rule, the benches no longer affect a ruling, though their text says they do.

**Ways of reading 2026-12-21, BUILT, all eleven stages; xTiger shows no new error; one automated live pass done.** This replaces the two 2026-12-20 proposals that stood here (ways of reading; citations and sermons read depth). Start with [what was built, and what was assumed](docs/implementation/2026-12-21-ways-of-reading.md), then the [checklist](docs/testing/2026-12-21-ways-of-reading-test-checklist.md), which opens with the least certain checks. [Playtest log](docs/testing/2026-12-21-live-playtest-log.md); [walkthrough](docs/study-walkthrough/index.html). In the order built:

- **2026-12-21, fix pass after Daniel's first playtest, eleven items.** No doctrine notices at the start; one citation system, with Stability lost only by a failed docket; Learning worth at most 10 and a ceiling of 90; vanilla-style odds; all 114 cases rewritten, 72 with a source on hover; Inspirations in three columns with one list; Daniel's rulings on the assumptions built in, and the Talmud follows the general rule for Karaites. Details under "Fix pass" in the implementation note; checks at the end of the checklist. Live-tested twice (`docs/testing/2026-12-21-fix-pass-live-log.md`). Settled since: host terms stay on day 3, neighboring canons stay 5 apart, failed dockets stay rarer, the dye chain goes. Waiting for Daniel: his marks on the [114 cases](https://steinbeard.github.io/jewishcommunities/case-review/), a choice of [contract types](docs/iteration/2026-12-21-contract-type-brainstorm.md), and assumptions 23 to 35.
- **2026-12-21, stage 1, Homiletics folded into Midrash.** The Prophets and the Writings offer Midrash and Sod; old depths carry over. *Live: debug event passes; old saves untested.*
- **2026-12-21, stage 2, six ways of reading.** Every reading belongs to a way, named by where it is read, with its own color and shape and a grid on the subject line. *Live: numbers and library windows seen; grid's look needs a person.*
- **2026-12-21, stage 3, what opens a reading.** A tenet opens Remez and Sod to a scholar; commentaries no longer do. *Live: debug event passes.*
- **2026-12-21, stage 4, Torah Tradition.** Renamed from Halakha Authority, with an Orit Tradition for the Beta Israel. *Live: debug event and rite window seen; no Haymanot game played.*
- **2026-12-21, stage 6, topics for cases and books.** 36 topics; a case names what it turns on, and only a book that treats it can be cited. *Live: seen in two sittings.*
- **2026-12-21, stage 8, writing from inspirations.** Up to six inspirations, each with a checklist, a niche of three places, and titles to choose from. *Live: Inspirations tab and debug route seen; the real scheme's ending untested.*
- **2026-12-21, stage 5, sermons from Midrash.** The preacher's depth on the sermon's own text sets its base reward. *Live: values and all four screens seen.*
- **2026-12-21, stage 7, citations and ruling styles.** Traditional, innovative and conciliatory rulings, each resting on the judge's own study. *Live: seen in two sittings; no conciliatory ruling played.*
- **2026-12-21, stage 9, forbidden and discouraged reading.** Guarded Study doctrines, and defying the rite at a cost. *Live: debug event and doctrine list seen; Synod motions untested.*
- **2026-12-21, stage 10, one Canon slot.** Every branch has its canon in one slot, which follows Torah Tradition. *Live: seen for a Rabbinic rite and a change to Scripturalist.*
- **2026-12-21, stage 11, favor contracts, a prototype.** Three console-only contract chains that can end in a favor owed. For judging the idea. *Live: all three played to an ending.*

**Pioneer completion and teaching schools 2026-12-18, source built; live check pending.** A new frontier is celebrated in the study result itself. A vacant discipline receives a Great Work commentary Spark automatically; a held Spark can only be replaced by choice. The old delayed event is no longer scheduled. Three distinct students reaching the pioneered depth under a Rosh Yeshiva can establish a school without publication. [Details and probe](docs/implementation/2026-12-18-pioneer-completion.md).

**Migration-first settlement pacing 2026-12-18, Daniel's request; source built, demographic soak pending.** Six distinct new communities in four months exposed overlapping organic, invitation, and merchant routes. AI organic expansion now requires four excess adults sustained across four quarterly checks, a viable adult party, and no established community with jobs within reach; migration gets priority. Voluntary AI foundings share a three-year minimum interval, except player-issued calls, Norman history and refugee resettlement. Hosts can still invite, strongly favoring a vacant capital with positive or economically motivated outlook; named calls close on fulfillment, with a separate twenty-year renewal cooldown. News is local or directly relevant. See [migration-first pacing](docs/spec/2026-12-18-migration-first-and-founding-pacing.md) and the read-only console probe `kehillah_founding_debug.4`.

**Library author names 2026-12-18, source updated; live rendering pending.** Book bylines use linked personal names and nicknames without titles, including Moshe Rabbenu. Character tooltips retain their normal titles.

**One base reading per genre 2026-12-18, source built; live check pending.** Each tradition holds one base reading in Parshanut, Talmudics and Machshavah (Rabbanite: Midrash, Iyyun, Devotion); the rest open through tenets, books or teachers. Rashi starts with Peshat from Targum Onkelos, and the rite readings tooltip is a compact table. See [study rework](docs/spec/2026-12-14-study-rework.md), last section.

**Charter letter colors 2026-12-18, source updated; live rendering pending.** Charter terms use the Laws dashboard ratings: favorable green, harsh red, and intermediate terms uncolored. The existing full-line tooltips remain in place for Christian, Muslim and fallback charters.

**Study breakthroughs 2026-12-17, source implemented and live check pending.** Study results have method- and tier-specific passages, with next-course planning available as a separate choice. All 20 Torah breakthroughs use linked glossary context, and 124 first-draft scenes for the other Rabbinic core volumes are ready for Daniel's editorial review. **2026-12-18:** the Torah set was edited with Daniel and all 124 others were rewritten to that standard (one concrete puzzle, the turn shown, no scrollbar). Every insight now opens "One insight came to me as I read:", with the source tooltip on "insight" and separate translation-and-verse tooltips on Hebrew terms; the intro lines lost their paragraph break to run into it. Source and xTiger checked, not seen in game; the Yerushalmi and Kodashim/Tahorot citations still need Daniel's check. Next-course guidance points to reachable books and teachers. Study forecasts share the live calculation's authored factors and the scheme hover accounts for native modifiers. [Implementation and review notes](docs/implementation/2026-12-17-study-breakthroughs.md). **2026-12-18, other rites' books:** 14 insights added for the Samaritan Pentateuch (Peshat 1–5), Sefer Yetzirah and Hekhalot Rabbati (Mysticism 1–3 each) and Anan's Sefer ha-Mitzvot (Pesak 1–3), with a shared Mysticism setback line; wired into the insight lookup, the authored-result guard and the preview gallery (IDs 1700–2000). xTiger and the study-flow tests pass; not seen in game. Written from memory of the sources: the Anan entries rest on later Karaite reports, and chapter numbers for Sefer Yetzirah and Hekhalot Rabbati vary by edition. The Orit (15 insights across three tracks) is not written yet.
**Catalog audit 2026-12-18.** Nine fixes to existing catalog entries and 24 new works (catalog now 119 historical works), with Tradition allowed to teach for a rite's own law and priestly chain. Built and regenerated, xTiger and script tests clean on it, **not seen in game**. New works have no author characters, no insights and no spine marks; their writing requirements are first drafts. See [docs/implementation/2026-12-18-catalog-audit.md](docs/implementation/2026-12-18-catalog-audit.md), including two regeneration traps.

**Yeshiva Visit purposes 2026-12-17, source built; live check pending.** The planner distinguishes Study for Semicha from Seek Knowledge. Ordained rabbis such as Rashi can visit to meet a teacher or read from another library. Map pins preview an available scholar and up to two readings from the collection. Visitors can accept a teacher on arrival or pursue a book course with a 35% chance of an offer from an eligible teacher afterward. The native activity-purpose selector filters destinations before travel. Run `event kehillah_yeshiva_debug.13` to log eligibility and teacher candidates. Windows denied the process access needed to verify an isolated CK3 instance.

**Redeemed captive 2026-12-17, source built; live check pending.** The audience offers a modest settlement gift or travel money alongside the existing free choices. Learned captives prompt a Four Captives glossary reference from 1001 onward, an approximation preceding the surviving twelfth-century account. The patron receives one combined completion notice; other givers retain their own. See [implementation note](docs/implementation/2026-12-17-redeemed-captive.md).

**Householder audience 2026-12-17, source built; live check pending.** Newly counted families already at court receive an audience explaining household livelihood, communal earnings and the family calling, with a welcome or a paid meal. Registration remains automatic; arrivals and promotions retain their separate notices. See [implementation note](docs/implementation/2026-12-17-householder-audience.md).

**Biblical and tzadik traits 2026-12-17, source built; rendering pending.** Thirty historical profiles now have three authored personalities and one appropriate education, covering all history Saints and startup tzadik registry targets plus major biblical leaders and authors. Moshe keeps his approved profile; David gains Poet. Existing ancestry, other traits and recognition rules are preserved. [Full profile table and rationale](docs/implementation/2026-12-17-biblical-character-traits.md).

**Moshe Rabbenu 2026-12-17, historical character updated.** The existing Moses character is named Moshe with the nickname Rabbenu, five-star Learning education, and Stuttering, Just, Humble and Wrathful. Existing lineage and traits are preserved. A new campaign is needed for revised character history. [Characterization note](docs/implementation/2026-12-13-historical-sefer-authors.md#moshe-rabbenu-characterization-2026-12-17).

**Trade-route candidates 2026-12-17, source fixed; live check pending.** The vanilla route-creation event now applies its existing republic councillor exclusion to Kehillah rulers as well, both when checking for a candidate and when choosing candidates. Its same-path override is based on installed CK3 1.21.2; if no eligible courtier exists the event does not open. Trader appointment and trait acquisition remain vanilla. The game log confirmed that a Gabbai offered by the original event could not be appointed.

**Newcomer arrival text 2026-12-18, source fixed; rendering pending.** Arrival reason passages use the custom-localization character scope for names and origins. Neutral employment wording avoids contradicting the available job choices.

**Newcomer audiences 2026-12-17, source built; runtime check blocked.** New family offers open an event explaining their actual reason for coming. Up to three eligible job choices welcome and appoint the adult; other choices welcome without work or leave the offer for later. Meet them reopens a roster offer even without a vacancy. Accepted pogrom refugees receive employment audiences after shelter. Best-fit previews now respect native position restrictions, including female-only Mikvah Attendant. Six source checks pass; the Terra check could not establish process ownership. [Implementation, probes and publication block](docs/implementation/2026-12-17-arrival-audiences.md).

**Study event rewrite 2026-12-17, source built; runtime pending.** Retrospective, participant-aware results distinguish fundamentals, interpretation and failure. Same-work continuation leads, difficult next steps offer preparation, and recommendations explain their purpose and standing in the reader's rite. Earned rewards appear once. Standard concept hovers and cultural glossary terms clarify vocabulary. Synagogue backgrounds replace the generic temple hall, and the result branches to two explained alternative books. Follow-up links Moses to his historical character and removes automatic bullets from the Read explanation. The latest follow-up uses his personal name plus Rabbenu, explicitly labels opening-cost refunds, and previews the Read course, chance and potential rewards; 31 study checks pass. Twenty-six study checks pass; Terra could not establish process ownership because CIM access was denied. [Implementation and publication block](docs/implementation/2026-12-17-study-event-rewrite.md).

**Merchant search flow 2026-12-17, source updated; runtime pending.** New requests cost a nonrefundable 5-gold search fee, with purchase paid on arrival. AI search takes 14 days plus travel; untaken notices fall back after 30 days. Existing escrow is honored. Arrival prose describes haul quality, and an explicit Stewardship contest replaces automatic search-quality price adjustments. See the native-book-contract implementation addendum.

**Crisis opinion labels 2026-12-17, source checked; live rendering pending.** Added the missing aid and communal-prayer opinion names used by both neighbouring-community crisis events. Opinion amounts and durations are unchanged. A follow-up audit added the missing Recovery catalyst names and descriptions: The Community Recovers and The Community Fragments. All 17 crisis catalysts now have English names and descriptions; progress values are unchanged.

**Reading option tooltips 2026-12-17, live rendering pending.** Plain action labels replace duplicated method names and odds bands. The hover explains access through rite/tenet/teacher/book, expands personal aptitude and actual study aids, and names assigned teachers and partners. Displayed groups preserve the original chance arithmetic. Seven regression checks pass; xTiger has no new reports. [Details](docs/implementation/2026-12-17-study-course-presentation.md#reading-option-tooltip-details-2026-12-17).

**Book offer tooltip 2026-12-17, live check pending.** Dealer events now show at most three books, with contract stock generation capped accordingly. Shared delivery/refund details appear once in the event; discount lines distinguish contractor negotiation from buyer haggling. Contract offers lead with price and the reserved-funds/chest split, followed by copy and price factors. Repeated payment and seller lines are removed; the end-of-sale line notes the refund. Confirm numeric values and layout in game.

**Study course clarity and pacing 2026-12-17, live check pending.** Read/Unread sits beside the mastery heading. Scheme names distinguish Fundamentals, reading/target depth and lesser-book courses. Opening and completion prose distinguish the first Read from interpretation; completion titles show success/failure. Gentler Learning speed, capped teacher speed and a non-stacking quarter-course first-Read credit replace the combination that could reduce a course to days. The existing Confucian-style repeating scheme keeps one course per progress cycle. [Details and checks](docs/implementation/2026-12-17-study-course-presentation.md).

**Ledger clarity 2026-12-16, live check pending.** Widened frame, compact set spines, explicit read/unread status, Mastery tracks heading, trait-gated Seek a copy, and separate standing actions. Track names show bronze/silver/gold preparation with source breakdowns; unreached pips forecast success at their depth using current support. [Details and probe](docs/implementation/2026-12-16-ledger-proficiency.md).

**Seek New Books eligibility 2026-12-16, source fixed; live check pending.** The decision requires an open library with no outstanding book contract or copying commission. It no longer doubles as contract review; use the Library's Book Contract button. Short localized requirements replace the expanded internal merchant/Sofer checks. Existing contracts and their escrow are unchanged.

**Mutual-aid eligibility and alert 2026-12-16, live check pending.** Relief requires Affluence below Healthy or recovery after an attack. A small giving budget no longer qualifies a Healthy community to ask. **Appeal for Communal Aid** (or **Appeal for Rebuilding Aid**) uses letter-writing artwork. A **Communal Aid Available** top-bar alert opens the executable decision and is suppressed by an active appeal or cooldown. Decision and event text give hardship and rebuilding separate scenes and explain letter reach. Probe: `event kehillah_aid_debug.10`. [Details](docs/implementation/2026-12-16-mutual-aid-eligibility.md).

**Study retry 2026-12-16, live check pending.** Failed courses explain the result and offer a direct retry of the same book; the usual course choices follow. The partner passage no longer implies a successful result.

**Study scheme tooltips and invitations 2026-12-16, live check pending.** The success hover expands each book-chance factor, while its total uses the scheme's displayed chance. Study-agent invitations hide vanilla enticements and use a target-neutral effect description; the teacher selector describes the role and eligibility more plainly. The invitation override copies the installed CK3 1.21.2 interaction and must be reviewed after game updates. Check success factors, an invitation and a hostile-scheme invitation in game.

xTiger comparison: one new strict-scope report on the copied vanilla `add_to_agent_slot` effect's `scope:agent_slot`, which is supplied by the special interaction; no new fatal reports. The installed game is 1.21.2 and this xTiger build targets 1.20.

**Book benefits tooltip 2026-12-16, live rendering pending.** Reward headings align with their details, and study bonuses separate the read value, unread shelf value, and family cap into scannable lines. Check unread and read books, including commentaries and multi-reading works, in the Library.

**Study course choices 2026-12-16, live rendering pending.** The study opener shows a plain Read on the first course and per-reading odds on later courses for core texts. A completed track identifies itself. The option tooltip gives the exact chance and how to find help for that reading. Passage questions are available through Send a She'elah during an active course. [Flow and checks](docs/implementation/2026-12-16-first-read.md#choosing-a-reading).

**Study feedback 2026-12-16, live check pending.** The side feed reports a Yeshiva Visit teacher after the assignment succeeds and gives the reason a study partnership ended when known. A blocked writing scheme reports the actual blocker. The Siyum toast names the book and the completed reading method.

**Course of Study notices 2026-12-16, live check pending.** Leaving a Yeshiva Visit with an unfinished course and no copy at the next library ends the course. A saved home course resumes. The Learning feed names the library and book when a reading ends or becomes unavailable.

**Middle Eastern Quarter gates 2026-12-16, corrected from the Sura screenshot; live recheck pending.** The entrance has paired stone posts, followed by a modest gate, Daniel's twin-tower sandstone gate, and a fortified gatehouse. CK3 measures building percentages on the 1390 × 694 scene canvas. The four silhouettes and click masks now use the original narrow slot and share the painted road's ground line. Western, winter, and Asian variants use the original narrow-slot art.

**Constantinople and Apulia 2026-12-16, source built; live check pending.** Constantinople, Bari, Oria and Otranto start as Minhag Yerushalmi wherever their historical communities exist, including 1066 and 1178. This approximates local Palestinian-influenced traditions; existing saves are unchanged.

**Yishmael–Muhammad and Edom 2026-12-15, source built; live check pending.** One traditional, partly disputed genealogy joins the vanilla family at Murrah without replacing its history file. Esav and the eight Genesis kings of Edom have historical records and a history-only kingdom. [Sources and console probe](docs/implementation/2026-12-15-ishmael-edom.md).

**Tzadik roster 2026-12-17, source built; live check pending.** Supersedes the registry claims in the two 2026-12-15 entries below. Nothing had registered because a province holds only one saint and Mary has Jerusalem. Each tzadik now has a barony of their own, split by Jewish faith, and Hebron gets a temple at start. **2026-12-18 correction:** script could not move Mary, so Rachel never registered (the other six did); a copy of vanilla `saints.txt` now buries Mary at Ephesus from the start. Needs a new campaign to check. [Roster and checks](docs/implementation/2026-12-17-tzadik-roster.md).

**Matriarchs and Tzadekot 2026-12-15, source built; live check pending.** The patriarchs' marriages are recorded; Hagar/Keturah and her sons join the family tree. Sarah, Rivkah, Leah, Miriam and Devorah join Rachel in the Rabbinic Tzadikim registry. [Sources and save caveats](docs/implementation/2026-12-15-biblical-genealogies.md#2026-12-15-matriarchs-and-marriages).

**Tzadik registry repair 2026-12-15, source built; live check pending.** First-time registration now supplies an occupied province and the saint trait; an empty Hebron no longer blocks Avraham. Placeholder burial locations are hidden. Older saves retry annually or immediately with `event kehillah_ancestral_tombs_debug.2`; that event logs each figure. [Details](docs/implementation/2026-11-15-ancestral-tombs.md#2026-12-15-registry-repair--source-built-live-check-pending).

**Ancient leadership and tzadikim 2026-12-15, source built; live check pending.** Adds Judges, Saul, Hasmonean and Herodian family/title histories, prophet traits and Rabbinic tzadik recognition. Avraham’s obscured flag was removed as an unverified portrait-click fix. [Scope and live checks](docs/implementation/2026-12-15-ancient-leadership.md).

**Biblical genealogies 2026-12-15, source built; live check and wider character audit pending.** The tribal founders, representative branches, Moses and his sons, and the pedigrees of Joshua, Samuel and Ezra join the existing Davidic line back to Abraham. Later unknown links remain open. [Design and sources](docs/implementation/2026-12-15-biblical-genealogies.md).

**Rite heads in the Faith window, live rendering pending.** The existing Head of Rite slot displays the selected rite's scripted officeholder or Vacant. In the reported 1066 save, the logs confirmed Isaac HaLevi for Ashkenaz and Isaac ibn Ghiyyat for Sepharad; the save held Lay Leadership instead of its intended historical defaults for Bavli, Yerushalmi and Merkavah. The new one-time repair corrects those specific defaults in older saves. Restart to load the rite doctrine database and Faith GUI, then run `event kehillah_rite_head_debug.2` in an existing save to repair and inspect the offices immediately.

**Study rework APPROVED 2026-12-14, building in stages.** One Read per book, paid once ever, with an in-world event that teaches the book's reading and offers its tenet. Interpretation tracks on core texts, capped by tier (Divine 5, Prophetic 4, Foundational 3, Authoritative 2); the Torah's tracks become PaRDeS, with a new Remez reading. Rites hold readings from their tradition and tenets, replacing the rite score; a reading learned from a book or a teacher opens its track without the tenet. Commentaries give stacking bonuses to their targets; other books give family bonuses and their own rewards; non-rabbis bank study XP and can become Religious Scholars; deep study gives lasting family modifiers. Tooltips and study events are reworked last. [Spec and build order](docs/spec/2026-12-14-study-rework.md). The Seder Rav Amram double lock is the old rite score, removed in stage 1.

**Automatic Rite Leadership, live check pending.** Bavli and Yerushalmi recognize an eligible academy seat, retained through qualified succession and open to other same-rite Gaonates on vacancy. Ashkenaz and Sepharad select their foremost rabbi, and Merkavah includes adventurer and merchant rabbis. Judaism supplies Lay Leadership as the historical default for rites without a specific leadership doctrine; Bavli explicitly starts with Geonic Leadership. Check a fresh start for unwanted doctrine-change notifications. Custom Jewish rites can use these doctrines or Lay Leadership. Scholarly heads convene Synods, which no longer appoint heads. Geonic rites keep Kallah and their head has broader cherem and responsa access. Lucena starts with Scholarly community succession. Run `event kehillah_rite_head_debug.2` to refresh and log the recognized head of each rite. CK3 native Faith portraits continue to read native headship.

**Locked reading track tooltips 2026-12-14, live check pending.** The Learning window and book card name the scholar's rite and list the access conditions for the specific reading, including the rite's current recognition status. The tooltip identifies applicable Esotericism and Rabbanite access rules and names the standing the book needs when its reading slots are full.

**Historical sefarim dates and counties 2026-12-14, source updated; live check pending.** The 95 historical catalog entries use CK3 county names and single-year labels, including traditional Biblical dates. Ancient dates and single-county assignments are representative where a work developed over time or its origin is uncertain; display dates for BC works do not change the pre-game gameplay sentinel. Campaign-authored slots still show “Written in your age” because their original county is not recorded; existing campaign-authored works cannot reliably be backfilled. Check the ledger and book cards in game.

**Jerusalem heads Minhag Yerushalmi, live check pending.** The Land of Israel Gaonate's living academy seat carries a separate rite office. A qualified holder exercises rite-level cherem, hears teshuvah, and can judge books. The seat follows the academy if restored elsewhere, and the office follows eligible successors. Existing campaigns backfill on the yearly pulse or with `event kehillah_rite_head_debug.1`. CK3's native faith window still reads the engine's own headship.

**Jewish apostasy doctrine 2026-12-14, live check pending.** Jewish rites default to Shunned, preserving the existing -20 opinion; Criminal adds imprisonment grounds. The historical default is defined on Judaism and Minhag Bavli so a new game need not announce its adoption. Existing rites are seeded without overwriting choices, and the existing apostate trait is retained. Check a fresh start for the absence of a doctrine-change notification, and test conversion away and back, both doctrine settings and save migration; `event kapostasy.1` logs the chosen setting after reseeding.

**Jewish rite creation anointment fix 2026-12-14, live check pending.** Judaism now defaults to No Anointment, which does not require a spiritual head of faith. The inherited Imperial Anointment doctrine could block rite creation when the head was temporal or absent, while the creation screen did not offer an alternative. Check rite creation with both headship choices; existing saves may retain their saved doctrines.

**Reading milestones moved to the message feed 2026-12-14, live check pending.** Rite-wide status changes use a filterable Learning notification. It names the rite, gives the new status, counts living masters and supporting works, and names a highest-standing work when one exists. The Midrashic Interpretation notice links to the Torah's book tooltip. On a test save, `event kread.1` previews it, `event kread.2` adds courtier masters and runs recognition, and `event kread.3` reruns recognition from Unknown at the current score.

**Wandering Kehillah removed from new games 2026-12-14.** The old founder-test adventurer no longer receives its title at the 1066 start. The unheld title definition remains for existing-save compatibility; already-started saves may still contain it.

**Community Succession layout updated 2026-12-13, live check pending.** Candidate rows give the portrait and rank separate space and align name and skills, personal details, and succession controls in three bands. In-game, check long names and relationships, an endorsed candidate, and the score tooltip in a populated list.

**Without Work and Learning SOURCE FIXED 2026-12-13, live check pending.** Without Work opens a movable foreground roster tied to the selected community, with a short status on each row. Learning comes forward from the character screen, Library, and Spark notifications or events. In a 1066 Worms start, check roster scrolling, reopening, and closing the Quarter while the roster is open. Open Learning with the Ledger already open, then open the Ledger again from Learning.

**Library button alignment SOURCE FIXED 2026-12-13, live check pending.** My Studies, Ledger, and Acquire Books (or View Contract) each occupy one third of the toolbar. The missing-foundations badge sits at the upper-right corner of the coin with space before the label.

**Quarter placement 2026-12-13.** Building percentages now use the same 1206 by 556 canvas as the regional paintings. The first trade plot sits left of center in the foreground. The last trade site now sits between the market and school. Gate artwork, click mask, and badge share a 15%-wide slot at the rear entrance in both regions. Both regional layouts still need an in-game visual check.

**Historical sefarim author links SOURCE BUILT 2026-12-13, live check pending.** Each work shows one person or Anonymous. Torah, Neviim, and Ketuvim have direct character buttons for Moses, Joshua, and Ezra. Campaign authors take precedence. **2026-12-27: every named author now has a character** (16 new, 2 linked), unseen in the game. [Attributions and validation](docs/implementation/2026-12-13-historical-sefer-authors.md).

**Regional Davidic nesi'im SOURCE BUILT 2026-12-12, live check pending.** Hezekiah ben Solomon leads al-Gharbiya's Karaite community in 1066, with his line through Anan linked to the existing Ben David genealogy. Zakkai leads Mosul as Nasi in 1178. Fustat's title history records David ben Daniel between Mevorakh ben Saadya's two terms, and the Palestinian Gaonate records his father Daniel ben Azariah. [Sources and bookmark checks](docs/implementation/2026-12-12-regional-davidic-nesiim.md).

**Affluence footing raised 150 → 250, 2026-12-10, Daniel ("too low in general"); xTiger: no new reports; Employment tests 25/25; live check pending:** the employment baseline (footing + job earnings + funded employment − hardship + charter context) had dropped every old building, household, leader and town term but kept the old 150 footing, so a fully staffed Worms sat just under Healthy (~380) and a small founded community deep in Strained (~270). The footing is now `kehillah_prosperity_baseline_floor_value` = 250, the same as Stability's, and every Affluence tooltip reads it instead of a hardcoded 150. Estimates: Worms ~480 (Healthy), small founded ~370, a community with no work ~190. A founded community also starts at 250. If early communities still feel slow, the next lever is the earnings rate (100 Affluence per gold a month, at most 60 a job) in `scripts/kehillah_employment.py`. **Live check:** in a 1066 Worms start, hover Affluence in the Domain pane; Base should read +250 and the band Healthy within a few quarters.

**Startup roster and condition errors SOURCE FIXED 2026-12-09, main worktree; live recheck pending:** Historical Dayyan appointments now check the same clerical eligibility as the council seat. Ineligible scholars still register their households. The marriage doctrine and Bet Din venue checks now explicitly allow the cases that fall outside their special branches. In a fresh 1066 start, check the startup log for errors from these three scripts, and verify the Narbonne and Rome households and a player-planned Bet Din sitting.

**Startup GUI and localization errors SOURCE FIXED 2026-12-09, main worktree; live recheck pending:** Household and business portraits inherit their row context, the Sefarim card uses a background widget, and named startup text and duplicate keys use valid localization. The unnamed persistent-reader error at map entry remains unidentified. [Windows trace instructions](docs/testing/2026-12-09-script-performance.md#windows-trace-for-a-frozen-loading-screen).

**Study Torah and book-contract error flood SOURCE FIXED 2026-12-09, main worktree; live confirmation pending:** Study Torah now checks for an instructor, school, or partner before resolving optional scopes. Book-contract option previews skip the posting transaction, and the status view tolerates legacy requests awaiting migration. To verify in-game, reproduce the Study Torah tooltip and open the book-contract preference choices with no existing notice, then check `error.log` for repeated `kehillah_rosh_yeshiva`, `kehillah_yeshiva_enrolled`, `kehillah_bc_phase` or `kehillah_bc_serial` errors.

**Staffing and AI performance probes SOURCE BUILT 2026-12-09, live capture pending:** CK3's native Script Profiler records script timings, call counts, and AI weighting sites where the engine exposes them. A console-only comparison suspends recurring staffing on a test save. [Capture instructions and CSV summary](docs/testing/2026-12-09-script-performance.md).

**Native book contracts SOURCE BUILT 2026-12-09, main worktree; runtime verification pending:** Acquire More Books now posts a funded native contract, with budget/preferences, player/AI merchant and adventurer offers, exclusive acceptance, search/honesty events, native travel, two-to-four-book delivery, escrow-first purchases, refunds, fees and timeout fallback. The Library indicator shows dates, budget and contractor. Existing free dealer requests are honoured without a retrospective charge. Eleven automated checks pass. [Implementation, source precedents and live probes](docs/implementation/2026-12-09-native-book-contracts.md).

**Refugees go door to door, SOURCE BUILT 2026-12-09, Daniel's request; xTiger: no reports; live check pending:** phase 5, section 10 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md).

**What changed after a pogrom:**
- The band leaves the court it fled and asks the nearest safe community.
- Silver for the road or Close the gate sends it on to the next nearest community not yet asked, up to three doors. After that it takes to the road as wanderers.
- The event says how the last door answered ("The elders of Worms sent them on with silver for the road") and whether this quarter has room: work for N more hands, no work, or already crowded.
- Refugees taken in can't be asked to leave for 5 years.
- The AI's chance to take them in gets +30 with room and −20 when crowded.

**Live check:**
1. Run `event kehillah_refugee.0004`, so AI havens refuse.
2. Run `event kehillah_refugee.0003`: the band comes to you. Check the room line, then close the gate.
3. Watch debug.log for "walks on to the next door" twice, then "takes to the road".
4. Run `.0004` again to switch the refusal back off.

**Newcomers for AI communities, SOURCE BUILT 2026-12-09, Daniel's request; xTiger: no new reports; live check pending:** phase 4 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md).

**What AI communities do each quarter, before the roll:**
- They choose a setting: Closed while crowded (keeping families already listed); Recruiting while a post stands empty and funds are above the craft reserve; otherwise Open.
- They take in the first listed family they can, paying its fare.

**Live check:** run `kehillah_leave_debug.3` over a few game years. It now logs each AI community's setting and how many families are listed. Check that crowded communities read Closed, and that ones with empty posts and money go Recruiting and fill posts.

**Newcomers card, best fit, and the work-balance tooltip, SOURCE BUILT 2026-12-09, Daniel's playtest; xTiger: no reports in the changed files; Employment tests 25/25; live check pending:** revises phase 2 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md).

**Changes:**
- **The setting is a card.** It's headed "Newcomers" at the top of the roster section, says "Families come: Often" in words (the breakdown is on hover), and holds the three buttons. The separate header row is gone.
- **Send for a worker (phase 3) is dropped**, per Daniel: the roster is the only way families come. Instead, each listed family shows "Best fit: <post>, <aptitude level>". Its tooltip lists every empty post with the head's aptitude, and the listing notice ends with the same line.
- **Ma'aser is no longer explained in the Employment tooltips.** The tooltips now say "Relief for those without work" and "Relief from the Treasury", and the footnote is shorter. The mechanic is unchanged: 30% of trade taxes still offsets relief.

**Live check:**
1. Open the Employment window and check the Newcomers card: its words, the breakdown on hover, and the buttons.
2. List a family with `event kehillah_newcomers_debug.2`.
3. Check its Best fit line and that line's tooltip, plus the notice.
4. Check `error.log` after hovering.

**Library header menu SOURCE BUILT 2026-12-09, main worktree; live rendering pending:** My Studies, All Known Books and Acquire More Books replace the three utility icons beside the genre tabs. A header menu serves both Library views; missing-book/pending details remain in a small status hover. The attached pane keeps its native frame, with only three evenly expanding genre tabs. Five regression checks pass; no new xTiger diagnostic after accounting for shifted lines. [Implementation and live checklist](docs/implementation/2026-12-08-book-acquisition-flow.md#2026-12-09-header-menu).

**Sefer Inspiration rarity and skill labels UPDATED 2026-12-09, main worktree:** an author barred from clergy by their own rite rolls at one-twentieth the normal chance. Sefer Inspiration displays competent at 14, master at 22 and legendary at 30. [Rules and live checks](docs/implementation/2026-12-08-sefer-inspiration.md#2026-12-09-clerical-gender-and-skill-labels).

**Reading traditions FULL PROTOTYPE SOURCE BUILT 2026-12-10; live check pending.**
- **Reading notifications fixed in source 2026-12-13.** When a reading rises or falls, the toast body names its new standing and explains what it means for study access. This uses the toast's description field, which previously showed `DESCRIPTION`. Live rendering remains to be checked.
- **2026-12-11 revision approved, not built: tenets replace the rite reading score.** Rites hold readings from a tradition baseline plus favouring tenets (Literalism for Peshat, Pilpul for Iyyun, Hokhmah for Philosophy and so on). Books push tenet proposals at the Synod instead of a hidden yearly score. The state/score bullets below describe the prototype that will be removed. See the spec's "Revision 2026-12-11".
- **2026-12-12: retired tenets deleted** (Daniel). Talmud Torah, Ba'alei ha-Miqra, Emunah Temimah, Pesak, Pilpul, Ge'onut and Minhag Avoteinu are gone, with their loc and their save migration (both generators updated). Saves from before the 2026-11-14 faith revision that still hold one of them are no longer supported. Scholarly Study's Rabbanite name is now Oral Torah. The Sanhedrin's Pesak gate now checks Religious Law; it had checked the retired Pesak tenet and could never pass. The reading-tenet table in the spec (R1) uses live tenets only.
- **Readings depend on the rite.** Each rite holds every reading as Unknown, Emerging, Recognized or Normative. These states rise and fall yearly with the standing of the works that carry them, and the rite's players get a toast when one changes. A work offers the readings your rite recognizes, as many as its standing allows. Karaites get no Midrash or Iyyun.
- **Core texts take a teacher or a commentary.** The Tanakh and the Talmuds are mastered under a master (a yeshiva, or for two years after a Kallah its Gaon), or alone with a commentary in the reading. Unaided study is capped low.
- **The chavruta is a peer.** It no longer counts as a teacher.
- **Library rows use the family colours.** Each reading shows in its family colour.
- **Pioneers and the exceptional path.** A first mastery on a core text, in a reading the rite does not yet recognize, offers the first commentary of its kind: a guaranteed spark, and the next book carries the reading with extra reception. A sage who has mastered the course's reading may pass through and teach that one course.
- **Every book carries a reading.** Written books take one from their form (or the pioneer's reading) and feed the rite's trend. Twenty-three catalog works open a second reading at Esteemed standing.
- **Prototype UI.** Family icons with tooltips and a mastered/open fraction in the library cards and detail panels, one ribbon per mastered reading on the shelf spines, and a rite readings panel (state and rising/falling) behind a new button in the library toolbar.
- **Polish deferred** to the UI pass: the "?" for readings reachable through a known carrier, the best help in reach on each icon's tooltip, and the path in use on the option tooltips.

[Spec, build record and live checklist](docs/spec/2026-12-10-reading-traditions.md).

**Reading methods and Talmud instruction SOURCE BUILT 2026-12-09.** Learn Torah supports named, persistent approaches on twenty works. For Talmud, the tooltip shows each preparation contribution and the shared ceiling from studying alone, using a commentary, or learning with a teacher. The 1066 teachers at Mainz and Worms can guide Rashi through Nezikin on a Yeshiva Visit. [Spec and live checklist](docs/spec/2026-12-09-reading-methods-and-talmud-study.md).

**Book acquisition navigation and Library correction SOURCE FIXED 2026-12-09, main worktree; live recheck pending:** The missing-foundations alert now opens Seek a Book Merchant through a native interface effect; the previous variable-setting click was rejected by CK3. The Library uses one compact book shortcut with a warning/pending marker and hover details. The shortcut opens the decision for confirmation; the text block and wide action button are removed. Five regression checks pass. [Correction and live checklist](docs/implementation/2026-12-08-book-acquisition-flow.md#2026-12-09-correction-native-navigation-and-compact-library-controls).

**Books as scholarly tools SOURCE BUILT 2026-12-09, Daniel's request:** Named commentaries help readers master their base text. Mastered books strengthen Bet Din citations, sermons, sourced she'elot and public disputations. Living authors can request haskamot, and a Dayyan can ask the community leader to ban a recent book. [Scope and live checklist](docs/spec/2026-12-09-books-as-scholarly-tools.md). Live verification is pending.

**Newcomers roster in the Employment window, SOURCE BUILT 2026-12-09, Daniel's request; xTiger: no reports in the new files; Employment tests 25/25; live check pending:** phase 2 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md).

**What it does:**
- The Employment window has a **Newcomers** row under the auto-staffing switch: the chance a family comes this quarter (hover for its breakdown), and Closed / Open / Recruiting buttons. Closed lets listed families go on.
- A **Seeking a Place** block heads the post list: up to three families, with origin, family size, best skill, months left and **Take them in** (fare in the tooltip). With nobody listed, one line says why.
- The yearly outside-arrival roll is gone for players too, and wanderers no longer walk straight into a player's community: a player's families come only through the roster.
- Built by `scripts/kehillah_newcomers_ui.py`. Also fixes the Employment tests' stale job counts from the second-tier jobs.

**Live check:**
1. Open the Quarter's Employment window: the Newcomers row and the roster block show, the buttons press, and the hover tooltips read cleanly.
2. Use `event kehillah_newcomers_debug.2` to list a family, then check its row and press Take them in.
3. Switch to Closed: the row empties with "Not seeking newcomers just now."
4. Check `error.log` for tooltip errors after hovering.

**Newcomers roster, script SOURCE BUILT 2026-12-09, Daniel's request; xTiger: no reports in the new files; live check pending:** phase 1 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md).

**What it does:**
- Each quarter, while a post stands empty and the community isn't crowded or Closed, a family may be listed in one of three roster slots. They're drawn from the road first, then a crowded community's idle, then an ordinary family elsewhere, and only then a new family.
- Entries stay 3 quarters.
- Taking a family in pays the head's and spouse's fare. A crowded community pays its own fare, and its leader gains "Took in our families".
- The Recruiting setting adds 0.3 a month to institutional upkeep.

**Interim until phase 2:** AI communities take in from the roster and no longer use the yearly arrival roll. Players keep the old roll until the window exists.

**Live check:** on a community with an empty post, use the `kehillah_newcomers_debug` events in debug.log:
1. `.1` reports the setting, chance and slots.
2. `.2` lists a family; `.1` again shows it.
3. `.3` takes it in: funds fall, the family is at court, and "A Family Arrives" appears.
4. `.4` cycles the setting.
5. `.5` runs a quarter.

Also play 1-2 years and check `error.log` and AI communities' courts.

**Households explained, promotion on its own roll SOURCE BUILT 2026-12-09, Daniel's request; xTiger: no new reports in the touched files; live check pending:** phase 0 of [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md), section 6a.
- **Promotion is separate from arrivals.** Promoting a councillor or notable courtier to head his own household is rolled every year on its own, instead of only in a year with no departure or arrival roll. An arrival now always brings a family and never promotes anyone.
- **The Households tab explains itself.** A new top line reads "Householder families: N. Each adds to the community by its calling." Its tooltip says what a household is and how a family becomes one or stops being one.
- **Each family's card has a Calling line:** scholars give Greatness and spokesmen Stability, each shown as a size; merchants add Affluence through their wealth alone. The card grew from 112 to 134 high, and the list from 560 to 526 to make room.
- **Breakdown labels match the tab:** "Householder families, scholars" and so on.
- **Three notice titles** replace "A New Householder Family": "A Household of His Own", "A Family Arrives" and "Counted Among the Householders".

**Live check:** open the Households tab and hover the top line and a Calling line; check no text is clipped and `error.log` has no new lines. Then play a few years and read the notice titles as families are counted, promoted or arrive.

**Seek New Books: merchants or our Sofer SOURCE BUILT 2026-12-11, Daniel's request; xTiger clean on new files, live check pending:** the book decision opens a first screen choosing the book merchants or a commission from our Sofer (only with a Sofer in post). The Sofer suggests 1–3 works held nearby, or a repair job, with count, price, time and flaw chance set by his aptitude; copies reuse the library commission and a flawed copy arrives Worn. Merchants now lean rare and distant; the "uncommon works" leaning is gone. Budget options show the gold as a real cost. [Spec and checks](docs/spec/2026-12-11-sofer-suggestions.md).

**Book acquisition flow SOURCE BUILT 2026-12-08, main worktree; live check pending:** Missing Foundational Works opens the Library, with missing titles and Seek a Book Merchant. Requests need no scholarly unlock, bring a dealer in about three months, and guarantee an eligible missing foundation when an extant copy exists. Purchases use the communal chest on arrival. Scholarly requests are hidden until unlocked. Four regression checks pass. Native merchant/adventurer contracts remain proposed. [Implementation, scope and live checklist](docs/implementation/2026-12-08-book-acquisition-flow.md).

**Candidacy preview wording UPDATED 2026-12-08, main worktree:** Weigh Their Seat names the current successor separately from the projected rank by score. It shows the marriage disadvantage only for candidates who incur it. Live rendering check pending.

**Communal leadership alignment SOURCE BUILT 2026-12-08, main worktree:** The Laws tab keeps the leadership tiles and the charter below in the same layout when a style is chosen. The summary card shows whether a style has been chosen. Live rendering check pending.

**Sefer Inspiration SOURCE BUILT 2026-12-08, main worktree; live checks pending:** Jewish courtiers and guests can propose sefarim from their existing skills and experiences. Native sponsorship uses the book price and progress curve, shared quality events, and a manuscript review. The patron receives the book artifact. An exceptional work can enter the shared ledger and the patron's library. [Implementation and live checklist](docs/implementation/2026-12-08-sefer-inspiration.md).

**Sofer’s Room migration SOURCE BUILT 2026-12-08, main worktree; live checks pending:** new starts use Beit Midrash → Sofer’s Room → Scriptorium. Legacy synagogue workshops and Copyists annexes keep their benefits; the old workshop can still upgrade. Library, employment, continuity and crisis-damage paths recognize the new rooms. Beit Midrash has one additional internal slot per tier. Four migration checks pass. [Implementation and live checklist](docs/implementation/2026-12-08-sofer-room-migration.md).

**Income tooltip clarity SOURCE BUILT 2026-12-08, installed in main for Daniel’s manual validation:** Native workplace tax names link to explanations of staffed-job receipts, native office entries, modifiers and the95/5 split. Community Economy’s Taxes hover lists each staffed job’s contribution. Current per-workplace calculations and income amounts are preserved. No new validator error heading; rendering remains unverified. [Implementation and manual checklist](docs/implementation/2026-12-07-income-tooltip-clarity.md).

**Newcomers and the roster APPROVED 2026-12-09 (proposed 2026-12-08 after Daniel's playtest: "I didn't know how to invite more people to come to my community to work the vineyard I just built"); nothing built:** [newcomers and the roster](docs/spec/2026-12-08-newcomers-and-the-roster.md), step 6 of idle families. It has three parts, all in the Employment window, and replaces the hidden yearly outside-arrival roll:
- **A Newcomers setting** (Closed / Open / Recruiting): Recruiting costs a little each month and fills the roster faster.
- **A roster of up to three families seeking a place:** real characters drawn from wanderers first, then crowded communities nearby, then idle households, and only then new families. The player takes in the ones they want for a fare.
- **Send for a worker**, on each empty post: a family suited to that post arrives on the roster within weeks.

The AI uses the setting and the roster. The build has four phases: script, window, buttons, AI. Section 8's decisions stand as written: the roster is offers, and a family the player passes over does not come anyway. **Added 2026-12-09:** the roster never turns anyone away, in text or mechanics. Refugees stay outside it and go door to door: a pogrom's survivors ask up to three nearby communities in turn. Each door's event says whether there's work for them, and a band refused everywhere joins the wanderers. Those taken in are safe from Ask Families to Leave for 5 years (spec section 10). **Phase 0** (explaining households, and promotion on its own roll) can be built first.

**Real claims for Hezekiah's sons SOURCE BUILT 2026-12-08, live check pending.** David and Yitzhak start 1066 with scripted unpressed claims on `d_kehillah_baghdad` and `d_kehillah_exilarchate`, and Press Claim to Community Seat accepts an explicit claim as well as the old `kehillah_community_claims` variable list. Check that both character sheets show both claims, and that `error.log` has no claim errors. **Direction (Daniel, 2026-12-08):** retire the hidden list and the custom claim action in favour of real claims and something more generalizable. Keep them until the real claims are proven; David's list entry, claim inheritance and the displaced leader's return claim still use the list. This amends [community claims](docs/spec/2026-11-16-community-claims-and-exilarch-recognition.md), whose refusal finding covered only scripted *pressed* claims; CK3 also gives a living holder's children implicit claims.

**Byzantine cross necklaces SOURCE BUILT 2026-12-07, live check pending.** Jewish women who draw automatic Roads to Power Byzantine noble or court dress use gowns from the same regional pools with the cross-bearing variants excluded. Jewish queens and empresses use high-nobility gowns because the royal and imperial meshes include religious jewelry. Check 867 and later portraits in-game, including Ada and a non-Jewish comparison portrait.

**Scholarly Study and Books & Paper SOURCE BUILT 2026-12-07, live check pending.** A staffed Parchment Maker in a Jewish Quarter whose community rite has Scholarly Study produces 10% more Books & Paper when the market supplies its cattle. The existing quarter sync selects the workshop variant at the highest staffed tier, including in diaspora counties. xTiger flags the same vanilla 1.21 `trade_good_need` field used by the existing workshop. For the live probe, run `event kehillah_qm_debug.1` with a staffed Parchment Maker, then after changing the rite or vacating the post. Check that only the eligible workshop variant appears. With ample cattle, compare the holding's Books & Paper output before and after the rite change. Repeat with cattle unavailable.

**Kehillah of Kaifeng SOURCE BUILT 2026-12-07, live check pending.** The 1178 start has a modest Jewish Quarter at Kaifeng led by a fictional Radhanite merchant who knows Chinese and follows Minhag Bavli. Its library opens with the Tanakh. [Historical sources and verification](docs/implementation/2026-12-07-kaifeng-kehillah.md).

**Kehillah and ancient rabbinic title histories SOURCE BUILT 2026-12-07, live check pending.** Expanded Fustat, Kairouan, Lucena, Fez, Mainz, Worms, Narbonne, and Troyes. Added Yavneh, Galilean academies, and Tiberian Masoretes, and extended the patriarchate. See the [sources and modeling notes](docs/implementation/2026-12-07-community-and-rabbinic-history.md).

**Host arrest of Kehillah courtiers, 2026-12-07:** The non-Jewish AI host can use Imprison against an eligible adult Jewish courtier when it has a criminal reason. The quarterly check gives priority to the leader and uses the host's personality for the roll. [Implementation and live probe](docs/implementation/2026-12-07-host-arrest-of-courtiers.md). In-game verification is pending.

**Wanderers rejoin or found SOURCE BUILT 2026-12-07, Daniel's request; xTiger: one false positive (a 1.21 `trade_market` scope); live test pending:** step 4 of [idle families and sending away](docs/spec/2026-12-07-idle-families-and-sending-away.md). Families asked to leave with nowhere to go are on the global `kehillah_wanderers` list for up to 15 years, and the yearly pass works through it in three stages:
- **Rejoin:** each adult looks for a community within reach that is not crowded and has an open post, and joins it with spouse and children. Each community takes one family a year.
- **Found:** when 6 adults are on the road close together and a county nearby passes the Send Out Settlers site rule, the ablest man founds a community there with up to 8 adults and their families. At most one founding a year.
- **Elsewhere:** vanilla guests still go to gentile courts; one who becomes a courtier leaves the list.

**Live test:**
1. On a Kehillah leader, run `event kehillah_wanderer_debug.3`, which puts 7 adults on the road.
2. Run `event kehillah_wanderer_debug.1`, then `.2`, then `.1` again, and check debug.log.
3. Families should either join a nearby community with open posts (a player leader gets a "Families from the Road" message) or found a new community nearby, with the usual founding news.
4. Check error.log stayed clean.

**Book merchants pay from the communal chest; book contracts PROPOSED; shelf-keeping BUILT, 2026-12-07/08, Daniel's requests; xTiger clean on touched files; live test UNRUN:** dealer purchases and Seek a copy use the communal chest (a leader who wants to pay himself moves gold into the Treasury through vanilla). [Book contracts and the demand for books](docs/spec/2026-12-07-book-contracts-and-demand.md) supersedes the merchants spec's slice 3 (contracts not built). **Its section 7 is built (2026-12-08):** a Master Copyist mends 8-20 years of wear a year, foundational and fragile first; a copy turning Fragile brings "The Bindings Are Failing", offering to mend from the chest; the missing-foundations notice and Plan a Yeshiva Visit point to copying; dealers favour missing foundational works; Seek a copy needs Scholarly Circles or a Keeper of Books (AI and landed rulers not gated yet). [Checklist steps 9a-9d, 14-22](docs/testing/2026-12-07-book-merchants-test-checklist.md).

**Book merchants slice 1 BUILT 2026-12-07, Daniel approved the spec; xTiger clean on all new files; live test UNRUN:** [the spec](docs/spec/2026-12-07-book-merchants.md) and [checklist](docs/testing/2026-12-07-book-merchants-test-checklist.md). Each year a library may be visited by a dealer in books: 10% a year, raised by the Kahal Room, Prosperity, a city seat, the yeshiva's reach and a book-buyer reputation; capped at 40%, at most one visit every two years. The dealer is a nearby Jewish or non-Jewish merchant house, or a travelling dealer (a Radhanite before 900). He brings 2-3 named books the community lacks, never banned ones. Prices are set by rarity (how many libraries hold the work), demand in the rite, the dealer, the copy's condition and origin, and a Stewardship haggle duel. The player buys in "A Dealer in Books"; the AI buys at most one book in script. The gold goes to the dealer, and the copy arrives at once at its condition. Seek a copy and the commission slot are unchanged. Debug: `kehillah_book_merchant_debug.1`-`.5`. Slices 2 (redeeming looted books) and 3 (player merchants) are not built. **Open:** the 1.21 merchant check for slice 3.

**Second-tier jobs BUILT 2026-12-07, Daniel's request; xTiger: only the known 1.21 datafunction false positives every trade line shares; live check pending:** three trade second tiers that raised output without opening a post now open one, like every other trade's second tier. Olive Press II opens the **Oil Merchant** (Oil Store; sells oil, Stewardship). Dairy II opens the **Butter Maker** (Butter Churns; cattle and salt). Parchment Makers II opens the **Ink Maker** (Ink Works; dyes, Learning). They're catalogue entries in `scripts/kehillah_trades_catalog.json` with their own profession icons, and the full generator chain was rerun (trades, icons, building roles, quarter mirror, business positions, employment). They also close step 3's known overreach in [idle families and sending away](docs/spec/2026-12-07-idle-families-and-sending-away.md). **Live check:** build Olive Press II, Dairy II or Parchment Makers II in the Quarter, then check that the new post shows in the Businesses window and the employment list, with its icon, and can be filled.

**Sefer lifespans and the ledger polish BUILT 2026-12-07, Daniel's requests; xTiger clean for the touched files, library tests pass, live check pending:** a library copy now has a life of 100 that wears by 1 a year (two thirds with a Sofer's Workshop); it turns Worn at 67, Fragile at 34 and goes to the genizah at 0, and mending restores it. This keeps the expected century of the old yearly roll. Existing copies are seeded within their condition's band on the first pass. The Beit Midrash shows every held copy's condition and years left; the ledger shows them on the row's hover and in a new Your copy section of the card. The ledger also got a cleaner look: flat rows, quiet band headers with fold arrows, a left-aligned card with small ruled headings, a one-line "How you can raise it", and the "Banned and rise" spacing fixed. [Wear addendum](docs/implementation/2026-11-24-sefer-condition-and-genizah.md#6-addendum-2026-12-07-a-lifespan-instead-of-a-yearly-roll-and-years-left-shown), [ledger addendum](docs/implementation/2026-12-06-sefarim-ledger-redesign.md#addendum-2026-12-07-the-polish-pass).

**AI builds for work SOURCE BUILT 2026-12-07, Daniel's request; xTiger clean for the touched files; soak pending:** step 3 of [idle families and sending away](docs/spec/2026-12-07-idle-families-and-sending-away.md). Each AI leader stores a post weight every quarter. It's 6 + 4 per adult over the line (at most 40) while crowded, and -3 while posts stand empty. The 98 Quarter buildings that open a post, plus Craft Row, add it to their AI value. That includes the 22 generated trade annexes, through the `kehillah_trades.py` template too. Send Out Settlers already weighs the excess since step 1. (Correction 2026-12-07: the three generated second tiers that added no post now open one, see the entry above.) **Soak:** run `event kehillah_leave_debug.3`, play 5-10 years, then run it again. Each AI community's line shows buildings now against the last run, construction under way, employed, idle and excess adults, and both AI weights. It's the first check that the AI builds Quarter buildings at all.

**Ask Families to Leave and the unemployed-families alert SOURCE BUILT 2026-12-07, Daniel's request; xTiger clean for the new files; live test pending:** step 2 of [idle families and sending away](docs/spec/2026-12-07-idle-families-and-sending-away.md). While the community is crowded, the top bar shows "Struggling to Support Unemployed Families", and a click opens a new decision. The decision picks the adults the community can't support, the least able first, with an unemployed spouse and young children. It never picks the spouse or young child of a worker, the leader's house or close family, the player heir, anyone a player has pinned, officers or students. The player sees who will go in `kehillah_leave.0001` and pays their fares. They go to a community with an open post within reach, or else into the pool, joining the global `kehillah_wanderers` list for step 4. Kin who stay think less of the leader. The AI takes the decision only after two crowded quarters in a row, when nothing is being built and there isn't enough money to start something, or after a full year of crowding. **Live check:** on a crowded Worms, run `event kehillah_leave_debug.1`, which reports the counts and who would be chosen and sends no one; the log must show no FAIL lines. Then take the decision through the UI: check the alert, the decision tooltip, the event portraits and text, the message, and error.log.

**Jobs replace Synagogue room as the one population limit SOURCE BUILT 2026-12-07, Daniel's request; xTiger adds nothing but a fixed BOM warning; live soak pending:** step 1 of [idle families and sending away](docs/spec/2026-12-07-idle-families-and-sending-away.md). The Synagogue's room for families (2 + 1 per tier) and the leftover headcount ceiling are removed. A community is now crowded when more adults are without work than it can support: a quarter of able adults, at least 2 (`kehillah_idle_values.txt`). Outside families arrive only while the community isn't crowded and a post is open. Departing families go only to communities that would take newcomers. Grown sons may head households at any time. Births, travelling students, the modifier (renamed "Too Many Without Work"), the invitation letter, and Send Out Settlers (gate, AI weight, party size) all read the new crowding, and the settlers' party takes people without work first. Not yet built: steps 2-5 (the alert and the decision to ask families to leave, AI building weights, wanderers, and the Grant a Jewish Charter interaction). Known gap until step 2: automatic departures still pick the poorest household, not an idle one. **Live check:** run `kehillah_household_debug.1` on Worms. Confirm the idle, tolerated and excess counts and the crowded verdict. Then soak 10 years and watch AI household counts and `error.log`.

**Sefarim ledger redesign BUILT 2026-12-06, Daniel's request; xTiger clean for the touched files, library tests pass, live check pending:** the ledger lists works by band: Holy, Important, Unknown split into newly written / from afar / neglected, Contested and Rejected. It has one filter line (genres, copies, Watched, Disputed, Sets, order), an overview strip with each band's count and the works that moved lately, and a card beside the list. The card's Standing tab gives the tier, next-tier checklist, reception and what raises it; Why this standing gives the rite's reasons and the work's record; Connections gives its set, what it comments on, its commentaries and its author's other works. Players can watch works and are told when a watched work rises or falls in their rite. In the model, an Obscure work is New, Distant (another tradition's) or Neglected in each rite; this is display only, and standing rules are unchanged. Rashi, Tosafot and Rabbenu Hananel comment on the Bavli as a whole, and the Talmud volumes are Gemara on the Mishnah. Bavli Zeraim and Tahorot become the tractates Berakhot and Niddah. [Record and live checklist](docs/implementation/2026-12-06-sefarim-ledger-redesign.md).

**Treasury integrated into the main worktree, 2026-12-06, Daniel’s request:** Reconciled with the current Gaonate/Exilarchate/Kallah build and preserved the pending marriage/election edits. New institutional costs, dues, gifts and refunds select the public account consistently; dues are capped after rounding.46 targeted checks pass on a canonical generated copy; actual-main xTiger is unchanged against baseline (0 fatal,1029 errors,2068 warnings). No new live test or balance soak is claimed. [Integration and preservation record](docs/testing/2026-12-06-treasury-main-integration.md). Delivery through PR#93; earlier Treasury screenshots remain [published](https://steinbeard.github.io/jewishcommunities-playtests/#community-treasury-dec06).

**Gaonates BUILT 2026-12-06, Daniel's request; xTiger clean against baseline; not yet live-checked.** Proclaim a Gaonate (very hard) and Restore a Gaonate (easier, at or near a fallen Gaonate's site) replace Restore an Academy and its claim on headless academies; at most three living Gaonates per faith; only Gaonates are remembered when their seat falls; Sura, Pumbedita and the Land of Israel are seeded as fallen where no living academy carries them ([spec section 3](docs/spec/2026-12-05-yeshiva-academies-and-reach.md)). **The Exilarchate and the Geonim BUILT 2026-12-06** ([spec section 10](docs/spec/2026-12-06-exilarchate-and-geonim.md)): the House of David elects the Exilarch's successor through the engine's own election, an HRE-style title law on the seat (Exilarch and Geonim 2 votes, Davidic community leaders 1; vote in the seat's Succession view), the caliph confirms or the office lapses; Restore the Exilarchate; dues and Stability for communities under his seal; Geonim confirmed by the Exilarch, or withholding recognition; the senior Gaon heads the rite; 867 opens with a Davidic Exilarch and two rival sons. Press the Exilarch Claim removed. xTiger clean against baseline (plus tiger's known `same_faith_clergy` false positive). 50-year soak 867-917 PASS ([report](docs/testing/2026-12-06-exilarchate-soak.md): two successions, no lapse, one stale-modifier fix), which also records balance problems elsewhere: prosperity collapsing under 56,000 negative-gold wage errors, stability past Legendary, and dead-character variable-list errors.

**Yeshiva academies and reach BUILT 2026-12-05, Daniel's request for a general yeshiva rework that Bavel can build on; xTiger clean against baseline; live check run 2026-12-05, PASS on both bookmarks (867 Sura and Pumbedita Illustrious and geonic, Gaon flags, Baghdad not; 1066 geonic set; scatter, Restore event, reach counts, heading and tooltip), one loc newline bug fixed; round 2 PASS too (restore onto the Exilarch with Gaon style, claim, decision window, reach tooltips, Unrest decay over three quarters, a real scatter); 1 January pulse and AI restorer not reached; gallery commit local until pushed: [log](docs/testing/2026-12-05-yeshiva-academies-live-check.md):** [the spec](docs/spec/2026-12-05-yeshiva-academies-and-reach.md). Renown tier now sets a yeshiva's **reach**: Modest its own community, Respected and Renowned the vanilla medium and large distance bands, Illustrious everywhere. Reach drives a catchment term in student arrivals (+1 per yeshiva-less community, capped at 10), where alumni go home (never less than the nearby band), and AI she'elot (allowed beyond diplomatic range, weighted by tier). Each yeshiva's **name** lives on its community title and is mirrored onto its seat's county, the durable record. When a seat fails, its academy **scatters**; a connected leader (its last head or a student at court, or a community nearby) can **Restore an Academy** (decision and event, 100 prestige and 150 gold, or 500 gold to found one) and take its name, geonic mark and 60% of its renown. A living academy headless for five years can be claimed the same way; the old seat keeps its benches under its own name. **Moves are never scripted.** A closed set of **geonic** academies (Sura, Pumbedita, the Land of Israel, Baghdad 1178) styles a rabbi who heads one Gaon and qualifies for the Gaon's office. **Exilarch-Gaon:** no new title; he is Gaon when Baghdad's own yeshiva carries a geonic name and he heads it. **Persian struggle (FP3):** +1 renown a quarter in stabilisation, -1 in unrest. **867:** Sura Illustrious (150), Pumbedita a community at Anbar under Mattithiah Gaon (145), his successors at his court. No new UI beyond the yeshiva heading and a reach line in its renown tooltip. Debug: `kehillah_academy_debug.1`-`.6`.

**Community Treasury and leader salary SOURCE BUILT / CORE LIVE PASS / WRAPPED UP 2026-12-06, Daniel's request:** Native conversion sends95% of ordinary community receipts to Treasury and leaves5% as the leader's personal salary. Quarter construction, core staff/upkeep/relief, tribute and audited public actions use public funds. Zero payments are skipped; Kollel0.20 upkeep is a quarterly public institutional bill. Existing-save personal gold is preserved with a voluntary contribution decision; new authored bankrolls reserve up to25 personal gold. Terra verified settlement/guard/zero-funds isolation, actual25-gold contribution,28-Treasury construction, appointment succession and exact197-Treasury save/reload persistence.Automatic successor income refresh also passed after fixing missing character modifiers; final native UI shows the receipts.45 targeted tests pass; final validator has no new fatal/error heading (1028 errors,2068 warnings; one additional unrelated scope-inference warning). Existing stale-save immediate refresh, refreshed-income reload, fresh-start grants and balance soak remain unrun. Screenshots saved locally and [published to the testing gallery](https://steinbeard.github.io/jewishcommunities-playtests/#community-treasury-dec06) on Daniel’s subsequent request;8 annotated scenes,11 originals, hashes and live deployment verified. [Design](docs/spec/2026-12-05-community-treasury-and-leadership-salary.md), [actual live checks and remaining limits](docs/testing/2026-12-05-community-treasury-live-check.md). PR#93; not merged. **2026-12-07:** the voluntary contribution decision was removed at Daniel's request.

**Native Treasury funding LIVE VERIFIED 2026-12-05, Terra at Daniel's explicit request:** `monthly_treasury_from_non_vassals = 1` routes domicile income into Treasury and vanilla's Treasury income display. Domicile control on/off gave Treasury income 4.86/3.53 with personal monthly balance zero; ordinary private `monthly_income = 1` instead gave personal 1.05 without changing Treasury. Vassal-only conversion did not capture domicile income. An observed tick credited exactly 4.86 Treasury with no personal-gold double credit. This resolves the native recurring-income route for the tested sources; spending migration, other private sources and succession remain separate. [Matrix, actual cash, scope and limits](docs/testing/2026-12-05-treasury-conversion-live-probe.md). No production Treasury migration.

**Treasury prototype LIVE PROBE RUN 2026-12-05:** Luna entered Worms and verified native Treasury on the Kehillah using a standalone test copy with the rule and flag. Deposits and worker payments conserve funds. With a domicile +1 modifier active September–December, Treasury stayed at 20 and native/UI Treasury income at 0.00 while personal gold grew; ordinary events prevent attributing exact gold growth solely to the modifier. Salary-budget and liege-income candidates were only checked immediately and remain unverified. No production migration; game closed by owned PID. [Exact balances, error baseline and limits](docs/testing/2026-12-05-treasury-prototype-live-probe.md).

**Staffed Quarter income SOURCE BUILT 2026-12-04, Daniel's direction:** Removed positive direct building gold and broad domicile-income multipliers; synagogue, countinghouse, slaughterhouse, pledge store, strong room and fair stalls now contribute through their staffed jobs and existing domicile work-income mechanism. Kollel upkeep remains. Starting balance and vanilla UI require live verification; no native Treasury migration. [Design, source checks and live checklist](docs/implementation/2026-12-04-staffed-quarter-income.md).

**Worker income and Treasury feasibility 2026-12-04, Daniel's request:** Community job tax already flows through native domicile gold modifiers, reconciled against native position income; individual traders' retained earnings remain separate personal quarterly credits. A landless ruler can have a native Treasury, but no direct domicile-to-Treasury modifier was found. Moving the community economy safely needs live engine probes and an integrated conversion of costs, transfers, saves and succession; do not double the existing job income or sweep private gold. [Source findings and checklist](docs/implementation/2026-12-04-community-economy-income-audit.md#follow-up-worker-income-and-a-separate-treasury-daniel-2026-12-04). No Treasury migration implemented or live-verified.

**Community economy quarterly payment fix and vanilla-income audit 2026-12-04:** Three negative `add_gold` deductions (upkeep, staff pay, relief) now use positive `remove_short_term_gold` amounts in both generator template and generated script. Source audit: work and buildings use native domicile-income modifiers, but quarterly expenses and host tribute do not register as monthly costs in vanilla's top-bar balance. Daniel requires the values to register there; meeting this requires reconciling native deductions with actual payments and recipients, not adding modifiers on top of existing charges. [Audit and live checklist](docs/implementation/2026-12-04-community-economy-income-audit.md). Runtime validation remains pending: the Luna tester found no xTiger MCP tools in this session.

**CK3 1.21.1 port BUILT AND MERGED 2026-12-03, Daniel's request; live check RUN, 8 of 10 pass, 2 not run ([results](docs/testing/2026-12-03-ck3-1.21.1-live-check.md); found four pre-existing bugs, the worst a negative `add_gold` in `kehillah_employment_quarter_effect` at every first quarterly pulse):** [the port record and checklist](docs/implementation/2026-12-03-ck3-1.21.1-port.md). 20 whole-file and 108 by-name vanilla overrides were rebased against a 1.21.0.3 snapshot (`D:\ck3-base-1.21.0.3`). Key fixes: synagogue art (`judaism_religion` now `jewish_gfx`); 1.21.1's new Jewish appearance weights; the domicile building queue; the domicile window's move to window-local `DomicileWindow.*` state (bridge widget for our panels); loan repayment hook moved to `partially_repay_and_end_loan_story_effect`. xTiger errors equal unpatched master. Branch `ck3-1.21.1-port`.

**Money and Quarter building audit 2026-12-03:** [source audit](docs/implementation/2026-12-03-money-and-building-audit.md) traces native work income, quarterly expenses and tribute, inventories direct building gold effects, and records the live reconciliation needed before rebalancing. The Community Economy label now says Work balance, with timing and exclusions explained; it is an estimate, not total treasury net. No building income or payment mechanics changed; runtime and tooltip rendering remain unverified.

**Starting appointments and religious offices updated 2026-12-02:** Bookmark staffing is deferred during setup, then runs once before the first day after the courts and Quarter are initialized; automatic staffing and held vacancies remain respected. The synagogue Shammash and Gabbai, Bet Din Shamash and study-house Tutor follow Clerical Gender, alongside existing religious teaching offices. Administrative support roles remain open. The court-position Ne'eman is now Keeper of the Communal Chest; the intrigue councillor retains Ne'eman. Runtime verification pending.

**Quarter trade sites and gate art updated 2026-12-13:** Player testing found the market still crossing a road, the vacant woodland plot too low, and the Middle Eastern gate missing after the GUI offset. The three trade sites now sit in open areas of the square, and their vacant sites use the build marker without woodland art. The normal gate widget is restored. Repacked gate sprites and click masks use a wider shared slot to move the Middle Eastern gate towards the painted opening and preserve the Western art footprint. Live rendering remains pending.

**Quarter placement refinement 2026-12-12:** Pulled the rear trade sites forward from the painted houses and moved the lower trade site below the main road. The Beit Midrash and Kahal House are 10% larger, the Hekdesh and rear trade sites are smaller, and the lower trade site is slightly larger. The trade sites still accept any trade building. Live rendering remains pending.

**Quarter layout experiment 2026-12-02:** Moved the Beit Midrash and Kahal House into the former front-right flexible and front-left Hekdesh positions; moved those sites back. The flexible site occupied by the Market in the screenshots was moved upward off the road, and the Hekdesh site slightly inward. Troyes and Fustat screenshots showed both regional layouts; a follow-up moved the two institutions modestly inward and the Bet Midrash upward. Refined placement and overlap across tiers and older saves remain unverified.

**Workplace input and experience tooltips updated 2026-12-02:** Equal-height rows spell out input names. Each colored input shows delivered and required quantities for staffed district buildings or market data where applicable. Gold tooltips list signed changes relative to base gold, using the existing output bands. The experience stage has its own tooltip for XP, monthly progress and the current gold contribution of experience alone. Live rendering remains unverified.

**Workplace aptitude and starting employment updated 2026-12-02:** The job picker and row grade the worker on skill, personality and experience. Premises, resources and wages paid still affect production. The initial staffing timing is superseded by the starting appointments update above. Live checks are pending.

**Religious appointments updated 2026-12-02:** The community's Clerical Gender doctrine governs the cantor, preacher, Maggid, academy heads and Sofer, as well as the adventurer Dayyan. The Mikvah Attendant serves women at the ritual bath and is a women-only post. Trades, economic offices and support roles such as the Copyist, Shochet and Bodek remain open to otherwise eligible residents of either gender. The native appointment picker and automatic staffing use the same qualifications. Live checks are pending.

**Building panel simplified 2026-12-02:** Removed the per-worker inspectors from Quarter building details so staffing no longer pushes building effects down. Worker information and appointment controls remain in Community Economy. Compact portraits are a possible follow-up; in-game rendering remains unverified.

**Community economy balance updated 2026-12-02:** Independent trades gain 0.16 base monthly communal tax from local customers before aptitude and supply effects. Specialists retain their existing income potential. Monthly communal salaries are 0.015 per official, basic needs are 0.004 per adult, and relief starts at 0.012 per resident in need before care and ma'aser. A model with ten adults, eight occupied residents, seven salaried officials and one low-output trade now returns about +0.02 gold per month. Communities with little earned income can still run a deficit. Live treasury verification is pending.

**Community staffing updated 2026-12-02:** Automatic staffing uses the native court-position candidate list and aptitude score, skipping residents already enrolled in study or assigned to a trade route. The community-wide switch still controls initial and quarterly staffing. A player's dismissal holds that individual vacancy until an appointment. Normal departures, migration and position cleanup leave vacancies eligible for automatic staffing. The live dismissal and reassignment check is pending.

**Community Economy header revised 2026-12-02:** Workforce totals include study and route work, with the Without work roster one click away. The ledger leads with monthly net gold, with taxes and total expenses below it. The expenses tooltip breaks out salaries, basic needs and communal relief. Workforce labels and counts share one line. Monthly gold and pillar contributions use equal-width cards, aligned headings and matching rows. Small gold and blue accents distinguish the cards. Rendering of the revised overview is pending.

**Community workplace manager BUILT AND CORE UI LIVE-VERIFIED, 2026-12-01, Daniel’s approved redesign:** [design](docs/spec/2026-12-01-community-workplace-manager.md) and [actual checks](docs/testing/2026-12-01-workplace-manager-live-check.md). A wider overlay groups all 65 jobs by workplace, puts vacancies first, and provides a selected-job inspector with base/actual output, resident, experience and native Appoint/Replace/Dismiss. Residents and grouped development are secondary views; an opaque ledger popup keeps finances out of the staffing flow. Native appointment, replacement picker, dismissal, fold/scroll/navigation, development labels and ledger rendering passed in one owned Terra instance, with final GUI/loc reloads. Four numeric parser errors are fixed and absent on boot. 27 focused checks pass; underlying quarterly accounting, long-term progression and market delivery remain unverified. Source is in the shared main worktree, experimental rule unchanged; legacy pane preserved. This combined review includes PR #88’s earlier test/gallery records and supersedes its current UI/parser failures without erasing historical captures.

**Employment rebuild validation STOPPED 2026-11-29:** Daniel reported that launch crashed his computer. [Incident record](docs/testing/2026-11-29-employment-launch-incident.md). Windows confirms an unclean restart, with no recorded bugcheck or new CK3 crash dump identifying a cause. New experimental employment code is partially built behind an opt-in rule in the main worktree; it is not validated or ready for campaign use. Two new startup UI faults were corrected from logs without relaunching. No further live attempt until Daniel directs it.

**Employment-led economy rebuild PROPOSED 2026-11-29, Daniel’s request for a first pass; not applied to CK3:** [the replacement spec](docs/spec/2026-11-29-employment-economy-rebuild.md) covers one occupation per person across the building-linked roles, personal experience modifiers, Sofer/Copyist placement, differentiated job weights, resource/funding effects, employment hardship and continuous need/surplus-based tzedakah. [The executable balance model](docs/testing/models/2026-11-29-employment-rebuild/README.md) inventories65 roles and compares commercial/scholarly/fortified mixes;16 algebra checks and an offline interaction check pass. Native construction legality, payroll/supply readers, actual event incentives and browser rendering remain unverified. The current resident/household implementation remains active; no game code or campaign was changed by this proposal. Continues PR #87.

**Documented 1066 leaders for Rome, Alexandria, Narbonne and Palermo SOURCE BUILT 2026-11-29, Daniel's request; live check UNRUN:** [the record and checklist](docs/implementation/2026-11-29-documented-1066-leaders.md).

**Resident work and shared household wealth SOURCE BUILT 2026-11-29, Daniel’s redesign; live checks UNRUN:** [the revision](docs/spec/2026-11-29-resident-work-and-household-wealth.md) removes family-wide employment limits/commitments in favor of one post and a personal commitment per resident. Multiple commercial earners improve ONE family wealth target with diminishing returns (strongest posting +5 second/+2.5 third, capped35); institutional work keeps its own benefits. Independent workers receive a small conserved quarterly support transfer from existing funds, never flat Affluence/headcount points. Separate Factor/Banker flags prevent last-job overwrite. Available residents/People and family-earner/affiliation tooltips replace the head-only UI. [Validation/live guide](docs/testing/2026-11-29-resident-work-and-household-wealth.md):40 focused checks pass and xTiger adds no finding; Luna deferred because only Daniel’s human campaign was identifiable, leaving it untouched. No new capture/runtime pass. Supersedes the family-wide portions of the earlier open-courtier spec; apprentices and family traditions remain future work. Continues PR #87, main worktree.

**Fustat 1066 leadership SOURCE BUILT 2026-11-29, Daniel's request; live check UNRUN:** [the record and checklist](docs/implementation/2026-11-29-fustat-1066-leadership.md). Yehuda ben Saadya leads Fustat as Nagid, his brother Mevorakh and his predecessor Eli ben Amram are courtiers, and Eli is in the title history.

**Building tooltips list positions once (Daniel, 2026-11-29) SOURCE BUILT; live check UNRUN:** each Quarter building shows one "Unlocks:" list, and every position name opens its court-position tooltip. After changing which buildings open a position, run `python -X utf8 scripts/kehillah_building_roles.py` (before the office and post generators).

**Jewish quarter district mirrors the Quarter: BUILT and LIVE-TESTED 2026-11-29 (Daniel chose fixed slots):** [the spec](docs/spec/2026-11-29-quarter-district-mirror.md) and [screenshots](docs/testing/screenshots/2026-11-29-quarter-mirror/).
- The host-map district now shows the community's Synagogue, Market, Hekdesh, Workshops, Bankers' Row and Funduq, tier for tier, each with its own market needs. One sync effect, with the domicile as the only source of truth, runs quarterly and on every finished building.
- The primary ("Jewish Lane") is fixed, with 7 slots.
- Live rules learned: gate the primary on a flag set around `add_regular_district`; never use `replace_building_effect` (it destroyed the primary); upgrade with `add_building`; name district buildings with the bare key.
- Next slice: positions feeling shortages, and Affluence reading the new needs.

**Posts portraits** (Daniel spotted them clipping): scaled, not resized; live PASS 2026-11-29.

**Live sweep 2026-11-29, Daniel's request; six Sonnet rounds, all found UI bugs FIXED and re-verified live:** [the log](docs/testing/2026-11-29-live-test-sweep.md) and [downscaled screenshots](docs/testing/screenshots/2026-11-29-live-sweep/). Fixed:
- the Posts tab (buttons over text, drifting columns, last row and last Plan card cut, uneven cards);
- the red "Requires" lines;
- offices missing from building tooltips;
- six raw-key loc typos;
- the Community header jumping between tabs;
- stale household and advice text;
- the error floods: `cp:` council links (148–178), `change_variable` on unset sparks (28), the no-mother founding news (30) and 54 files without a BOM.

**Open for Daniel:**
- the regional news toast flood in the first winter;
- court-window clutter at full build-out (an Offices pane);
- pre-existing crisis-phase, rival-credit and yeshiva-tenet errors.

**Kehillah of Jaén SOURCE BUILT 2026-11-29, Daniel's request; xTiger adds only the usual `_article` tip, live check UNRUN:** a new community in `c_andujar`. In 867 it is led by Ezra ibn Shaprut, Hasdai's grandfather, known only from Hasdai's patronymic. In 1066 it has a representative lay leader, Shmuel, at tier 1 (modest). It is recorded as lost to the Almohads in 1169 (row LC024), like the other Andalusi seats. Sources found no dated record of Jaén's Jews before 1246 beyond the Ibn Shaprut tradition (Spanish Wikipedia's *Judería de Jaén* says Hasdai's father built a synagogue there; unsourced). The 1066 seat and the 1169 loss are editorial and reversible. The spike generator now takes an 867 table (`H867`). **Open: 867 Iberia is thin.** Córdoba and Jaén are its only seats against about 18 in 1066. Strong 9th-century candidates: Lucena (Natronai Gaon's responsum, about 850s), Zaragoza (Bodo is already there with no seat), Barcelona and Mérida. **Live checks:** start 867 and find the Jaén Quarter under Ezra; start 1066 and find Shmuel's tier-1 Quarter; start 1178 and find Jaén among the former sites.

**Dead and historical leaders keep their style SOURCE BUILT 2026-11-29, Daniel's request; xTiger adds no finding, live check UNRUN:** a dead Kehillah leader no longer falls back to "Duke". The 2026-11-15 dead-leader ranks key on leader flags, but leaders who died before the bookmark never had one, and ordinary flags may not be readable on the dead. Now every dead past holder of a Kehillah title gets a dead-character flag (Parnas; Rav with the Rabbi trait; Gaon for the Gaonate and rabbis of Sura, Pumbedita and Kairouan; Exilarch for the Exilarchate), at game start for 91 authored titles and on each succession for any title, runtime-founded included. A title-keyed "Parnas" entry backs up the authored titles; Gaon Ravina already worked that way (`titles = { d_kehillah_sura }`). [Effect and notes](common/scripted_effects/kehillah_dead_leader_style_effects.txt). **Live checks:** (1) at the 1066 Worms start, open the title history of a community with pre-1066 holders (Sura, the Gaonate, Baghdad) and confirm the dead holders read Rav/Gaon/Exilarch/Parnas, not Duke; (2) slay Isaac and confirm he reads "Rav" once dead; (3) make a leader Nagid, slay him, and check that he reads "Nagid". If he reads "Rav" or "Parnas", ordinary flags are not visible on the dead, and the higher runtime offices need an on_death snapshot. **Open:** that snapshot, if check 3 fails.

**Posts open to every courtier SOURCE BUILT 2026-11-29, Daniel's request; live test UNRUN:** [the spec](docs/spec/2026-11-29-posts-open-to-all-courtiers.md) supersedes the Ba'al Bayit-only rule. Any Jewish adult courtier may hold one of the fourteen household posts, one per person. A member of a registered household (head, wife or son) still earns that household its livelihood and shares one post with the rest of the household. Anyone else runs the premises for its output only. The AI prefers household members. 32 focused checks pass; xTiger adds no finding.

**Communal offices SOURCE BUILT 2026-11-29, Daniel's request; live test UNRUN:** [the spec](docs/spec/2026-11-29-communal-offices.md) adds 46 native court positions, one for each Quarter building, upgrade tier and internal building that had no post (Shammash, Chazzan, Darshan, Ne'eman, Bodek, Gatekeeper, Gabbai of the Kuppah, Keeper of Books, and more), generated from `scripts/kehillah_office_catalog.json`. Any adult same-faith courtier may hold one office, so the posts do not compete for the few households. Each gives an aptitude-scaled native modifier, and Stability/Greatness offices add a small pillar term to the buildings row while filled. Offices are non-political (excluded from the civic trigger). xTiger adds no finding. [Test checklist](docs/testing/2026-11-29-communal-offices-test-checklist.md). Open: balance, candidacy notables, an Offices pane, real icons.

**Community pane and post text SOURCE BUILT 2026-11-29, Daniel's screenshot review; live check UNRUN:** [the record and checklist](docs/testing/2026-11-29-community-pane-and-posts-text.md). "Communal economy" becomes "Community", with richer family cards and a tooltip that shows where sustainable wealth comes from; Households and Posts fit beside the Quarter window; post text drops rules, percentages and pillar numbers; Kosher Shambles is renamed Market Stalls. **Backlog (Daniel, 2026-11-29): make the Light/Ordinary/Heavy assessment a law.** Its buttons are removed from the pane, so until the law exists a community keeps its current rate. Government laws have crash history (implementation doc §6, §8): build it with a live test.

**Household Posts and personal experience SOURCE BUILT 2026-11-29, Daniel’s approval; live checks UNRUN:** [the first-slice spec](docs/spec/2026-11-29-household-posts-and-experience.md) adds Plan posts with missing-premises/where/benefit guidance and native parent-inspector links, preview post labels and new-premises vacancy notices. Study-house Tutor and Hekdesh Provisioner compete with twelve commercial posts for the same households, adding Greatness/piety or Stability. All fourteen posts gain bounded person/job-specific quarterly experience, skill/trait aptitude and learning rates, and modest gold/institutional premiums; integer goods remain unchanged. Family traditions and additional commercial annexes remain later slices. [Validation and live guide](docs/testing/2026-11-29-household-posts-and-experience.md): 31 focused checks pass; no new feature validator errors. Luna deferred control because the running process lacked an isolated profile marker; Daniel confirmed his human game uses this main worktree. No new capture or runtime pass is claimed. Continues PR #87.

**Household births PROTOTYPE SOURCE BUILT 2026-11-29, Daniel's request; live test UNRUN:** [the spec](docs/spec/2026-11-29-household-births.md). The engine lets two unlanded parents keep one living child (0 on a 50% roll), and no modifier raises that limit. The Ba'al Bayit marker now adds `fertility = 0.2`. A yearly roll (`kehillah_household_births_effect`, the end of the household yearly pass) makes an AI householder's wife (16-39) pregnant through `make_pregnant`: 30% a year, -8 per living child, halved from 35, while the couple is below 2-4 living children (by household wealth) and the Quarter has room. **Open question:** whether `make_pregnant` gets past the engine limit; `event kehillah_household_debug.15` settles it, with a `create_character` fallback in spec §3. xTiger adds no finding. [Test checklist](docs/testing/2026-11-29-household-births-test-checklist.md).

**Business action inset SOURCE BUILT 2026-11-29, Daniel’s follow-up; isolated visual retest UNRUN:** [the alignment note](docs/testing/2026-11-29-business-action-alignment.md) narrows Appoint/Replace/Dismiss from 130 to 110 units and the inner row from 480 to 460, retaining text width and four-row density. Seventeen focused business/advice checks pass; xTiger adds no finding against this session’s baseline. Luna could not confirm the remaining CK3 process used the isolated profile, so stopped; no valid new capture/pass is claimed and the gallery is unchanged. Continues PR #87; no gameplay changes.

**Business visual iteration BUILT 2026-11-28, Daniel’s screenshot review; representative Luna checks PASS:** [the implementation note](docs/implementation/2026-11-28-business-ui-visual-iteration.md) fixes header sizing, compacts business rows, aligns actions, exposes available households and built-tier staffing payoffs, shortens Communal Banker, promotes the actionable Affluence summary and replaces dark business glyphs with bright code-native SVG/DDS symbols. Twenty-five focused checks pass and xTiger adds no finding. [Live results](docs/testing/2026-11-28-business-visual-iteration.md) verify four rows/forecasts, available count, header/close control, occupied layout and native picker, brighter Court glyphs, unclipped banker title and summary-before-baseline. Full-resolution review caught a tight action border; a second owned run verified the corrected inset. Continues PR #87, with no economy balance changes. The same gallery now has seventeen captures, with the final compact view, gold roles and Domain summary first.

**Business-role icons BUILT 2026-11-27, Daniel’s placeholder report; representative Luna rendering PASS:** [the implementation note](docs/implementation/2026-11-27-business-role-icons.md) supplies all twelve native key-named court-position DDS files from the existing profession art and adds matching 24px roster-heading icons. The catalog/generator owns the mapping and binary regeneration. Three older missing role textures are supplied too; all twenty custom court-position keys now resolve to local DDS files. Twenty-three focused checks pass; xTiger adds no finding. Luna verified three native business-role glyphs and two roster headings without checkerboards/overlap; the three older roles are source-checked, not live-tested. The same live gallery now has thirteen captures, including full-resolution icon checks and the saved eligibility/navigation/helper cases. Future useful game-only test captures should be added there after collection. Continues PR #87; no gameplay changes.

**Business UI and Affluence guidance BUILT 2026-11-27, Daniel’s request; core Luna checks PASS, manual alert-icon/construction checks UNRUN:** [the addendum](docs/spec/2026-11-27-business-guidance-and-ui.md) polishes household/business rows and tabs, adds utilization/household/seasonal-growth guidance to Domain Affluence and Quarter-driver tooltips, and gives Domain a direct Manage businesses control. A staffing alert requires a real native-eligible candidate for an actually vacant post; lower-priority craft expansion advice requires no vacancies, a spare eligible head, actual Craft Row room, peace, charter permission, no active construction, a reserve and an unbuilt universal trade. Native interface-only alert clicks open the Quarter without hiring/building automatically; the utilization button selects Businesses. Domain controls use a tested staged opener. Luna verified row/eligibility states, the Domain Affluence hover, both Domain navigation states and the native alert Quarter-view helper. Manual staffing-icon click, automatic scan timing, the separate Quarter-driver hover and construction setup remain UNRUN. Twenty-one focused checks pass; xTiger remains at baseline (0 fatal, 579 errors, 776 warnings), with no new finding. [Live/checklist record](docs/testing/2026-11-27-business-guidance-live-check.md). Continues PR #87; no economy balance or unresolved native-market claim changes.

**Playtest screenshot gallery PUBLISHED 2026-11-27, Daniel’s request:** [the live GitHub Pages gallery](https://steinbeard.github.io/jewishcommunities-playtests/) shows four actual saved game-only captures of household wealth, vacancies, the corrected native picker and a staffed dyers’ workshop. Captions distinguish earlier revisions and separate disposable campaigns; desktop/browser captures were excluded. [Source, provenance and publication checks](docs/testing/gallery/2026-11-27/README.md). Hosted separately to preserve the existing player wiki. **Afternoon update 2026-11-27:** now six captures, adding the polished Businesses panel and actual Domain Affluence hover; hosted HTML/all six PNG hashes match source. Browser interaction QA was unavailable. Continues PR #87.

**Court pressure and population SOURCE BUILT 2026-11-29, Daniel approved; xTiger-clean, live test UNRUN:** [the spec](docs/spec/2026-11-29-court-pressure-and-population.md) and the [implementation record](docs/implementation/2026-11-29-court-pressure-and-population.md) (departures, UI inventory, live checklist). Stability now centres on the Bet Din: a court-pressure backlog grows with households, hard-natured heads, rivalries and crowding and is relieved by rulings (great 20, good 10, poor 3, scaled by the charter's jurisdiction), replacing the overdue penalty; a lasting court authority (Ignored/Heeded/Respected/Revered, capped by jurisdiction) replaces the case and session Stability deeds. Stability floor 250; the Synagogue's points move to Stability; households feed Greatness (8 each) so the card's description reflects size. Room for families comes from Synagogue tiers (replacing the Prosperity cap and V33 courtier capacity), with crowding. Litigants are cast by temper and relations from this and nearby communities, never a player or a player's family; civil cases end with the loser's rolled response, and royal appeal/arbitration lets a loser take a ruling to the lord's court or qadi. A young daughter community may seat its mother's leader. NOT BUILT: limited local livelihoods (waits for the household posts slice), the AI cherem rule, calibration. Bet Din planner add-ons wait for Daniel's direction.

**Family-operated businesses BUILT 2026-11-27, Daniel's approval; manual hire and backend hire/revoke PASS, native market delivery pending:** [the revised spec](docs/spec/2026-11-27-family-operated-businesses.md) replaces pooled Workshop/Trading/Credit assignments with 12 named, unpaid court positions restricted to current non-leading Baalei Batim, one business per household. Vacancies stop goods and operating income; production sums all operating communities at the same site, with relocation/dissolution cleanup. Existing political-office checks exclude economic jobs, so business employment alone does not anchor a family or block council recruitment. The Quarter now has a utilization summary, vacancy-first Businesses roster, native appointment/replacement/dismissal controls, building-inspector status and pin vacancy indicators. Household assets/assessments and Kahal House ceilings remain. 17 focused checks pass; xTiger's only new errors are verified 1.21 production/type-scope gaps. Luna verified the corrected native picker (one eligible Ba'al Bayit, No Cost) and immediate utilization 0/4 → 1/4 without diagnostic refresh; scripted hire/revoke also verified dye output/income 0/0 → 1/0.10 → 0/0 and unchanged civic-seat count. A paused native market read remained zero despite the province modifier; the time-advanced follow-up was blocked and remains UNRUN. Shared-site/lifecycle/DLC transactions and calibration remain pending. See [actual validation and remaining checklist](docs/testing/2026-11-27-family-businesses-live-playtest-log.md). Continues draft PR #87; this supersedes the pooled-assignment implementation and audit below.

**Household economy audit and live validation guide DOCUMENTED 2026-11-27:** [the runbook](docs/testing/2026-11-27-household-affluence-validation-guide.md) separates missing features from source-wired and live-verified behavior. Workshop assignment is the household-card button using pooled capacity, with no right-click character interaction, named-building ownership or staffing simulation. The manual assignment click path, capacity/commitment checks, alternate panel routes and lifecycle/DLC behavior remain unrun; existing panel/assessment/settlement passes do not cover them. Generic disabled-button tooltips lack individual failure reasons/expiry dates, and My Realm's toggle when Quarter is already open needs checking. This is documentation for the same draft PR #87, not a new implementation or new live pass.

**Household wealth and Affluence BUILT 2026-11-27, Daniel's approved design; core Luna live checks PASS, remaining checks recorded:** the [small-system spec](docs/spec/2026-11-27-household-wealth-and-affluence.md) records household assets, livelihoods, communal assessments and the imaginary growth/recovery loop. One Households bookmark in the Quarter, also reached from the Kahal House inspector and My Realm, shows family wealth, outlook, personal purses and contributions. Families keep wealth across changes of head; local livelihoods need no appointment, while workshops, ventures and the lending table have bounded assignments. Quarterly livelihood payments replace the flat Ba'al Bayit income and split between household and community under Light/Ordinary/Heavy assessment. Wealth now feeds Affluence, with named fair successes and actual loan outcomes replacing overlapping direct rewards. The Kahal House still soft-limits standing, never wealth or income. The full base loop needs no Silk and Silver; DLC routes retain native income, with a disclosed seasonal household-fortune proxy for active family traders. No government, succession-law or title-history edits. Eight focused checks pass, including income conservation across all wealth scores/policies. In isolated Worms, the panel, Light assessment/cooldown, wealth growth (37→39), income updates, duplicate guard and engine bounds/conservation pass, without new tooltip/script errors. A clipped exemption note was shortened after the test. See [validation and live checklist](docs/testing/2026-11-27-household-affluence-live-playtest-log.md). Save/head-change/migration, DLC variants, alternate panel entry points and whole-economy calibration remain pending. [Draft PR #87](https://github.com/Steinbeard/jewishcommunities/pull/87). This resolves the Affluence-action gap in the November 26 entry below.

**Pillar ceilings, deeds and founding at baseline SOURCE BUILT 2026-11-26, Daniel's request after his Kligsberg founding; live test UNRUN:** see [the spec](docs/spec/2026-11-26-pillar-ceilings-deeds-and-founding.md) (its section 8 is the checklist). Baseline convergence is gone: shown = soft ceiling(baseline + fading deeds + cushioned losses). Founded communities start at baseline (+50 Stability founding deed). The Synagogue, Beit Midrash and Kahal House set the Stability, Greatness and Affluence ceilings, and their tiers are gated on their own pillar. The Affluence-action gap and abstract venture payout here are superseded by the November 27 household economy above. Profit Routes come from the Affluence band (Healthy 1, Flourishing 2, Commercial +1). Not built: founding milestones, new Stability actions, frozen building perks, and the calibration model (spec sections 6-7). Old saves jump to baseline once.

**0.2.0 pre-alpha prepared 2026-11-26, Daniel's request; upload by Daniel, boot test pending:** see [release notes](docs/release-notes-0.2.0.md). Fixed on the way: commit d6ba7064 had written stale script values over the 2026-11-23 Bet Din reward and threshold rework, leaving three panel Greatness values undefined; both restored (not live-tested). Four older test files (catalyst notices, crisis action commit, crisis action tooltips, leadership styles) fail against later code and need review. Quarter costs and build times are still at the 2026-11-24 playtest values.

**Synod vote transparency and verified appointment SOURCE BUILT 2026-11-26, Daniel's follow-up; live check UNRUN:** each delegate's vote is recorded once by name, shown in a host toast and the activity log, and included in a persisted final roll call. The resolution shows For/Against/Not cast totals. It now enacts before displaying the result, rather than after acknowledgment. A headship success requires both actual Gaonate ownership and native head-of-rite recognition; title-only/unconfirmed, already-held and lapsed results are distinct. This supersedes acknowledgment-time enactment in the earlier closing-ruling note. The agenda builder automatically preserves this feedback. All 41 focused source regressions pass; see [consolidation and vanilla comparison](docs/spec/2026-11-26-synod-consolidation.md) and [live checklist](docs/testing/2026-11-26-synod-consolidation.md). An older completed/lost ballot is not automatically repaired.

**Synod consolidation SOURCE BUILT 2026-11-26, Daniel's request; live checks UNRUN:** three categories replace the sprawling agenda: Belief and tenets, Rite practice, Leadership and discipline. Belief enumerates actual known tenet objects three at a time, shows standing/native links, and replaces actual rite cores; faith-wide permit/ban/lift is Sanhedrin-only. Practice is bounded to marriage, conversion policy and clergy eligibility, with current/proposed doctrine links and stale-vote checks. Headship lists up to three attendees by title-based merit; personal sanctions name and recheck a Niddui target. Redundant renewal, misleading divorce mapping, ordinances and ungrounded undertakings are withdrawn. The separately built closing snapshot is preserved and carries the complete object payload. Supersedes the 2026-11-25 agenda/picker/law menu. See [spec and vanilla comparison](docs/spec/2026-11-26-synod-consolidation.md) and [validation/live checklist](docs/testing/2026-11-26-synod-consolidation.md). Review after reload in a fresh sitting; headless-rite eligibility and rendering remain unverified. Publication is blocked by read-only local Git metadata and GitHub's 403 branch-creation response.

**Invitation letter shortened and personal leadership SOURCE-BUILT 2026-11-26; live test pending:** the letter now keeps its ruler motive, charter, named site and distance in fewer lines, with a single named volunteer in place of multiple send options. A community leader can choose to lead the settlers personally when the old seat has an eligible appointed heir. The old title passes to that heir, then the player founds the invited community through a hidden event. A disposable live probe must check both domiciles, primary titles, player continuity and error.log before this high-risk transition is considered verified. The isolated tester could not establish CK3 process ownership in this session. See [invitation letters](docs/spec/2026-11-25-invitation-letters.md).

**Synod closing ruling HARDENED 2026-11-26; live check pending:** the activity completion callback now captures the motion, nominee and vote result before opening The Synod Rises. That event no longer requires the hosts ending activity link, a suspected cause of a passed headship motion failing to reach enactment. Appointment still occurs on acknowledgment. Vanilla already has a Head of Rite portrait. Lost past rulings are not automatically repaired. See [the build and live checklist](docs/implementation/2026-11-26-synod-closing-ruling.md).

**Bet Din targeted invitations SOURCE BUILT 2026-11-26; live test pending:** ordinary sittings are closed to uninvited guests. Six nearby qualified sages of the host's rite are ranked by player status, learning and distance; the host's learned household remains eligible, and Synod/Sanhedrin delegates retain their separate rule. The AI stand-in uses the community leader's rite and location. Diplomatic range is a planning proxy, not an exact travel-time guarantee; verify invitations, stand-in planning, player response, arrival, quorum, and Synod attendance in game. Vanilla's invited-activity alert now applies; the former open-activity alert is inactive.

**Bet Din targeted invitations DESIGN FOLLOW-UP 2026-11-26:** CK3 documentation says open activities specifically invite the host's court; other eligible characters may join. Investigate optional special guests or another targeted invitation mechanism for outside communities while retaining open access. Do not make a named guest required or promise a judicial seat: judges are selected from arrivals. The existing alert below does not establish that outside community leaders receive invitations; test enumeration and special-guest behavior live before relying on it.

**Bet Din invitation alert SOURCE BUILT 2026-11-26; live check pending:** explicitly invited players get a top-bar alert opening the normal RSVP screen for an open Bet Din, unless vanilla's optional open-activity alert is enabled. The alert requires the player to be eligible and able to arrive in time; confirm open invitations are enumerated and the alert clears on response in a live game.

**Harsh charter alert SOURCE BUILT 2026-11-25; live check pending:** a Kehillah leader with an overall Harsh charter gets a top-bar alert while the petition to revise it is available; the alert opens that interaction with the suzerain. It uses the existing Laws dashboard's overall rating and hides during interaction restrictions or cooldowns.

**Player wiki BUILT 2026-11-25, Daniel’s request; publication BLOCKED:** `docs/wiki/` and `scripts/kehillah_build_wiki.py` provide 22 authored guides plus generated book and building references, shared navigation, local search, source links, and a GitHub Pages workflow. The initial build validates 24 pages, 95 named works, and 78 building definitions; all local links and anchors pass. Current source-built features are distinguished from live-tested and proposed work. No game content changes. Existing live Pages content/settings could not be fetched; browser review and deployment remain pending. Local Git metadata is read-only; the GitHub integration rejected feature-branch creation with 403 Resource not accessible by integration, so no commit, push, or PR was possible. See [maintenance and publication steps](docs/wiki/README.md).
**Jerusalem Quarter skylines REDRAWN 2026-11-25; live check pending:** the Old City now frames the Kotel and Har HaBayit on the right, with the Dome or rebuilt Temple selected by the actual landmark building. Existing pins stay in place; check the entrance and skyline overlap in game. See [the art, selection and live checklist](docs/implementation/2026-11-25-jerusalem-quarter-backgrounds.md).
**Invitation letters REBUILT 2026-11-25, Daniel's request; xTiger shows nothing new, live test pending:** a lord's invitation now names one county of his domain, and the letter goes to the 3 communities, 2 Jewish adventurers and 2 Jewish merchant companies nearest it. Adventurers can take their band there and found the community at half cost on arrival; merchants can send a factor with families of the company. Settlers are sent from the letter itself, with a choice of three leaders. The letter text is built from the lord's reason, his promises, the place (prosperity, town or rural, distance) and how crowded our quarter is. "Welcome news" and "thank him" are merged into one option. AI communities answer 1-8 months later; the first founding closes the call. Pledges and joint foundings, the inviter's own view and local lords' calls, and "lead them myself" are proposed, not built. See [the spec and live checklist](docs/spec/2026-11-25-invitation-letters.md).
**Quarter terrain backgrounds WIRED 2026-11-25; live check pending:** Western and MENA scenes cover mountain, desert, wetlands, jungle and coast. Terrain takes precedence over coast, and Western snow takes precedence over terrain; MENA keeps its terrain view in winter. Existing pins remain. See [the build and live checklist](docs/implementation/2026-11-25-quarter-terrain-backgrounds.md).
**Western painted winter set WIRED 2026-11-25; live check pending:** the painted background and 32 Western building states select on normal/harsh county winter; existing slot positions are retained. Sprite cuts and masks have a static contact-sheet review, but actual alignment, seasonal refresh and thaw need a live check after restart. MENA retains its normal art. Vanilla has snowy camp foregrounds but no snowy estate foreground. See [the art and foreground notes](docs/implementation/2026-11-25-western-painted-winter-set.md).
**Leadership-style extras, trading buildings and the lending table BUILT 2026-11-25, Daniel's request; xTiger shows only 1.21 trade-token false positives, live test pending:** Commercial gets +1 Profit Route, Political +1 personal scheme, and Scholarly a yearly Bet Din (default now 3 years) plus one more She'elot follower. The Dayyan's Prepare the Bet Din now raises argument odds instead of shortening the cooldown. Craft trades, the winery and the scribes sell their own good for more on the leader's routes; the Factor's House adds route capacity and competitiveness. The Bankers' Row track writes better interest terms and makes rulers readier to borrow. Style tooltips no longer promise the retired +60 baseline. See [the crafts spec](docs/spec/2026-11-24-crafts-trade-goods-and-the-vintage.md) §4c-4d for numbers and live checks.
**Council tasks REDESIGNED 2026-11-25, Daniel's request; xTiger shows no new reports, live test pending:** each seat now has 3-4 tasks, all tied to systems built since October. Three pillar tasks (Trade at the Fairs, Seek Protection, Teach the Community) raise their pillar through ten-year **moments**, each a community-news message and a dated line in the pillar tooltip. New: Manage Tzedakah (mutual aid), Defend the Quarter (the Night Watch, now a danger term and crisis protection), Escort the Travelers, Farm the Lord's Revenues (income for danger), Keep the Pledge Chest (lending), Learn in Chavruta (the Dayyan as study partner, cheaper sefarim). Petition the Host now covers the charter and is the Shtadlan's default. Seek Religious Support, Seek an Invitation and A Learned Exchange are retired. See [the spec, build record and live checklist](docs/spec/2026-11-24-council-tasks-redesign.md) (section 7).
**Bet Din live UX follow-up SOURCE BUILT 2026-11-25:** Daniel's live screenshots confirmed native probability preview works, but exposed a blank scripted-value percentage, verbose mechanical text, gray unnamed citation choices, split feedback/panel screens, duplicate opinion reasons and a score bar that reset before the conclusion. All 114 cases now preview outcomes natively, hide unavailable citations, combine the panel report, and give one opinion reason per party. The first fourteen bespoke cases retain their special ruling effects. The strength bar has no inline score text, its tooltip gives a concise threshold guide, and the activity retains its final score through the conclusion screen. Static checks pass; live retest after a game reload remains pending.
**Book study rewards REBALANCED 2026-11-25; live tooltip check pending:** first mastery gives 3 Rabbinics XP, 4 for Celebrated or higher, or 5 for Foundational or higher, plus 1 for Oral Torah; unsuccessful first study gives 1. Oral Torah Learning XP falls from 50/25 to 40/20 for mastery/rereading; corpus siyum XP falls from 20/75 to 10/60. Completion option tooltips label the recorded rewards as already gained from the reading.
**Writing spark choice tooltip FIXED 2026-11-25:** tier 1 and 2 choices no longer imply that writing now can create a Great Work; tier 3 retains its landmark guidance. Live check pending.
**Spawned historical Jews join communities BUILT 2026-11-25; live check pending:** vanilla's yearly historical-figure spawns now get the Rabbi trait where apt and move to their associated Kehillah; overrides one vanilla scripted effect. See the [note](docs/implementation/2026-11-25-vanilla-historical-jews.md).

**Vanilla historical Jews and rabbi traits BUILT 2026-11-25, Daniel's request; xTiger-clean, live check pending:** the mod's history-only academy heads, Saadia, Samuel ha-Nagid and the Library's rabbinic sages now carry the Rabbi trait; Maimonides and the Qalonimus patriarch/son gain it at start, and unemployed vanilla Jewish figures are placed in their historical community (Fustat, Mainz) only when they are in the pool. Duplicate audit: Nahray (Fustat) and the Aden Bundar family are real duplicates awaiting a decision. See the [note](docs/implementation/2026-11-25-vanilla-historical-jews.md).

**Kehillah heir alerts UPDATED 2026-11-25; live check pending:** vanilla's two no-dynastic-heir warnings are suppressed when a Kehillah ruler has a living AI primary successor, whom the existing death continuation can transfer play to. Warnings remain when no such successor exists; other governments retain vanilla behavior. The two wrong-dynasty alerts were already exempted. Recheck the copied action definitions against vanilla after patches.
**Kehillah lifestyle perks BUILT 2026-11-24, Daniel's request; xTiger-clean on new blocks, live test pending:** the Kehillah government now uses vanilla's landless perk switches, so Stewardship and Learning perks stop promising taxes, levies and forts. 27 perks give Kehillah bonuses instead (Quarter gold, piety and prestige, building cost and speed, income, opinions). Six vanilla perk files are overridden, generated by `scripts/kehillah_lifestyle_perk_overrides.py`; re-run it after each CK3 patch. Kehillah focuses are not built. See [the spec](docs/spec/2026-11-24-kehillah-lifestyle-perks.md) §7 for the table and live checks. **Kehillah perk effects ADDED 2026-11-25:** six perks with only vassal, claim or county effects now make the leader's own Stability, Affluence or Greatness gains 10% larger each, through `kehillah_change_pillar_effect`, as leadership styles do. Planned Cultivation slows sefer wear. The same pass fixed landed Kehillah leaders also receiving these bonuses; all blocks now check the new `government_uses_kehillah_lifestyle_perks` flag. Spec §8.

**Quarter entrance site MOVED 2026-11-25; live UI check pending:** Daniel clarified that the gate artwork, rather than just its pin, needs to sit on the painted road. External slot 4 now sits at `{ 63% 14% }` instead of `{ 69% 20% }`, moving the gate sprite and marker together. The Entrance and Market pins both use the same `{ 60 40 }` offset as other Quarter buildings. Check gate alignment after a CK3 restart. See [pin alignment](docs/implementation/2026-11-24-quarter-pin-alignment.md).

**Quarter house overlap CORRECTED 2026-11-24; live visual check pending:** Daniel's Worms screenshot showed the right residential infill cluster colliding with the Market stall. It now sits behind the Synagogue at source-scene ground point (815,385), letting the Synagogue sprite cover its lower edge; the right-side Market site is clear in Western/MENA static previews. Rebuilt backgrounds are ready for a CK3 restart. See [the infill correction](docs/implementation/2026-11-24-quarter-residential-infill.md). **2026-11-25 merge note:** the shared checkout then moved the two clusters again, to (555,460) and (1035,340) (`scripts/kehillah_quarter_background_art.py`). When master was merged in, that later placement and its textures were kept.

**Quarter residential infill TRIAL 2026-11-24; live visual check pending:** Western and MENA backgrounds now add two small, static residential clusters beside the civic buildings and right-side lane. They shrink the apparent empty court without moving the seven authored sites. The static preview shows tier 1 with one optional trade and a developed tier with three. Restart CK3 to judge the compositions; if the center still feels bare, redesign the street/courtyard ground instead of adding pins. See [residential infill](docs/implementation/2026-11-24-quarter-residential-infill.md).

**Quarter dynamic site trial WIRED 2026-11-24; live check pending:** Following Daniel's request, the seven authored external sites now unlock with Synagogue growth: tier 1 exposes three seeded institutions, the seeded entrance, and one open trade site; tier 2 opens a second trade site; tier 3 opens the third. This matches vanilla Estate's main-building capacity mechanism without adding off-scene pins. The Kahal House still limits active trade families separately. See [the trial and live-check plan](docs/implementation/2026-11-24-quarter-dynamic-site-trial.md).

**Quarter compact trade sites UPDATED 2026-11-24; live check pending:** The off-scene eighth pin is removed. Seven positions now hold three seeded core buildings, the fixed entrance/Gates and three flexible trade sites chosen from Market, Workshop, Bankers' Row and Funduq/Factor's House. Gates and Wall no longer consume a trade allowance; the Kahal House unlocks up to three trade families. Vanilla Estate does unlock additional slots by tier, but the Quarter retains authored fixed sites for a coherent scene. A new Quarter or a save with empty slot 8 is preferred pending save migration review. See [compact trade sites](docs/implementation/2026-11-24-quarter-compact-trade-sites.md) and [the static composite](docs/implementation/assets/kehillah_quarter_v5_layout_preview.png).

**Quarter playtest costs and spacing UPDATED 2026-11-24; live check pending:** Quarter buildings now cost about 20% of their former gold/piety/prestige and take about 10% of their former construction time for rapid player trials. The first Workshop sprite is more legible, and optional sites 5/6 move apart from the Synagogue and right-hand house line. The earlier Gates specialisation rule and fourth Legendary place are superseded by the compact trade sites entry above. See [playtest tuning](docs/implementation/2026-11-24-quarter-playtest-tuning.md). Rebalance before release.

**Quarter plaza sites REPOSITIONED 2026-11-24; live rendering pending:** the first optional site and right-hand entrance sat against the painted skyline, so Workshop or Market sprites could read as part of background houses. Slots 4 and 5 now sit lower in the lane and court; slot 6 also moves down to keep a legacy Market in slot 4 clear of a neighboring building. Western/MENA all-sites composites and a legacy Worms stress composite pass source review. See [the plaza site correction](docs/implementation/2026-11-24-quarter-plaza-site-correction.md). Restart CK3 before judging placement; save-specific slot contents still need live review.

**Jewish Herald of redemption BUILT 2026-11-23; live check pending:** Jewish characters can take a Jewish-flavored counterpart to Proclaim the Living Word, retaining its requirements and costs. The Herald learns and, unless already held through the rite, adopts Messianic Hope, providing access to the existing mission subject to its own conditions. The personal adoption can replace another tenet. Vanilla?s Jewish Herald trait label is now Herald, leaving Gaon to the mod?s office. See [implementation](docs/implementation/2026-11-23-messianic-herald.md).

**Jewish Quarter district tooltip UPDATED 2026-11-24; live visual check pending:** the district now uses vanilla’s focus and flavor format, describing artisan tax, supplied needs and space for a community yeshiva. The existing district mechanics are unchanged.

**Bet Din argument and vote flow SOURCE-BUILT 2026-11-24; live test pending:** cases 15–114 now use three ungated arguments, a separate optional citation screen, per-judge chance rolls and feedback, weighted panel votes, and a current-standing widget. The fourteen earlier bespoke cases still use their older flow. See [the spec](docs/spec/2026-11-24-bet-din-argument-and-vote-flow.md) and [implementation limits](docs/implementation/2026-11-24-bet-din-argument-flow.md).
**Forbidden Bet Din citations BUILT 2026-11-23; live check pending:** source choices warn when the convening community's rite bans the book. The citing judge gains cherem XP on citation whether or not the argument holds; see [implementation and checks](docs/implementation/2026-11-23-bet-din-forbidden-citations.md).

**Bet Din overdue notice UPDATED 2026-11-23:** removed the one-time toast; the existing persistent top-bar alert is the sole notice and opens the conference planner.

**Community and province cards ADJUSTED 2026-11-23; live visual check pending:** the holding-strip menorah moves to the right end and shares its symbol with the Quarter shortcut. The card stack is lowered and moved right after Daniel reported overlap. Fixed-height divider cells and centered leader details aim to correct the card alignment and stretched vacant-site frame. Verify both cards, long names, recorded history, the library card and clicks in game. See [the inspector notes](docs/implementation/2026-10-25-community-map-inspector.md).

**Head of the Jews petition REWORKED 2026-11-23; live interaction check pending:** the capital community's leader can petition the ruler through a character interaction, including from the realm view. The visible acceptance breakdown weighs opinion, favored status, protective outlook, flourishing standing, court tradition and traits. Healthy standing, a qualified seat leader and policy permitting the office remain necessary to prevent immediate forfeiture. An accepted petition names the leader or opens the player ruler's audience; refusal starts the five-year wait. See [implementation](docs/implementation/2026-11-23-nagid-petition.md).

**Forbidden study feedback UPDATED 2026-11-23; live UI check pending:** study and acquisition lists flag works forbidden in the reader?s rite; tooltips distinguish reading?s Cherem XP from acquisition, which grants none. A completion event and toast explain the suspicion when a reading incurs the penalty. An unsuccessful rereading has no penalty.
**Quarter marker and street-context pass UPDATED 2026-11-23; live CK3 visual check pending:** Daniel's developed Worms screenshot showed the Hekdesh dwarfed by its neighbors and compact markers left and above the Workshop and Market art. The Quarter-only marker now shifts 60 px right and 40 px down within each slot; first-stage Hekdesh fills more of its sprite canvas. Both backgrounds add small contextual well, baskets, produce and washing details beside existing residents. See [the UI and ambient pass](docs/implementation/2026-11-23-quarter-ui-and-ambient-pass.md). Restart CK3 to inspect the result.

**Quarter UI and inhabited background TRIAL 2026-11-23; live visual check pending:** Daniel's low-tier Western and MENA screenshots showed broad banners detached from small buildings and an empty central street. The Quarter now uses compact, clickable building markers with hover tooltips; Western and MENA backgrounds add six small permanent groups of residents and street objects, without replacing the tier sprites. The neutral entrance localization now shares the main Quarter localization file. See [the UI and ambient pass](docs/implementation/2026-11-23-quarter-ui-and-ambient-pass.md). Restart CK3 to assess the DDS and GUI together.

**Quarter art anchors and scaling CORRECTED 2026-11-23; second live visual check pending:** Daniel's Worms screenshot showed low tiers far below their labels, an over-wide Synagogue, and upper-right Market art at the frame edge. The sprite packer now enlarges external families, lifts them toward their labels by tier, and compensates for the main slot's wide aspect ratio; external slot 4 moves from 79% to 69% across. Updated static composites are in the [tier art trial note](docs/implementation/2026-11-23-quarter-tier-sprite-trial.md). Restart CK3 before checking the revised DDS textures.

**Quarter modular tier art WIRED FOR PLAYER TRIAL 2026-11-23; live visual check pending:** all 32 scene-visible tiers per region now have distinct Western/MENA DDS sprites and masks, including five Synagogue and Beit Midrash stages, three tiers for each other family, and four entrance/Wall states. The tier sheets derive from the color-normalized complete-scene studies but remain independently upgradeable; an initial and a developed Quarter passed static slot-composite review. xTiger is unchanged from baseline and all 64 art/mask references validate. Daniel can test Worms/Orléans and Granada directly in the shared checkout. Check labels, scaling, draw order and crowded high-tier combinations in game; [trial record and previews](docs/implementation/2026-11-23-quarter-tier-sprite-trial.md).

**Fixed Quarter layout BUILT 2026-11-23; in-game placement needs revision:** new Kehillah domiciles start with the four tier-1 core institutions and a neutral entrance. Wall and Gates upgrades that entrance at the edge of the city scene; four other sites remain for chosen specialisations. Daniel's Worms and Orléans screenshots show crowded labels, uneven building placement, oversized vanilla foreground figures and a visible difference between custom and fallback art. A paired redraw fixes the clearest level-1 Synagogue/Beit Midrash mismatch, but the wider composition still needs work. See [layout](docs/implementation/2026-11-23-fixed-quarter-layout.md) and [core art correction](docs/implementation/2026-11-23-quarter-core-art-consistency.md).

**Quarter composed-layer art PROTOTYPE 2026-11-23; not wired:** full Western and MENA scenes with eight visually distinct buildings were drawn from the existing backgrounds, and level-1 buildings were extracted into transparent overlays. Full-scene level-3 and level-5 studies show a coherent growth path, but draft developed-stage cutouts had edge and crowding defects. The [previews and build note](docs/implementation/2026-11-23-quarter-composed-layer-prototype.md) demonstrate the method. The two regional masters also place the study hall and hospice at different sites; a shared site map, checked cutouts, slot-scale packing and a live visual check are required before replacing playable art.

**Quarter identity and growth art REFINED 2026-11-23; concept only:** each institution now has a restrained door or awning color, a functional motif or activity, and a distinct silhouette. New Western and MENA level-1/3/5 full-scene studies move from modest timber or plaster buildings to prominent stone halls, with small static figures referenced to vanilla merchant cutouts. Level-1 transparent layer drafts retain the figures and color cues; shared site positions, edge cleanup, developed-tier extraction and in-game scale remain pending. See [the progression preview and art-direction note](docs/implementation/2026-11-23-quarter-functional-cues-and-growth.md).

**Quarter tier art EXPANDED 2026-11-23; source studies only:** Western and MENA have all five full-scene development studies, with a reproducible Lab color grade that removes the higher-tier yellow drift in the common skyline. The gameplay file needs 32 individual visual states per region: five each for Synagogue and Beit Midrash, three each for six other families, and four for the entrance/wall chain. Separate Western/MENA wall-and-Funduq concept sheets cover their missing silhouettes but have alpha fringes and are not playable sprites. AI-generated footprints shift between scenes. Optional families need common slot geometry because their four sites are flexible. Do not wire these masters as backgrounds; extract and check per-building sprites first. See [tier art production](docs/implementation/2026-11-23-quarter-tier-art-production.md) and [all-level preview](docs/implementation/assets/kehillah_quarter_normalized_all_levels.png).

**Sefer wear, mending and the genizah BUILT 2026-11-24, Daniel's request; source/xTiger checked, live test pending:** library copies wear Sound → Worn → Fragile with a yearly chance (3%, or 2% with a Sofer's Workshop). A further step lays the book in the genizah (or buries it where there is no Genizah building) for +5 Piety, and the normal Seek a copy flow then offers it again. The holder can **Mend** a Worn or Fragile copy for gold (cheaper than any new copy, and halved with a Sofer's Workshop). AI holders mend Fragile books when they can afford it. The Tanakh and sealed libraries never wear. Spines darken and split, and the hover card, quick pane and book page show the condition. See [the build record and live checklist](docs/implementation/2026-11-24-sefer-condition-and-genizah.md).
**Historical Great Works expanded and toughened 2026-11-25, Daniel's request; generators/tests/xTiger checked, not live-tested:** 14 new historical niches (Lekach Tov, Machzor Vitry, Eshkol ha-Kofer, Isaac of Siponto, Sefer ha-Qabbalah, Sefer ha-Berit, Ibn Tibbon's Guide, Sefer ha-Manhig, Radak's Shorashim, the Maharam's and Rashba's responsa, Ma'alot ha-Middot, Milhamot ha-Shem, Etz Hayyim), giving midrash, Yerushalmi, responsa, dialogue and translation sparks their first. Every older niche went from "Learning 15 + one book" to four or five requirements, each with something of its author's: a deed, place, language or temperament. Deeds are lifetime tallies, and AI scholars are exempt from them. The Kuzari, Bahir and Hasidim ambitions are harder, and Rashi's trigger now matches its card. See [the addendum](docs/spec/2026-11-24-writing-sparks-v2.md#addendum-2026-11-25-fourteen-more-historical-great-works-and-a-harder-road-to-each).

**Writing sparks v2 BUILT 2026-11-24, Daniel's request; source/xTiger checked, GUI and live test pending:** a game starts with no sparks. Mastering a sefer sparks an Insight tied to that book, one slot per discipline (Parshanut, Talmudics, Machshavah); a second idea in a held discipline asks the player which to keep. Any one route deepens an Insight into a Chiddush (aptitude growth, another mastered work, or the discipline's action: sermon, Bet Din ruling, she'elah, machloket, chavrusa); a ready landmark niche makes a Chiddush a Great Work, the only tier that can fill one. Writing uses the spark up. Sparks show in a new Sparks tab of the Learning window (cards with tier stars, the next rung as check/cross lines, Write button), on the Intrigue window's study and writing entries, and as a top-bar suggestion. See [the spec and live checklist](docs/spec/2026-11-24-writing-sparks-v2.md); it supersedes the 2026-11-23 version.
**Writing a sefer scheme UPDATED 2026-11-18; source/xTiger checked, ordinary writing event/artifact and news fixes verified live; landmark/save checks pending:** Write a Sefer opens discipline and project choices, showing aptitude, requirements, approaching locked forms and landmark readiness. A multi-phase personal scheme uses research, objections, an optional chavrusa and revision to determine completion chance and draft quality. Machshavah has early Scripture, debate and ethics projects available in 867; systematic dialogue opens from 933 and inward devotion from 1080. Ordinary success creates a project-matched artifact and local news only. Exceptional success can fill any of 36 historical catalog niches after the 867 start (20 after 1066; twelve after 1178), entering the ledger, granting author mastery and producing a matching landmark manuscript. A work arguing for a tenet requires an author who holds its thesis conviction personally or through the rite. Commentaries refer to their source and affect its reception; their source can lend them authority or suspicion. Study Torah also supports a chavrusa. See [design](docs/spec/2026-11-17-writing-a-sefer-scheme.md), [commentary and expansion](docs/spec/2026-11-18-commentary-and-landmark-expansion.md), [implementation and live checklist](docs/implementation/2026-11-17-writing-sefer-scheme.md), [live log](docs/testing/2026-11-18-writing-scheme-live-log.md), and [the earlier duplicate-book diagnosis](docs/implementation/2026-11-17-writing-sefarim-flow.md).
**Quarter domicile art UPDATED 2026-11-23; paired core sprites static-reviewed, new live rendering pending:** revised Western and Mediterranean/Middle Eastern parchment-style backgrounds frame the Quarter without a prebuilt perimeter wall. Synagogue and Beit Midrash stages 1, 3 and 5 now share matched regional palettes, masonry, line weight and camera. Wall and Gates remains wired to the fixed entrance slot. Terrain foregrounds and ambience remain; East Asian seats and other building families retain vanilla art. See [the art build note](docs/implementation/2026-11-23-synagogue-domicile-art.md) and [matched core preview](docs/implementation/2026-11-23-quarter-core-art-consistency.md).

**Private pre-alpha release path ADDED 2026-11-16; not yet uploaded:** `scripts/kehillah_build_release.py` stages a clean, player-only copy as the sibling mod `jewishcommunities_prealpha` (about 215 MB, no .git or docs). xTiger gives it the same baseline as the dev mod. The Steam steps (upload, then set visibility to Unlisted), the tester guide, the Workshop description and a re-shoot list are in [docs/release/](docs/release/steam-private-upload.md). Needs a smoke-test boot of the staged copy before the first upload.

**Exilarchate and community claims BUILT 2026-11-16; live interaction checks passed, combined branch not live-tested:** David ben Hezekiah has authored parents, a brother, Joseph ha-Nagid as a friend, Isaac ibn Sakri as his camp Dayyan, and a recorded claim to the Baghdad Kehillah. The claim interaction is general to eligible adventurers and community seats; Exilarch recognition is a separate lifetime titular office for Jewish community leaders with the Ben David trait. The two-step transfer and recognition worked in an isolated CK3 check; a new campaign using this version is needed to see the authored history. See [design](docs/spec/2026-11-16-community-claims-and-exilarch-recognition.md), [implementation](docs/implementation/2026-11-16-david-and-the-exilarchate.md), and [live log](docs/testing/2026-11-16-general-claims-live-log.md).

**Crisis settlement outlook and Quarter Held aftermath BUILT 2026-11-15; source/xTiger checked, combined live check pending:** a breach leaves a visible ten-year -15 outlook memory, while unanswered incitement leaves -5; a breach also worsens settlement policy and a charter term. The integration keeps the timed -15 memory without applying a second permanent -15 shift. Quarter Held gains its own accounting scene and outer-street damage. See [outlook](docs/implementation/2026-11-15-crisis-settlement-outlook.md) and [Quarter Held](docs/implementation/2026-11-15-quarter-held-polish.md).

**County-endowment library preservation BUILT 2026-11-15; source checked, live test pending:** county grants retain the original collection and study references while moving its physical seat to a Jewish-held temple in the community county. No suitable temple means Quarter fallback and annual retry. Existing saves use the same seat refresh; tooltips identify the temple. See [build record and manual checks](docs/implementation/2026-11-15-county-library-preservation.md). This does not yet add the Jewish-conqueror choice event.

**Community leadership styles PROTOTYPE BUILT 2026-11-15; source/xTiger checked, live UI/succession checks pending:** Domain has gold Scholarly, slate-blue Political and green Commercial choices; the selected button carries the current-state styling, with always-visible effects and a ten-year-mandate status. An unchosen community has an inline and native suggested-action reminder; the first Scholarly choice can be made explicitly. Styles reweight candidate skills and give +60 to the corresponding Greatness/Stability/Prosperity baseline through existing convergence. The mandate and cooldown stay on the community title; AI selects its weakest pillar. Appointment eligibility/laws are unchanged. See [design, build record and manual checks](docs/implementation/2026-11-15-community-leadership-styles.md). Live tools/process ownership and Git metadata remain blocked.

**Sefarim ledger assessment BUILT 2026-11-15; source/xTiger checked, live check pending:** adds descending Rank sorting in the selected rite, an explicit Highest attainable rank with tenet-status explanations, and a bounded Other traditions comparison (Rejected / Unknown / Ambivalent / Important / Holy). Sorting partitions the existing catalog only on a ledger rebuild; no daily scan is added. Canonical limits use doctrine-safe helpers. See [implementation and manual checks](docs/implementation/2026-11-15-sefarim-ledger-assessment.md).

**Karaite community names and rite icon UPDATED 2026-11-15; source/xTiger checked, visual check pending:** historical Karaite titles now use the same "Kehillah of [place]" naming as other communities. The holding card header shows the current holder's rite icon in its existing 32-pixel row, with a rite tooltip; it follows conversion without shifting the card's alignment. See the [implementation note](docs/implementation/2026-11-15-karaite-community-seats.md).

**Contribution refresh follow-up BUILT 2026-11-15; live verification pending:** after Daniel reported the total remaining zero, both numeric labels now bind directly to GUI expressions. Payment snapshots its marginal price once in payer scope for both the deduction and title ledger, removing the ledger's event-ROOT dependency. Existing missing historical payments are not estimated. See the follow-up in the [build record](docs/implementation/2026-11-15-compact-crisis-contribution.md).

**Crisis contribution control BUILT 2026-11-15; source/xTiger checked, visual check pending:** the Armed Host funding row shows the numeric Gold total immediately beside a `+[cost]` Gold button. The total's hover contains funded points; the button's hover explains the one-point purchase, rising prices, bargain discount, and 25-point cap. GUI localization explicitly reads GetPlayer, matching the payment action. xTiger totals unchanged (0 fatal, 34 errors, 117 warnings); Git staging blocked by read-only metadata. See [build record](docs/implementation/2026-11-15-compact-crisis-contribution.md).

**Karaite seats ADDED 2026-11-15; source/xTiger checked, live check pending:** 10 distinct titles provide 2 Karaite starts in 867, 5 in 1066, and 6 in 1178, following Daniel's dated placement specification. Ramla, Talavera, Attaleia and Ascalon use nearby counties as disclosed map proxies. Jerusalem, Fustat, Toledo and Constantinople retain their Rabbanite communities. See [the implementation note](docs/implementation/2026-11-15-karaite-community-seats.md).

**Adventurer community visit redesigned 2026-11-16; source/xTiger checked, live retest pending:** the
Jewish community now replaces—not adds to—the native Tavern row when an eligible adventurer visits a county
with its Kehillah. The leader receives the traveller, offers fellowship, seat discussion, or introductions
to a learned teacher/copyist, merchant/bookkeeper, or road-wise guard household. Each recruited household
uses the established spouse-and-children system and keeps the three-year community cooldown; calls otherwise
share the Tavern's unrestricted repeat availability. This follows the live finding that a fifth menu row hides
Leave. See the [implementation record](docs/implementation/2026-11-15-adventurer-settlement-visit-bridge.md) and
the 2026-11-16 addendum in [the adventurers, seats and invitations specification](docs/spec/2026-11-14-adventurers-seats-and-invitations.md).

**Rabbinic Machshavah seeding BUILT 2026-11-15; source/xTiger checked, live check pending:** new Rabbinic libraries begin with *Sefer Yetzirah* and, after 933, Saadia's *Emunot ve-Deot*. The books are ordinary copies, not foundations or Yeshiva prerequisites; their ownership makes Machshavah visible in the Sefarim Ledger. Obscure, esoteric, and polemical works retain the existing ownership/mastery/reputation discovery gates. See [the build record](docs/implementation/2026-11-15-rabbinic-machshava-library-seeding.md).

**Rite-weighted library seeding BUILT 2026-11-15; fresh-start check pending:** Peshuto shel Miqra favors Parshanut, Iyyun ha-Talmud favors Talmudics, and Pesak favors legal tools. Reasoned Theology and Esotericism may add one capped Machshavah supplement; *Emunot ve-Deot* is a Reasoned-Theology seed, while the explicit Arabic Hokhmah corpus now includes the *Theology of Aristotle*, Galen, and *Mekor Hayyim*. Sacred Liturgy adds one date-gated Andalusi Hebrew poetry collection. See [the build record](docs/implementation/2026-11-15-rite-weighted-library-seeding.md) and [catalog research](docs/research/2026-11-15-hokhmah-andalusi-diwan-catalog.md).

**Accessible Sefarim catalog BUILT 2026-11-15; manual Ledger check pending:** every historical work appears and can use the distant scholarly-network acquisition route after its circulation date, even if no registered library owns it. Unwritten named works and unused authored slots remain hidden. The future discovery direction is contextual and potentially Learning-perk-driven; it will distinguish extant, attested and lost works, and may support uncertain forgeries rather than treating an absent registered copy as a loss. See [the build record](docs/implementation/2026-11-15-accessible-sefarim-catalog.md) and [future design notes](docs/spec/2026-11-15-sefer-discovery.md).

**Contextual Sefer discovery deferred 2026-11-15:** the proposed generic yearly **Pursue leads** action is not planned for implementation. The retained future direction is discovery through scholars, travel, citations, controversies, refugees, ransom, sealed collections and caches, with a possible Learning-perk/network gate and uncertain forged texts. See [the revised design notes](docs/spec/2026-11-15-sefer-discovery.md).

**Rite-specific library penalties FIXED 2026-11-15; source checks pass, live check pending:** missing books lower Greatness only if the current community rite ranks them Foundational or higher. Missing Bavli orders no longer penalize Yerushalmi or non-Rabbinic communities. Existing harmful-book penalties remain. Direct calculation bypasses stale save caches; tooltip labels now describe foundational texts. xTiger totals unchanged. See [build record](docs/implementation/2026-11-15-rite-foundational-library-penalties.md).

**Realm-seat wording shortened 2026-11-15:** The realm view now labels the capital kehilla "Capital community", adding "Nagid's seat" when its leader holds the realm office. Hover explains the distinction and retains the existing court benefits and risks. Source checked; visual verification pending.

**Yeshiva card footer BUILT 2026-11-15; live visual check pending:** Yeshiva seats replace the existing Library footer label and icon with green Yeshiva and the Rosh Yeshiva icon. Hover shows standing, head, enrolled student count, and teaching focus; clicking opens the same library. The icon uses static textures with mutually exclusive visibility after the first in-game screenshot showed a blank icon. The inline heading badge is removed, keeping card dimensions unchanged. See [build record](docs/implementation/2026-11-15-yeshiva-card-footer.md).

Working title: **Kehillah** (working name for the mod overall is still TBD — "Jewish Communities" is the folder/descriptor name for now).

Two playable tracks, per the project vision:

- **Track A — Diaspora Communities (the differentiator).** A new non-landed
  government type representing a Jewish community inside a host realm. This
  is the mod's signature feature and the main line of this roadmap.
- **Track B — Landed Realms.** Playable Jewish-majority landed polities
  (Khazaria, Himyar, Semien/Beta Israel, etc.), built mostly from vanilla
  culture/religion/government systems, reflavored. Lower priority; picked up
  once Track A's baseline is proven.

Phases are sequential within a track unless noted. This is the plan,
subject to revision after each phase.

**Quarter building cost rebalance BUILT 2026-11-15; source/xTiger checked, live test pending:** completing every available Quarter line now costs 3,885 Gold rather than 6,280 (about 38% less; 3,835 rather than 6,205 from the standard Worms start, whose first Synagogue is built). Synagogue, Beit Midrash/Yeshiva, Mikvah, and Hekdesh also ask for modest Piety; Countinghouse upgrades and the Scriptorium ask for Prestige. Commercial buildings and the Slaughterhouse remain Gold-only, preserving an accessible route to rebuild the treasury. The values remain centralized in `kehillah_script_values.txt` for playtest tuning.

## Head of Minhag Bavel (2026-12-08)

**Status:** verified live in a new 867 game by Daniel, 2026-12-08 (Amram Gaon of Sura heads
Minhag Bavel). 1066 not yet checked.

- In a 1066 game nobody held `d_kehillah_gaonate` although three Gaonim qualified: the
  day-three delayed on_action had not run its setup (cause unconfirmed). Day-two and
  day-three Gaonate setup now runs from `kehillah_exilarch.0102`.
- Minhag Bavel is headed only from the academies of Sura, Pumbedita or Baghdad, and
  takes the single headship before other rites. Synod nomination is not limited.
- To verify: new 1066 game, pass 18 September; Sura or Pumbedita heads Bavel.

## Near-term TODO

**People at Their Work: first eight BUILT 2026-12-29 (Daniel's request), xTiger-clean, NOT played.** An everyday event for each post a community can fill, with text that follows the holder's ability and character. The other 91 posts wait for Daniel's verdict on the voice.
- **Play** the four checks in [the build note](docs/implementation/2026-12-29-people-at-their-work.md).

**The edict and the crisis openings read the real situation: BUILT 2026-12-27 (Daniel's request), not checked with xTiger, NOT played.** What the ruler did before, why now, who speaks for the community and how it stands (`common/scripted_effects/kehillah_situation_story_effects.txt`; the header lists what is kept for it).
- **Look at** the length of `kehillah_expulsion.0001`, `.0002` as a player ruler, `kehillah_accusation.0001`, and the lower portraits against long text.

**Messianic movements: BUILT 2026-12-27 (Daniel's request), not checked with xTiger, NOT played.** Messianic Anticipation stands beside Fervor on the faith window. Where it is not calm, a real man may say that he is the Messiah; communities support him, wait or hold others back; he faces three trials, and one who passes them may fight for Jerusalem. It replaces the Messianic Mission's appeal and pledge; *Say That I Am the Messiah* and *Name the Messiah* are a player's ways into it.
- **Play** the nine checks in [the build note](docs/implementation/2026-12-27-messianic-movements.md), first the war of a man without land, and an observer run for how many arise.

**The Temple is rebuilt: BUILT 2026-12-27 (Daniel's request), not checked with xTiger, NOT played.** Finishing the Temple in Jerusalem starts five events about the High Priest, the offerings and the pilgrims. The chain replaces the decisions *Restore Jerusalem's Temple Service* and *Restore the Kohen Gadol*; one decision, *Rebuild the Temple* and later *The Temple in Jerusalem*, starts the work and offers whatever is lacking after it. The base game's upgrade of the Dome of the Rock stays, which replaces that part of [From Community to Kingdom](docs/spec/2026-12-25-from-community-to-kingdom.md), section 8.
- **Play** the eight checks in [the build note](docs/implementation/2026-12-27-temple-rebuilt.md), first that the decision really starts the construction.

**Disputing the leadership of a community: BUILT 2026-12-27 (Daniel's request), not checked with xTiger, NOT played.** A claim opens a dispute of about a year between the claimant, the sitting head and the community; either man may take it to the lord.
- **Play** the six checks in [the build note](docs/implementation/2026-12-27-disputed-leadership.md).

**Kehillah feasts: BUILT 2026-12-23 (Daniel's request), xTiger-clean, NOT live-tested.** A community leader can
host vanilla's Feast, and every Jewish host's feast opens and closes as a festival, a siyum or a Shabbat table.
- **Played 2026-12-27:** the opening and closing work. The middle was a nobleman's banquet, the festival came weeks late and the guests were strangers. All three changed the same day; not checked with xTiger, NOT played.
- **Play** the seven new checks at the end of [the build note](docs/implementation/2026-12-23-kehillah-feasts.md).

**Yeshiva Visit, cost, small moments, teachers and length of stay: BUILT 2026-12-22 (Daniel's request), xTiger-clean, NOT live-tested.**
- **Learn from a Master**, a third purpose for the visit, was added the same evening.
- **Play** the nine checks in [the build note](docs/implementation/2026-12-22-yeshiva-visit-stay.md).
- **Seek semicha, suggested (2026-12-22, built, not live-tested).** A top-bar suggestion with its
  reasons, and a rabbi who asks after a finished course. Checks in
  [the build note](docs/implementation/2026-12-22-semicha-advice.md).

**Kehillah contracts (2026-12-24): APPROVED by Daniel, stages 1 to 3 BUILT,** with all three steps of the
[pillar redesign](docs/spec/2026-12-24-three-pillars-three-behaviours.md). Left: stage 4, the barons, after its engine test.
[The board](docs/implementation/2026-12-24-kehillah-contracts-stage-1a.md), [the appeals](docs/implementation/2026-12-24-kehillah-contracts-stage-1b-appeals.md),
[the spec](docs/spec/2026-12-24-kehillah-contracts.md).

**Synods, the Gaon's rulings and the Sanhedrin (2026-12-24): BUILT, all six stages, and played.**
The Synod and the Sanhedrin's session are activities of their own, with visible sides, two debates and matters that wait. A rite can receive a book into its canon.
A Gaon who heads his rite rules for it alone, at the Kallah or the Assembly, and each community follows or refuses. The Assembly can be held in exile.
A ruling of the Sanhedrin goes to every rite, and each keeps it or refuses it. When all keep one ruling, the Nasi has reached the last goal.
Restoring the Sanhedrin took the assent of seven rabbis. **Since 2026-12-27** it takes the support of every head of a rite, promised to one man and not to his heir, and the founding is a chain of events: [source built, not played](docs/implementation/2026-12-27-sanhedrin-founding.md).
[The build note](docs/implementation/2026-12-24-synods-and-the-sanhedrin.md), [the spec](docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md).
- **Played 2026-12-24:** [the record](docs/testing/2026-12-24-synods-and-sanhedrin-live-test.md), with what nobody has reached yet at its end.
- **Daniel:** the ten choices in the spec's section 13, and eighteen in the build note. The largest: AI leaders no longer restore the Sanhedrin, and
  the last goal can come with the first ruling.
**Everyday events, conflicts with other systems: FIXED 2026-12-23 (Daniel's request), xTiger-clean, NOT live-tested.**
- **Play** the five checks in [the note](docs/implementation/2026-12-23-everyday-events-conflict-fixes.md).
- A Due at the Gate and The Count of the Households gave way to the contract board (2026-12-24). Back in the pool, rewritten, 2026-12-29 (Daniel), with The Physician Is Sent For.

**Ways of reading (2026-12-21): Daniel's checks and decisions.** The eleven stages are built, so nothing
from the two 2026-12-20 proposals is left to build.
- **Play** the eight checks at the top of [the checklist](docs/testing/2026-12-21-ways-of-reading-test-checklist.md);
  an old save comes first.
- **Decide** whether depth should still help a judge with Learning above 30. Every citation of his
  already stands at the limit of 95.
- **Decide** whether a docket is too easy to fail: both test sittings did, under rules older than this work.
- **Overturn** any of the 21 assumptions in [the implementation note](docs/implementation/2026-12-21-ways-of-reading.md).
- **Older faults seen in the pass**, not fixed: listed under "Errors that were there before" in the
  [playtest log](docs/testing/2026-12-21-live-playtest-log.md).

**Samaritan priestly succession and Jewish cleric names: BUILT 2026-11-25 (Daniel's request), xTiger-clean, NOT live-tested.**
- **The bug:** vanilla's Samaritan High Priest passed his office to a non-Kohen court cleric. The 2026-11-15 Kohen-only filter never reached him, because Samaritans hold no clerical election.
- **The fix:** `d_samaritan` now has its own title law. The High Priest alone names a Kohen heir: sons first, then brothers, grandsons, nephews and other kin, eldest first.
- **Game start:** he and his male clergy become the priestly line.
- **Yearly:** a guard keeps a Kohen within the election's reach, so the office never ends for lack of an heir.
- **Cleric names:** vanilla's cleric trait no longer reads "Hazzan" for Samaritans (Priestly Elder), Rabbinic Jews (Talmid Hakham), Karaites (Maskil) or Beta Israel (Debtera). These names are proposals for Daniel to review.
- Succession code, so it needs the four-step live checklist in [the build record](docs/implementation/2026-11-25-samaritan-priestly-succession.md).
- **2026-12-29 (Daniel's screenshot):** a High Priest who died the day he took office was followed by a man who was no Kohen, from the base game's clergy pool. The office now goes on to a Kohen the next day, and yearly in older saves. xTiger-clean, not yet seen in the game; the build record's addendum has the check.

**Dynamic Synod agenda and tenet picker: BUILT 2026-11-25, xTiger-clean, NOT live-tested.**
See [the spec](docs/spec/2026-11-25-dynamic-synod-agenda.md), section 11. The Synod's third matter
is now a menu of the kinds of matter that are live:
- marriage, including the ketubbah clause again;
- a question of belief;
- the ordinances, reachable again;
- naming a head of the rite when there is none;
- common undertakings: a captives' fund, a public fast, an academy levy;
- the herem on a leader.

"A Question of Belief" shows at most three pressing tenets, then four themes. Every tenet shows its
standing. Live checklist for Daniel: spec section 11. Rite doctrines stay marriage only (v45
Decision 3); the motion-registry generator is deferred.

**Pillars as opportunities and expectations: PROPOSED 2026-11-19, first slice agreed with Daniel.**
See [the spec](docs/spec/2026-11-19-pillars-as-opportunities-and-expectations.md); read its addenda R1-R10
first.
- **First slice BUILT 2026-11-19:** the tenure mark and the high-water mark (R3, with R10's mandate
  weighting). xTiger-clean; a scripted live test passed (modifiers apply and clear). It records each
  pillar's band when a leader takes office, without touching succession code. It sets one opinion
  modifier on the leader (`courtier_and_guest_opinion`), with the mandate pillar counting double. See
  spec R11.
- **Lend Gold BUILT 2026-11-19 as a spike:** Kehillah leaders lend through vanilla's loan system,
  following the usury doctrine. A live test confirmed the loan is created.
- **Lending slice BUILT 2026-11-20, xTiger-clean, live checklist pending (Daniel):**
  - vanilla's Debtors panel, ported into the mod's domicile window;
  - a Demand Repayment generated from vanilla's own;
  - a "banking services" host-outlook term, eroded by non-Jewish lenders;
  - the debts term reading vanilla loans;
  - the debts crisis gated on actual lending.

  The merchant government flag was surveyed and rejected (it reshapes focuses, succession, court and
  perks).
- **Old loan ledger TORN OUT 2026-11-20, xTiger-clean, LIVE TEST NEEDED (Financier path, crash
  history):**
  - every Kehillah loan, the S8 contract and royal loans included, is a vanilla loan tagged with its
    community, and is moved to the next leader;
  - repayment pays the old reward through a one-line override of vanilla's repay effect;
  - the repay decision and the quarterly tick are gone.

  Checklist: [trade-DLC record, section 7](docs/spec/2026-11-19-trade-dlc-lending-goods-and-districts.md).
- **Mutual aid BUILT 2026-11-20, xTiger-clean, live checklist pending:**
  - ransom (vanilla imprisonment), relief (Crisis Prosperity) and refugee needs;
  - Send Aid and Redeem Captive;
  - AI giving;
  - blame for ignored appeals;
  - a reputation for giving, shown as Jewish opinion of the leader;
  - the emissary from the Land of Israel.

  **v2 the same day** (also xTiger-clean, live checklist in section 9.8):
  - shares and reach scale with Prosperity: one share for Healthy, two for Flourishing, three for
    Legendary; poorer communities' gifts count double;
  - letter events with their consequences in the tooltips, a reminder, and the Mutual Aid and Name for
    Giving game concepts;
  - breakdown lines showing what a community owes and its name for giving;
  - reciprocity, patrons, and redeemed captives who settle with their redeemers;
  - the decision Write to the Communities, for poor and struck communities;
  - crisis-network aid and the Recovery tzedakah request folded into mutual aid.

  **v2 live-tested 2026-11-20** (scripted, through a test agent): it passed, and three fixes followed;
  see [the log](docs/testing/2026-11-20-mutual-aid-v2-live-test.md). **v2.1 the same day** (record
  section 10):
  - one Send Aid interaction, with a "give everything" option;
  - the appeal's choice is reach, neighbours or a paid envoy, not the size of the sum;
  - gifts and silence count by the community's shares;
  - the patron gains a favour hook, prestige, and a 20-year debt of gratitude.

  **v2.2** (record section 11): appeal sums scale with families, damage and era; the Shtadlan is the
  envoy.

  **Decided (Daniel, 2026-11-20):** the 4-of-53 problem (only four communities start Healthy, so in 1066
  almost no one is expected to answer an appeal) is to be solved by two things, not by changing who is
  expected:
  - the economic integrations (trade-DLC record, section 8);
  - **a balancing pass that starts the historically rich communities prosperous.**

  **The Quarter's tracks, slices 1-2 BUILT 2026-11-20** (spec section 14):
  - the consolidated core and five specialisations, with the Kahal House's allowance;
  - the Beit Midrash's five tiers;
  - the Kosher Market with its butchers and winery;
  - Bankers' Row, the Funduq, and Wall and Gates (2026-11-24: the wall follows the charter's community-security term; the Petition for a Wall decision was removed);
  - the seven Craft Row trades producing **1.21 trade goods** into the host county's market;
  - 18 new building icons, and the level-1 town art;
  - a painted-scene generator, waiting for an image-API key.

  Not live-tested; the checklist is in spec section 14.6 (it touches the succession rebuild).

  **Built autonomously 2026-11-20 while Daniel was away for Shabbat** (spec section 15; pillars spec R14):
  - slice 4: Bankers' Row annexes (Bond Chest, Pledge Store, Court Jew's Office), **Enforce the Bond**,
    and the charter's lending right now governing interest;
  - slice 3: the Hospital, plus the Hekdesh annexes that give mutual aid its capacity;
  - slice 5: the Wall's annexes, which steer crises (R7);
  - the annexes of the Kahal House, Synagogue, Funduq, Beit Midrash and Kosher Market;
  - **the Quarter enriches the town:** a yearly county Prosperity modifier, read back by the
    local-economy line;
  - **pillars R2:** styles boost the leader's own actions by 20%, and the flat +60 is retired;
  - **the 1.21 migration of `development_level` to `prosperity_level`** in the mod's own files;
  - debug probes `kehillah_quarter_debug.1-5`.

  Still to do:
  - ~~the Affluence rename~~ and ~~the 1.21 triage of the vanilla-override copies~~: **done
    2026-11-23**, see [the 1.21 cleanup record](docs/implementation/2026-11-23-ck3-1.21-cleanup.md);
  - the Commenda decision and Send Our Physician;
  - R7's warning reach, spark step and mobilisation;
  - E1, the predatory host.

  **Next feature proposed (2026-11-20, awaiting Daniel's review):**
  [the Quarter's building tracks](docs/spec/2026-11-20-kehillah-quarter-building-tracks.md):
  - a main building and four core institutions, plus five specialisations, of which a community holds
    one to four;
  - annexes with distinct functions;
  - goods production into the host market;
  - new offices, interactions and decisions;
  - an art plan and a save migration.

  **Backlog (Daniel, 2026-11-20): rename the Prosperity pillar to *Affluence*.** 1.21 has its own county
  **Prosperity** (game concept `county_prosperity`). Rename the display names only; the variable
  `kehillah_var_prosperity` can stay.

  See [the record](docs/spec/2026-11-20-mutual-aid.md). See
  [the trade-DLC research](docs/spec/2026-11-19-trade-dlc-lending-goods-and-districts.md), which also
  covers goods and a Jewish-quarter district.
- **Later slices, roughly in order:**
  - leadership-style benefits rework (R2/R10);
  - Kehillah lending on vanilla loans and usury (R10);
  - mutual aid (R5);
  - Stability against crises (R7);
  - docket petitions (C1/R8);
  - D, which waits for a yeshiva revisit.

**Succession candidates and family continuity BUILT 2026-11-15; source validation/live UI and succession checks pending:** Realm → Succession now offers Kehillah leaders **Review Community Candidates** beside vanilla's Designate Heir control. It opens CK3's native Appointment panel, where candidates, ranks and every score term are already shown; right-clicking an eligible candidate's portrait opens vanilla's character-interaction menu, including **Endorse as Successor**. The endorsement check includes close kin, Kehillah court officers, and Kehillah councillors such as the Dayyan. Endorsement remains a recommendation, not hard designation. A son of the sitting leader receives +15 and another close relative +5, both visible in that score breakdown; office (+25), endorsement (+30), and Learning remain stronger signals. See [the implementation record](docs/implementation/2026-11-15-succession-candidates-and-continuity.md).

**Invited candidacy PROPOSED 2026-11-15:** Keep endorsement restricted to existing candidates. Add a separate **Invite to Stand** interaction for an outsider who can enter a community's appointment contest, reusing the existing Stand for the Seat investment and handover route. A later controlled AI yearly pulse may invite the player if they are a credible candidate; it must not create AI candidacies or bypass the player's response. See [the proposal](docs/spec/2026-11-15-invited-candidacy.md).
**Fallen realms, Jewish risings, and Jewish majorities BUILT 2026-11-15, Daniel's request, xTiger-clean on the new files, live test pending (Daniel runs it):**
- A Jewish ruler who loses his last land in a war may lead a new Kehillah under his conqueror. Up to two of his other Jewish-faith lost counties may form communities under generated leaders.
- In a Jewish-majority county, a landless leader can Raise the Banner against a non-Jewish host realm, for the county or its duchy. The leader may proclaim the rising messianic, which begins or joins a Messianic Mission.
- Other communities of the realm may join as a coalition.
- When the war starts, each town raises troops from its population: levies, light foot and bowmen. Prepare the Rising (0-3) adds armoured foot, crossbows and horse.
- Victory makes each town independent and landed through V47's grant order. Defeat costs pillars; for a messianic rising, defeat brings the mission's reckoning.
- A very, very large community has a small yearly chance to turn its county to its own faith and culture. Its size is measured as Legendary Prosperity, five or more families and Synagogue IV.
- See [design, spike, checklist and four open questions](docs/spec/2026-11-15-fallen-realms-revolts-and-jewish-majorities.md). Victory's land transfer is the high-risk step to watch live.

**Fallen realms, Jewish risings, and Jewish majorities BUILT 2026-11-15, Daniel's request, xTiger-clean on the new files, live test pending (Daniel runs it):**
- A Jewish ruler who loses his last land in a war may lead a new Kehillah under his conqueror. Up to two of his other Jewish-faith lost counties may form communities under generated leaders.
- In a Jewish-majority county, a landless leader can Raise the Banner against a non-Jewish host realm, for the county or its duchy. The leader may proclaim the rising messianic, which begins or joins a Messianic Mission.
- Other communities of the realm may join as a coalition.
- When the war starts, each town raises troops from its population: levies, light foot and bowmen. Prepare the Rising (0-3) adds armoured foot, crossbows and horse.
- Victory makes each town independent and landed through V47's grant order. Defeat costs pillars; for a messianic rising, defeat brings the mission's reckoning.
- A very, very large community has a small yearly chance to turn its county to its own faith and culture. Its size is measured as Legendary Prosperity, five or more families and Synagogue IV.
- See [design, spike, checklist and four open questions](docs/spec/2026-11-15-fallen-realms-revolts-and-jewish-majorities.md). Victory's land transfer is the high-risk step to watch live.

**Headship tenet gates BUILT 2026-11-15 (Sanhedrin), xTiger clean on touched files, live test pending; Kohen Gadol and Mashiach chains PROPOSED:** Restore the Sanhedrin now also needs Iyyun ha-Talmud or Pesak, held by the rite or as a personal tenet; the AI's Sanhedrin and land-petition ambitions use the same gate. **Restore the Kohen Gadol BUILT the same day, xTiger clean, live test pending:** (its decision was replaced on 2026-12-27 by the chain of the rebuilt Temple) after Jerusalem's Temple service is restored, a ruler with Messianic Hope, Temple Service or Sacred Homeland seats a High Priest, either himself as a Kohen priest-king or, as a king, a Kohen courtier seated through a temple holding in Jerusalem. The restorer's rite adopts the Kohanim doctrine, and the High Priesthood heads Rabbinic Judaism only when it has no head. Only Kohanim succeed, and the office lapses otherwise. The spec's section 3 has a four-step live checklist. The headship model (first restored office heads the faith, later offices sit under it or need a reform, rival-minded rites resent it, a recognized Mashiach stands above both) and three open questions for Daniel are in [the headship spec](docs/spec/2026-11-15-headship-offices-and-tenet-gates.md). Live check: a Rabbinic ruler meeting V47's other conditions without either tenet sees the new requirement fail; adopting Pesak as a personal tenet clears it.

**Active messianism, prophecy, and Temple Service BUILT 2026-11-15, 38 focused checks pass; live checks unrun:** three new tenets have personal/follower effects and custom DDS art. Messianic missions solicit real pledges, unlock a temporary landed holy-city recovery war, and face a three-year reckoning. Prophetic claimants can admonish rulers, whose acceptance or rejection has political consequences. Samaritans start with Temple Service; the actual pilgrimage Offer Sacrifice intent distinguishes Gerizim's b_nablus from Jerusalem's b_jerusalem, and Jerusalem requires an endowed institution and Kohen. Doctrine gates preserve derived Samaritan rites; seasonal/cost/calendar-year checks prevent invalid or repeated payments. Sefarim/review/Minds/reform indices append at 15-17, replacement indices at 22-24; existing books keep their ordinals. Native and synod adoption enforce revival conditions. All nine active custom tenets have personal effects. [Build record, integration audit, and manual tests](docs/implementation/2026-11-15-revival-tenets-and-integration-audit.md). xTiger's three added glossary reports and two copied-native audio warnings are documented; live tools/process access and Git metadata remain blocked.

**Ancestral tombs BUILT 2026-11-15; source checked, live checks pending:** Rachel Imenu and Avraham Avinu join Rabbinic Judaism's native venerated-ancestor registry. Kever Rachel (Jerusalem province, representing the Bethlehem road) and Ma'arat HaMachpelah (Hebron) are named travel sites within the existing Jerusalem holy-site county. Both ancestors have no extractable relic charges. Fresh campaign recommended. See [build record and manual checks](docs/implementation/2026-11-15-ancestral-tombs.md). Git delivery blocked by read-only metadata.

**Ashkenaz study and retired-tenet cleanup BUILT 2026-11-15, 30 focused checks pass; xTiger unchanged:** Ashkenaz replaces Legalism with Scholarly Study, gaining the Rabbi virtue. Effect details name Talmudics, Parshanut, and Machshavah mastery bonuses. Geonut, Pilpul, and Minhag Avoteinu are inert migration IDs only. Kiddush ha-Shem now displays Sanctification of the Name, with Brave/Zealous virtues and Craven as the vice. The versioned repair changes only the previous exact Ashkenaz default and removes remaining retired choices. See the dated addendum in [the implementation record](docs/implementation/2026-11-15-tenet-fixes-and-sacred-homeland.md). Live checks and Git delivery remain blocked as recorded there.

**Kohen/Levite random_creation REMOVED 2026-11-15; live check pending:** a Muslim tavern recruit carried Levite because `potential` is not enforced after game start. Unnamed Jewish men without a recorded father now roll 5% Kohen / 4% Levite once at game start, skipping authored history characters. **Open gap: Jewish characters generated after game start get neither trait; needs a creation hook.** See [the record](docs/implementation/2026-11-15-priestly-traits-no-random-creation.md).

**Messianic, prophetic, and Temple tenets proposal SUPERSEDED 2026-11-15:** the [original draft](docs/spec/2026-11-15-messianic-prophetic-and-temple-tenets.md) is retained as design history; see the active implementation above.

**Rashi portrait hair BUILT 2026-11-15; live visual check pending:** his character and bookmark use a longer side part. Western straight-haired Jewish men's ordinary portrait pool excludes the blunt bowl cut while preserving other styles and higher-priority religious hair. xTiger baseline unchanged. See [build record](docs/implementation/2026-11-15-rashi-hairstyle.md).

**Tenet fixes and Sacred Homeland BUILT 2026-11-15, 28 focused checks pass, xTiger baseline unchanged; live checks pending:** fixes native glossary links and retired-tenet visibility; removes the redundant sacred-study decision. Covenant Community uses vanilla conversion/development/artifact/personal hooks without rite penalties or the added aid action; original Communal Identity is Unknown, Gnosticism Prohibited. Scholarly Study values Rabbi/Religious Scholar instead of Erudite; Religious Law also values Rabbi. Sacred Homeland adds Ecclesiarchy holy-site/circuit perks and a half-Piety county holy-site recovery CB with normal holy-war restrictions. Six custom DDS icons are installed. [Build record and manual playtest](docs/implementation/2026-11-15-tenet-fixes-and-sacred-homeland.md). Supersedes the November 14 presentation, aid-action, and status assumptions below. Live tools/process ownership and read-only Git metadata remain blockers.

**Court size by communal means BUILT 2026-11-15, Daniel's request, xTiger-clean, live check pending:** householder families are sized by the community's means: its historical eminence at the bookmark, then its Prosperity band. Room for arrivals drops to two families below Healthy Prosperity and rises to five only at Legendary. The 1066 founding population shrinks by roughly 15%. See [the record](docs/implementation/2026-11-15-court-size-by-prosperity.md).

**Twenty-four new communities BUILT 2026-11-15, Daniel's request, xTiger: only `_article` tips, live test pending (Daniel runs it):**
- **1066 gains 14:** Saragossa (Bahya ibn Paquda), Seville (Judah ibn Bal'am), Málaga, Denia, Barcelona, Gerona, Tudela, Huesca, León, Burgos, Otranto, Thebes, Djerba, and the Qal'a of the Banu Hammad.
- **1178 gains 20:** among them Mosul (Zakkai the Nasi), Thebes (Kuti), Aleppo, Salonica, Tyre, Salerno, Marseille (Isaac ben Abba Mari), Barcelona (Sheshet Benveniste), Regensburg, Hamadan, and the northern Spanish cities.
- **New Almohad losses for 1178:** Seville, Málaga and the Qal'a.
- Generated by `scripts/kehillah_generate_spike_communities.py`.
- **Not built:** the spike's second-tier bench, the Bari/Taranto question, and the traveller cards.
- See [the build record](docs/implementation/2026-11-15-spike-roster-communities.md).

**Tenet polish and Covenant Community BUILT 2026-11-14, source-tested; live/save/UI checks pending:** Reasoned Theology keeps Physician and gives Greek science/revelation a contextual native glossary. Active custom tenets now use English headings, shorter mechanical parameters, and fuller virtue/vice choices; generic book-standing claims and the unrelated Hokhmah Shtadlan bonus are removed. Covenant Community (Am Kadosh) replaces default Jewish Communal Identity, with same-faith affinity across rites and actual shared-heritage mutual aid, leaving vanilla's non-Jewish users intact. Historical rites are initialized before faith statuses; the 867 date and separate character familiarity are corrected. Old-save repair preserves explicit council statuses and book/reform numeric IDs. Twenty-three focused checks pass; xTiger's seven new reports are documented native-glossary validator gaps. See [the build record](docs/implementation/2026-11-14-tenet-polish-and-covenant-community.md) and [manual playtest](docs/testing/2026-11-14-tenet-polish-and-covenant-community.md). This supersedes the earlier Jewish Communal Identity roster, Hebrew-heading policy, and startup assumptions below.

**Lost communities and starting eminence BUILT 2026-11-14, Daniel's request, xTiger-clean (no new reports), live test pending (Daniel runs it):**
- Destroyed and abandoned communities are tracked in [a CSV](docs/data/kehillah-lost-communities.csv).
- They are seeded into place memory at the bookmark: the Almohad end of Córdoba, Lucena, Granada, Fez and Mahdia; the 1096 Rhineland and 1099 Jerusalem losses with re-establishment; Kairouan.
- Each county remembers its peak Standing in words.
- Former sites show in ash on the Jewish Communities map with a history hover, and in a new "Lost communities" section of the world ledger.
- Each authored 1066/1178 community has a historical eminence tier (1–4). The tier sets its starting buildings and its starting Talmud orders and other works.
- See [the build record and checklist](docs/implementation/2026-11-14-lost-communities-and-start-eminence.md) and [the research spike](docs/research/2026-11-14-sefer-haqabbalah-and-benjamin-community-spike.md).
- **Backlog (Daniel, 2026-11-14):** Benjamin of Tudela and Petahiah of Regensburg as 1178 traveller (adventurer) bookmark cards; not built.
- **Open:** whether to move Bari's 1178 seat to Taranto (Bari was razed in 1156).

**Faith, rite, tenet, and holiday revision BUILT 2026-11-14, source-tested; live/save/UI checks pending:** implements Daniel's November 14 specification and implementation decisions. Three-core rosters no longer spend a slot on Rabbinic/Karaite identity; authority/canon stay doctrinal. Independent non-DLC Iyyun ha-Talmud and Piyyut (Poet virtue) add portable practices; Hokhmah has a separate reasoned discussion; Sacred Homeland alms follow the giver's own holy sites. Institutional Headship replaces Malachi's generic-creation block. Holiday selection filters occasions and household requirements before drawing, includes courtiers, preserves cadence, and has non-Rabbinic variants and conversion-safe queues. Kiddush ha-Shem no longer rewards or increases deaths; only a qualifying affected faith learns it. Stable book integers, old-save mapping, and historical arguments are audited. Twelve focused checks pass; broader crisis-suite failures and unavailable live tooling are recorded in [the verification checklist](docs/testing/2026-11-14-faith-rite-tenet-holiday-revision.md). See [the build record](docs/implementation/2026-11-14-faith-rite-tenet-holiday-revision.md). This supersedes earlier tenet-roster/status assumptions below.

**Rationalist study and pietist crisis hooks BUILT 2026-11-13, source/xTiger checked, live test pending:** Hokhmah or vanilla Alexandrian Catechism improves mastery of works of thought; vanilla Asceticism improves the risky communal fast. The tenets keep cross-government character modifiers, and the book/crisis hooks read the tenet only when those actions are available. No new tenet or rationalist rite was introduced. See [the implementation note](docs/implementation/2026-11-13-rationalist-study-and-pietist-crisis-hooks.md).

**Tenet startup and portable names BUILT 2026-11-13, source/xTiger checked, live test pending:** Bavel's displaced Halakha is Known in faith history; fresh starts no longer run the Sefer status migration after the lobby. Rabbinic, Karaite, Kabarist, Haymanot and Samaritan starting statuses are recorded at faith level. Custom tenets retain Jewish names for Jewish rites and use general names elsewhere, with small general effects where absent. The Gaon's cherem jurisdiction now reads the recipient's actual head of rite. See [the build record](docs/implementation/2026-11-13-tenet-startup-and-portability.md).

**The bench's sources BUILT 2026-11-13, Daniel's request, xTiger-clean (no new reports), live
test pending (Daniel runs it by hand):** each Bet Din case lists the works on its Mishnaic order
that the faith knows (Popular or higher in the convener's rite, in circulation), up to five, the
judges' works first, with the judges who have mastered each. Each judge who has mastered a listed
work adds to the ruling's starting tally (6 each, 22 for a full bench). The tooltip shows this as
minor, moderate or major. See [the implementation record and checklist](docs/implementation/2026-11-13-bet-din-bench-sources.md).

**Rabbinic rite differentiation BUILT 2026-11-12, source/xTiger checked, live test pending:** Bavel now emphasizes Geonic authority, Ashkenaz Hasidut, Yerushalmi ritual celebrations, and Yordei Merkavah Rabbinic study. Sepharad retains legal pronouncements pending the broader tenet audit. Yordei Merkavah inherits Jewish pluralism and participates in Recognition of the Sages. A rite-head's cherem jurisdiction follows the recipient's actual head of rite; a faith head's is faith-wide. See [the implementation record](docs/implementation/2026-11-12-rabbinic-rite-tenet-pass.md).

**Neighbouring community crisis aid BUILT 2026-11-12, source/xTiger checked (baseline unchanged), live test pending:** nearby Kehillot—defined by the existing medium-distance mutual-aid network—now hear of a crisis at its outbreak and after its political settlement. They can send tzedakah, fast, advocate, restore confidence after deliverance, fund relief after an attack, or open temporary shelter to displaced households. Gifts reward Piety and the giver's Greatness and create grateful opinion, not a coercive hook; struck-quarter relief advances the existing Recovery track. See [the design record](docs/spec/2026-11-12-neighbouring-community-crisis-aid.md).

**Jewish rite names and icon diversity BUILT 2026-11-12, source/xTiger checked, live UI check
pending:** the mainline rite displays as Minhag Bavel, while the faith stays Rabbinic Judaism;
Yordei Merkavah is localized, though the latest screenshot still showed the vanilla name.
The Bavel, Yerushalmi and Sepharad rites have their own
descriptions. Eleven new 100×100 faith/rite icons cover the requested lectern, scroll, star,
wheel, book, ark, tablets, horse, ship, Italki menorah and Romaniote oil lamp; Yerushalmi uses
vanilla's menorah. Italki and Romaniote art is ready for future rites but their current
communities keep their existing rite assignments. The broken localization encoding that showed
raw keys is corrected. See [the implementation record](docs/implementation/2026-11-12-jewish-rite-icons-and-names.md).

**Jewish icon revision BUILT 2026-11-12, live UI check pending:** Ashkenaz now uses an open
blank-parchment Torah scroll with plain wooden rollers, Bavel a front-facing book-topped shtender,
Sepharad a Jewish hamsa, and Yordei Merkavah a muted, single-material Tree of Life motif.
The Torah and shtender have a subtle carved and parchment finish to match vanilla CK3 icons.
Their silhouettes were enlarged after the character-list screenshot showed them too small.
The Rabbinic faith uses vanilla `judaism_01`; the ornate star is available in the custom Jewish
faith icon picker. Earlier DDS icons remain for comparison. The user-supplied UI screenshot still
showed `Merkabah` and vanilla stars on faith rows; a unique localization key now addresses
the name, while faith-row icon behavior needs a fresh-game check. Faith-level and rite-level
icons are distinct fields in installed CK3 1.20.1 source. See the third-pass section of the
implementation record linked above.

**Medieval Rabbinic Minhagim — first implementation slice BUILT 2026-11-12, expanded 2026-11-12;
xTiger source check clean for changed files, live probe pending:** the faith remains Rabbinic
Judaism and the mainline `rabbinism` rite displays as Minhag Bavel. Minhag Yerushalmi has a
distinct foundational Talmud Yerushalmi canon; in 867 it represents Jerusalem, Tiberias, the
Italian Kehillot (Rome, Lucca, Bari, Oria and Palermo) and Constantinople, as Palestinian-influenced
local practice under continuing Geonic scholarly authority. Outside the Levant, this regional
assignment applies only in 867. Minhag Sepharad is seeded in Sephardi communities from 1066. The 867/1066/1178
Gaonate holders are set historically.
No existing community is labeled Karaite: the evidence found Karaite presence at Toledo/Talavera
and important minority congregations in Fustat and Constantinople, but no proven majority locality
that fits one community per place. Live initialization checks for rite creation, canon, and title
holders remain pending. See [the implementation record](docs/implementation/2026-11-12-medieval-rabbinic-minhagim.md).

**Cherem leadership and realm-office forfeiture BUILT - 2026-11-11, source checked,
live test pending:** leaving communal leadership now clears the realm Jewish
headship and its associated court service through the shared departure path;
engine title losses get a deferred check, and quarterly cleanup includes former
leaders to repair affected saves. *The Ban Is Read* offers teshuvah before
resignation: the existing 200-Piety, one-year penance with a shared five-year retry
gate, retaining leadership at -1 Stability per quarter while judgment is pending.
Refusal returns to the leadership choice. See the
[implementation and live-test checklist](docs/implementation/2026-11-11-leadership-cherem-and-office-forfeiture.md),
which supersedes the two-option response described in the earlier cherem entry.

**Standing on one scale BUILT - 2026-11-11, Daniel's request, xTiger-clean, live test pending
(Daniel runs it by hand):** a book's standing in a rite is one scale of twelve tiers, Anathema,
Banned, Rejected, Contested, Obscure, Popular, Celebrated, Esteemed, Authoritative, then
Foundational, Prophetic and Divine fixed by doctrine. The bands and the Class line are gone;
neighbouring tiers share a colour. Gates now mean their tier (Popular read, Celebrated praised,
Esteemed taught, Authoritative relied on); a Machloket the critics overwhelm pronounces Anathema
for 30 years. Old saves remap 8-10 to Authoritative once. Spec:
[2026-11-11-standing-one-scale.md](docs/spec/2026-11-11-standing-one-scale.md). **Next,
proposed:** the next gate as a ✓/✗ checklist on the work page, with points toward the target, the
ceiling's cause and a falling warning; then canon per rite and a door into Foundational.

**Reviews and Cherem - 2026-11-11, BUILT (players' reviews, AI reviewers, the cherem track), not live-tested:** any rabbi (any adult, for
Karaites) may give a book a haskamah or a cherem, weighted by Learning, Piety and scholarship;
AI reviewers judge by tenets (a small opposition table plus vanilla rite hostility) and
personality; a cherem track for people (Nezifah, Niddui, Cherem) with teshuvah; a community leader
banned only by a synod, the head of rite or the Sanhedrin, then steps down or carries on at a
large Stability cost. Revised the same day: a cherem needs no mastery (mid-reading or
arbitrary); a haskamah at mastery ties the giver's Piety to the book's later rises and falls.
Spec: [2026-11-11-reviews-and-cherem.md](docs/spec/2026-11-11-reviews-and-cherem.md).

**Rulings, sermons and gates - 2026-11-11, Daniel's decisions. Gates and docket BUILT,
xTiger-clean, live test pending (Daniel runs it by hand; steps in the spec's build record):**
- BUILT: Popular and Celebrated by points alone; Esteemed by 5 masters; Authoritative by genre
  (Talmudics cited in rulings, Parshanut preached from, Machshavah changed readers' minds, 3 each,
  30 years, author dead).
- BUILT: the Bet Din docket by the six orders of the Mishnah. Any mastered work covering a case's
  order opens its source option, and *On Whose Authority?* names the work (grounded, innovative,
  by conviction). The named work counts the citation. **Responsa are cut for now.**
  **2026-11-24 docket expansion:** Daniel's [250-case Mishnah-audited research workbook](docs/research/bet-din-docket/CK3_Bet_Din_Docket_250_Cases_Mishnah_Audited.xlsx) is archived in the repo. Its choices are explicitly unapproved prototypes. Cases 15–114 implement 100 authored hearings; the newest thirty adapt BD-192–220 and BD-222 (BD-221 was already case 18). The pool includes Iberian, northeastern African, Mediterranean, Ashkenazi and Teimani eligibility alongside broad cases. All have fact-sensitive choices, pillar tradeoffs, and source hooks; xTiger checked, live hearings pending. The other 150 proposals are not implemented. See [the integration record](docs/implementation/2026-11-23-bet-din-docket-research-integration.md).
- BUILT: sermons, once a year. A rabbi who knows the Torah preaches, or outside Rabbinism a
  scholar of Learning 12 who has mastered it; the Dayyan preaches when the leader cannot. Five
  topics (the portion, neighbours, tzedakah, the peace of the city, a time of trouble), two fitting
  Parshanut texts, each counting toward its Authoritative gate once per community. A Jewish
  adventurer may *Preach as a Maggid* for renown or alms.
- BUILT: Machshavah changing minds. On mastering a Machshavah book its tenets gain twice the
  popularity, and the reader may adopt one he does not hold: a player chooses, the AI rolls by
  traits and his rite. A playable character takes a personal tenet; anyone else a leaning. Each
  counts toward the book's Authoritative gate. To check live: whether Jewish characters have
  personal-tenet slots.
- BUILT: reviews by players. A haskamah on mastering a book or from its page; a cherem from its
  page (half weight unread) or while reading a book against one's faith. Weighted by Learning,
  Piety, scholarship and office, in the reviewer's own rite; a haskamah ties the giver's Piety to
  the book's later rises and falls; a cherem on a book that reaches Esteemed costs Prestige.
- BUILT (Daniel, 2026-11-11): the library adds Greatness by its books' standing (canon 2 each, up
  to Authoritative 5; Banned −4, Anathema −8; between −40 and +80), and the Greatness floor drops
  from 60 to 30. Works of other traditions are Obscure to the Beta Israel and the Samaritans, not
  Banned or Rejected (older saves repaired once).
  *2026-12-29 (Daniel): the Torah itself was Divine to every rite. It is now Rejected by the
  Samaritans and Obscure to the Beta Israel, who have a Torah of their own ([addendum](docs/spec/2026-11-11-standing-one-scale.md)). Not yet seen in the game.*
- BUILT: AI reviews on vanilla's measures (no modded opposition table): a reviewer's stance on a
  book comes from his rite's tenet statuses, his personal tenets and leanings, the tenet's
  spiritual-fulfillment fit with his virtues and sins, faith hostility and the author. AI give
  haskamot on mastery and bans while reading; a few scholars ban new books unread. A haskamah is
  for a book written in the last 50 years and Obscure to Esteemed. Seek an Approbation reworked:
  the approver reads the book, and answers by the author's renown and devotion and his stance.
- BUILT: the cherem track for people. A score of 0-100: Nezifah at 25, Niddui at 50, the full
  Cherem (vanilla's In Herem) at 100. Bans on your books, your books falling to Banned or Anathema
  and reading forbidden books fill it; below Niddui it fades. A community leader stops at 99: only
  a synod (a new herem motion), the head of his rite or faith, or the Nasi can ban him; he then
  steps down (the existing step-down path) or carries on at a heavy Stability cost. Teshuvah: a
  year of penance, judged by the head of the rite or a court of three. Departures and the live
  test (the step-down needs its own) are in the spec's build record.
  REVISED the same day: the track is one lifestyle trait (Reproved, Nezifah, Niddui, In Herem)
  whose XP is the score; a Bet Din's cherem uses it too; teshuvah lowers it one level and gives up
  the forbidden books in your library. See the spec's addendum. Later: no leader cap (anyone at 100 is in
  herem and hears The Ban Is Read), the Heresiarch icon, and founding a new rite clears the trait.
- Later: Zeraim and Tahorot cases; an order chosen by the author in the writing chain.

Spec: [2026-11-11-rulings-sermons-and-gates.md](docs/spec/2026-11-11-rulings-sermons-and-gates.md).

**Sefer languages BUILT - 2026-11-10, Daniel's request and same-day review, xTiger-clean, live
test pending (Daniel runs it by hand):** every catalog work has one language (Hebrew, Aramaic, or
Arabic for Judeo-Arabic; Greek and Latin ready for translations). Hebrew is vanilla's
`language_israelite`, spoken by vanilla's extinct Hebrew culture (no Judean/Israelite cultures
added). Mastery is now a roll, not a Learning threshold: 50% base, ±4% per point of Learning from
10, −50% for a language he doesn't know (vanilla's yes/no), only −30% when it is a liturgical
tongue of his faith (by 1.20 rite: Hebrew/Aramaic for Jews, Karaites Hebrew only; Latin, Greek,
Syriac Aramaic, Arabic for the others), shrinking by 10 with each book he masters in it and offset
(never past zero) by +15% for a yeshiva and +15% for a Dayyan who knows the language, plus terms for depth in the field, Talmud Torah, personal tenets, Diligent/Lazy/Scholar/
Theologian and rereading, clamped 5–95%; every book can be tried, and the Learn Torah picker and the
library show each book's chance with the full breakdown. Mastering three books
in a liturgical tongue teaches it; Arabic and the rest are not learned by a Jew by reading. An author
chooses Hebrew, Aramaic or his own tongue (*In What Tongue?*): his own is easier and readable only
by speakers, and its prestige follows vanilla's court languages, rechecked yearly: a great royal
court's language caps at Authoritative, any court's at Classic, a tongue no court speaks at
Esteemed and starts a tier lower (Hebrew and Aramaic uncapped). The library detail and the Sefarim
ledger show the language, your fluency and the mastery chance as a breakdown. **Watch:** German is
the Emperor's court language, so Judeo-German books rank high too. **Next: translation** as
editions of a work, proposed in [the spec](docs/spec/2026-11-10-sefer-languages.md) §6, which also
has the test checklist (§8).

**Study timing and mastery tooltip BUILT - 2026-11-11, xTiger baseline unchanged,
live UI check pending:** Learn Torah now aims at a four-to-eight-month reading
with Learning shortening the duration. Its native scheme chance describes
finishing a reading; the separate per-book mastery roll still determines
understanding. The Beit Midrash's Study tooltip displays that roll's direct
script value above its breakdown instead of the zero headline shown in
Daniel's screenshot. See [the implementation note](docs/implementation/2026-11-11-study-sefer-timing-and-tooltips.md).

**Expanded historical Sefer catalogue BUILT - 2026-11-12, source check pending:**
the 143-work catalogue now has 168 entries. It adds tannaitic legal midrash,
classical homiletic and targumic works; further Karaite texts; Samaritan
Pentateuch, Targum, *Memar Marqah* and *Defter*; Beta Israel's Ge'ez *Orit*
and *Te'ezaza Sanbat*; and carefully marked historical/polemical material
including *Yosippon*, Philo, Josephus and *Toldot Yeshu*. The latter is a
Contested Machshavah text, not ordinary doctrine. The system now supports
Samaritan and Haymanot baselines, their tradition-specific Divine scripture,
and vanilla Ethiopic and Tamil reading languages. The Cochin Copper Plates
represent Indian Jewish community memory without inventing a medieval Indian
rabbinic corpus. See [the build record](docs/implementation/2026-11-12-expanded-historical-catalog.md).

**Adventurers, seats and invitations BUILT - 2026-11-14, Daniel's request, xTiger-clean, NOT
live-tested:** an amendment to Stand for the Seat, below.
- **Scoring:** culture (-20) replaces the minhag-region term; the stranger term is -20 and only a
  marriage waives it; a rabbi's record (Parshanut, Talmudics, Hashkafa, +5/+12/+20 per track) is a
  bonus, so a great rabbi no longer escapes anything.
- **Adventurers can weigh and stand for a seat.** Winning one is the risky path: an adventurer's camp
  would have met `change_government`, which ends in Game Over. He now takes `kehillah_succession.0010`'s
  scaffold route instead, and his camp title is destroyed. **Test V13 first.**
- **Invitations:** an old or ill AI leader's community writes to a Jewish player: +15 and half cost.
- **Visit the Jewish Community:** a Jewish adventurer in a county with a community may pray there,
  take a family into his company, or speak about the seat. This replaces the proposed "Seek Out
  Jewish Families".
- **Found a Jewish Community is open to every Jewish faith.** A Samaritan founder's library may start as
  the Rabbanite default; V16 checks.
- [The spec](docs/spec/2026-11-14-adventurers-seats-and-invitations.md); validation V13 to V17 in
  [the checklist](docs/testing/2026-11-08-stand-for-the-seat-validation.md).

**Stand for the Seat BUILT (first pass) - 2026-11-08, Daniel's request, xTiger-clean, live test
pending (Daniel runs it by hand):** a player who leads a community can **Weigh Their Seat** on
another same-faith, AI-led community's leader. The event shows:
- his score and his place in the line;
- the front-runner;
- whether he is a stranger (only a great rabbi, or a man married into a local family, escapes the
  stranger term);
- what the seat offers.

He can put his name forward there, which invests in his own candidacy so he enters that seat's own
`kehillah_leadership` line, the way vanilla's request_governorship works. He can also ask the
sitting leader to name him successor. If he is first when the leader dies, the engine gives him the
seat. A day later, his old community passes to its own heir and his Quarter is rebuilt for the new
one. AI candidacies are not built (player action only). The community-card block and ledger column
are not built either; the weigh event stands in for them.

- [The spec](docs/spec/2026-11-08-stand-for-the-seat.md): section 7.0 is the route, section 13 the
  build.
- [The validation checklist](docs/testing/2026-11-08-stand-for-the-seat-validation.md): **V1 (the
  game loads) and V3 (a declared outsider is in the line) decide whether the design stands.**

**Crisis funding control - 2026-11-08, source checked, live check pending:**
Armed Host shows a compact funding ledger with gold spent in this crisis, points
bought toward Quarter held, and a button showing the next marginal price. The
button applies the existing guarded contribution effect directly; the decision
remains for AI but no longer occupies a full-width situation action. Existing
saves begin recording the exact gold total with their next contribution.

**Community Safety planning page - 2026-11-08, source checked, live check pending:**
Military's duplicate crisis races and actions are replaced by a situation link,
two pressure rows, a protection summary, and links to Bet Din and Shtadlan tasks.
Court rivalry, a vizierate, and local agitation make Granada Tense in 1066
despite Badis's favorable outlook. Eligible incidents have a 1% annual floor;
active crises and cooldowns still suspend the roll. A new Shtadlan task seeks
  a temporary public assurance from the host's religious adviser. Important
  Actions recommend the Bet Din planner and eligible Shtadlan council routes,
  while the crisis alert takes priority during an active crisis. See
[the design](docs/spec/2026-11-08-community-safety-planning.md) and
[the human test plan](docs/testing/2026-11-08-community-safety-human-test.md).
The GUI and council task have not yet been verified live.

**Beit Midrash shelf and Ledger of Sefarim BUILT - 2026-11-08, Daniel's request, xTiger-clean,
live test pending (Daniel runs it by hand; needs a restart):** the Books page is now three genre
tabs. Each opens on its foundational centrepiece: the Torah in the ark with the Prophets and the
Writings; the Shas case with a gap for each missing order; or, for Machshavah and Karaite
Talmudics, a reading stand with the library's most esteemed work. Below it are shelves of books
of one height, whose width and binding follow their standing in the viewer's rite and are
rebound when it changes. A missing Tanakh part, or a missing Bavli order where the Bavli is
canon, is flagged. The Acquire and All works pages became one **Ledger of Sefarim** window of
the works the community knows of (obscure and forbidden books only once met), with date, place,
language, a linked author (three new Karaite author characters), standing, tenets and Seek a
copy. See [the record and test checklist](docs/implementation/2026-11-08-library-shelf-and-ledger.md).

**Library visual pass - 2026-11-08, source checked, live rendering pending:** stable Hebrew book
cartouches, painted bindings, ark and lectern, Hebrew-labelled Bavli and Tanakh codices, a wider and scrollable work page, and a compact
ledger with a selected-work card, copy filters and date/name sorting. See
[the implementation record and human check](docs/implementation/2026-11-08-library-visual-pass.md).

**Manuscript acquisition access BUILT - 2026-11-11, Daniel's request, source checked:** the
local-copy option now explains that a Beit Midrash is the library while a Sofer's Workshop is the
copyist. A basic workshop is a short, inexpensive extension of a community that already has a
Beit Midrash (25 gold and 25 piety, no charter petition). Workshops are seeded in the established
scriptorial hubs—Mainz, Troyes, Narbonne, Lunel, the principal Andalusi communities, Baghdad,
Sura, Jerusalem, Rome, Constantinople, Kairouan, Alexandria and Fustat—while smaller communities
still obtain one through normal construction. Live check pending: begin in Granada and confirm the
workshop is present and the local-copy requirement is intelligible.

**Haymanot library first pass - 2026-11-10, source checked, live rendering pending:** Beta Israel
libraries are a distinct tradition. New libraries begin with the Torah alone, without the
Rabbanite Mishnah or Talmud seed; their card and map label identify Haymanot, and the card omits
Talmud counts. An older, unchanged six-work seed is corrected on the yearly pass, while acquired
books are preserved. The Orit is broader than this one represented work; Ge'ez editions await
per-copy language support rather than changing the Hebrew Torah work globally. Probe with
`event kehillah_sefer_v2_debug.3` followed by `.16` on a disposable save.

**Sefer ha-Qabbalah roster tranche BUILT - 2026-11-08, Daniel's request, xTiger-clean, live test pending:** 86 new historical characters (Geonim of Sura and Pumbedita, exilarchs, Gershom, the grammarians), 51 invented wives for every father with attested children (38 of them retrofitted into the 1066 roster), and holder history on Sura, Baghdad, Cordoba, Granada, Mainz and a new history-only Pumbedita academy. See [the build record](docs/implementation/2026-11-08-sefer-haqabbalah-roster.md). **Next:** Tannaim and Amoraim, the Palestinian Gaonate, earlier exilarchs, and Kairouan/Worms terms.

**Sefer system redesign BUILT - 2026-11-08, Daniel's decisions and request, xTiger-clean, live
test pending:** every layer of [the redesign](docs/spec/2026-11-08-sefer-system-redesign.md) is
built: standing per rite, the full tenet roster, the Tanakh and Shas-first libraries with a
Greatness row for missing orders, rounds and the siyum, named works as gold ambitions in the
writing chain, authored works, approbations, judging and citations, the Machloket, temple-holding
libraries for landed rulers with a Library window, chip and map mode, ransom and seizures,
landed yeshivot, and Karaite Kehillot. See [the build record and test checklist](docs/implementation/2026-11-08-sefer-redesign-build.md),
which also lists the eight departures from the spec and the vanilla rite-divergence systems used.

*Earlier the same day:* **Sefer system redesign - 2026-11-08, Daniel's request, PROPOSAL (approved
the same day; superseded by the BUILT entry above):** [the redesign](docs/spec/2026-11-08-sefer-system-redesign.md) moves libraries off
the domicile onto titles Jewish rulers hold with a seat on the map (a Kehillah's title, or a
landed ruler's barony with a Beit Midrash building), opened from one Library window and a
Libraries map mode. Each Jewish rite gets its own ten-tier standing ladder for every work, Banned
to Pillar, under fixed canon tiers (Oral Torah, Prophets and Writings, Torah) no book can reach;
vanilla tenet status sets how high a book may climb. It adds controversy-based tenets (Hokhmah
against Emunah Temimah first), the Tanakh in every library, a complete Shas as the Rabbanite
priority and yeshiva requirement, repeatable study rounds with a siyum, authored works that climb
through copies, approbations, teaching and citations, a Machloket situation, wider acquisition
with losses and ransom, and a patronage road to a yeshiva for landed rulers. Section 13 lists
eight questions for Daniel; section 11 lists the spikes; section 12 the build order.

**Community goals removed - 2026-11-07, Daniel's decision:** the S6 "Set the Community's
Goal" system (one of four goals, a ten-year deadline, a pillar reward or a Stability loss)
is gone. Daniel: it "works against the grain of how other ck3 systems work". Removed: the
decision, its events, effects, triggers, custom loc and loc; the quarterly check; the
daughter-community credit in both founding effects; the two message types; its script values;
the Standing tooltip row; debug events .123-.125. No other system read its counter. Old saves
keep a few unused title variables (`kehillah_var_goal*`), which is harmless. This also retires
a bug found the same day: "Secure Our Rights" counted building rights getting worse as success.

**Fallback charter pillar points fixed - 2026-11-07, source-checked, not live-tested:** the V15
charter (hosts neither Christian nor Muslim) read its moneylending and walled-quarter rights
with `vassal_contract_has_flag`, which never matches a tributary charter, so both added 0 and
their tooltip rows said "none". `kehillah_refresh_charter_state_cache_effect` now caches them
(`kehillah_charter_cache_lending`, `_walled`) and the values and rows read the cache.
**To test:** a community under a non-Christian, non-Muslim host with pawnbroking or a walled
quarter shows the Prosperity/Stability lines after one quarterly pulse.

**Charter terms now say what they do - 2026-11-08, Daniel's request, source-checked, not
live-tested:** every Host Charter level's `_desc` now lists its effects the way vanilla's
special contracts do: a bold "Community Privileges / Restrictions / Obligations" header, one
bulleted effect per line, then the flavour paragraph. Pillar changes are sizes; the security
term's harm reduction and the tribute rates come from script values
(`kehillah_charter_*_harm_reduction_percent`, `kehillah_tribute_*_percent`), so retuning them
updates the text. Levels with no effect keep their flavour line alone, as vanilla's defaults do.
Daniel found the contract window "very tall": the four policy terms (and V15 lending) are now
`display_mode = radiobutton` rows; only Tribute keeps a tree, as vanilla keeps one for taxes and
levies. The Laws tab shows one row per term, each with the level's description as its tooltip,
and adds Tribute. `KEHILLAH_DOMAIN_CHARTER_TERMS` (Laws, map view, letters) picks a block per
package, so a V15 charter no longer shows the Muslim terms' names.
**To test:** (1) open the Host Charter window under a Christian and a Muslim host: the window
is shorter, radio labels are not cut off ("Host Protection" is the longest), and each level's
tooltip shows the header, bullets and flavour, with 10%/20% and 20%/30% filled in; (2) check
whether a radio row lets a term jump two levels in one negotiation (the tree allowed one step;
`parent` is still set); (3) Laws tab rows and tooltips, for both packages and a V15 charter;
(4) `error.log` stays clean after hovering them.

**Advice lessons - 2026-11-06, built, awaiting Daniel's live test:** A seven-step
"Leading a Kehillah" lesson and a one-step tip for Jewish adventurers now use vanilla's
Reactive Advice system. xTiger is clean on them, but they have not run in-game. See the
[notes and test checklist](docs/implementation/2026-11-06-kehillah-advice-lessons.md),
which also list the follow-ups: game concepts, situational tips, and a crisis tip.

**Crisis response redesign - 2026-11-06, first full pass awaiting human playtest:**
The [approved crisis response and recovery spec](docs/spec/2026-11-06-crisis-response-and-recovery.md)
supersedes the old three standing actions. The main checkout now has three one-use
category entry points in each of Agitation and Armed Host, saved proposal draws,
interactive measure scenes with adviser/trait/grade modifiers, an income-based
Armed Host contribution, residual phase carryover, a transition chronicle, and
grade-capped distinct attack scenes. Spared and Quarter Held settle and close;
only a struck quarter enters Endure/Collapse Recovery. Its conditional needs
include local care, the ruler's actual aid choice, intercommunity tzedakah and
books, ransom for deferred captives, the existing forced-convert return chain,
and a petition to revisit the agitator's fate. A hostile ruler's expulsion edict
starts the existing departure flow before the closing chronicle. xTiger ran on
2026-11-06: 15 errors, all existing baseline findings; no new crisis errors.
Daniel will run the [human test plan](docs/testing/2026-11-06-crisis-human-test-plan.md).
The first pass deliberately reuses the older event pools, so the full proposed
action breadth, individualized hostile-development ledger, all nuanced promise
outcomes, and damage-specific memory prose remain iteration work after the live
flow is seen. The old Suggested crisis responses item below is superseded.

**Leader death in struck quarters - 2026-11-07, source change awaiting live check:**
The final attack accounting no longer rolls an unseen fatal injury for a player leader;
visible attack/captivity scenes determine their peril. AI leaders keep the abstract
severity roll. Granada's captive death paths now set the same family aftermath as
the old report death. A future Granada-specific confrontation can restore historical
lethality with player agency. See the human crisis test plan.
**Attack report wording - 2026-11-08, source change awaiting live check:** The report
now lists only recorded losses, explains wider disruption when no one died or
converted and no buildings fell, and uses neutral names for a host and its war
across Christian and Muslim crises. An already open report needs a fresh game
launch and an earlier save to show the revised text.

**Recovery opening gate and Nagid notice - 2026-11-07, source change awaiting live
check:** Stage 4 is active Recovery until the final chronicle marks the situation
done. The crisis admission and danger status now distinguish this from a closed
crisis, so a quarterly incident cannot open another crisis during Recovery; the
one-year cooldown still begins at final closure. Nagid loss notices now identify
the failed Standing, personal, seat, or office requirement; the Standing notice
shows the current value and Healthy threshold.

**Crisis openings - 2026-11-06, Daniel's request:** Every crisis, banner and alert now
starts when its opening popup appears, not when it is answered, so the banner no longer
reads as a result of the choice. Sudden hosts start their war at that moment too. Every
opening's title now begins "Crisis:", and the Granada poem event sets out the stakes in
its text. See the [addendum](docs/implementation/2026-11-01-crisis-acknowledgment.md). Source
checks and xTiger are the only verification so far; a live pass of each opening is pending.

**Sinister Verses choices - 2026-11-06, Daniel's request:** The three answers are now
different bets: a sure small gain from the elders at a Stability cost, an Intrigue gamble on
burning, and a high-stakes appeal to the emir. See the
[addendum](docs/implementation/2026-10-29-granada-chain-rewrite.md). Not yet played.

**Crisis action tooltips - 2026-11-06, Daniel's request:** An unidentified edit around 11:09
replaced the short tooltips and added officer-led alternatives. Daniel chose the short format,
then asked that it read like vanilla. Options now use the `flavor` field and one effect per
line, rewritten from the current script. Pushes run in `hidden_effect` with a size line, so a
hover no longer shows the default 12. Every rolled measure, riskier approach and Sinister
Verses gamble now sends a result toast; the rolls used to resolve silently. Not yet played.

**Crisis result toasts - 2026-11-06, Daniel's request:** Toasts now name what happened, such as "The Hungry Are Fed", and cover rolled outcomes in the answer, lord, gate, accusation and letter scenes. The Emir's Confidence has three different bets. The warning events in `events/kehillah_crisis_events.txt` now do the same for all 40 rolled outcomes. Not yet played.

**Going back from a crisis action - 2026-11-06, Daniel's request:** Clicking a crisis
action now only considers it. The final choice in the next scene spends the category,
and "Consider another course" returns to the same options for free. See the
[spec addendum](docs/spec/2026-11-06-crisis-response-and-recovery.md). Source tests and
xTiger pass; a live pass is pending.

**Crisis action tooltips - 2026-11-06, Daniel's request:** Every crisis action now has a
short tooltip: one vivid line, then labelled Result, Success, Failure and Lasting lines,
then what decides it. Pushes show as small (up to 8 points), moderate (up to 14) or large.
Tooltips stop narrating the next scene, which shows its own cost and odds. Sizes are
hand-written because outcomes sit in a later scene;
`scripts/test_kehillah_crisis_action_tooltips.py` checks measure sizes against the script.
Corrections: Answer the Accusation rolls Learning, not Diplomacy, and the promises that
barricades, shelter and retreat help after a breach are gone, because those only feed the
chronicle. If those three should matter in a breach, that is new design work. Rendering is
not yet checked live.

**Debts crisis writing - 2026-11-05, Daniel's request:** "Debts and a Dear Year" no
longer cites York 1190, which most start dates predate (York has no community at all
before the 1178 start). Its text also no longer assumes a Countinghouse, which is an
optional building.
**Was blocked until the trade DLC shipped; unblocked 2026-11-19:** gate the debts opening to communities that are
actually lending. Today it can fire for any community, though all of its text assumes
open loans in the town. The only natural start is the debts branch of
`kehillah_crisis_opening_pulse_effect` (`kehillah_crisis_effects.txt`), with its odds
in `kehillah_crisis_debts_chance_value`; the debug events bypass it deliberately. Read
the DLC's lending data there rather than building a homegrown loan record first.
*2026-11-19 correction (Daniel): the trade DLC is out; the installed game is 1.21.0.3.
Its markets and trade goods are in `common/trade/`. **Lending is in the merchant files.**
A loan is a `story_cycle_loan` with `creditor`/`debtor` relations, made by vanilla's
`set_up_new_loan_effect`, and Judaism's usury doctrine is `doctrine_usury_outsiders_only`.
"Actually lending" can therefore be a real test: whether the leader is a `creditor` of anyone.
See the pillars spec, addendum R10.
Market and trade-good data should feed `kehillah_bd_local_economy_value`, the hook v33
reserved for it. xTiger is a 1.20 fork, so expect false positives on 1.21 tokens until it
is updated.*

**Community Safety risk display - 2026-11-05:** The Military panel now puts the
incident band and yearly chance up front, with exact drivers in one tooltip;
active warning bars have direct labels and protections move into compact
tooltips. Prosperity raises danger more than Greatness, while Stability lowers
it. See the [implementation record](docs/implementation/2026-11-05-community-safety-risk.md).
Source and xTiger checks passed; live visual and tooltip verification remain
pending.

**Suggested crisis responses - 2026-11-05:** Agitation and Armed Host now offer
shortlists of up to three eligible courses. The elders' counsel now opens the
selected action's first meaningful scene directly, including the emir's approach
with the patron already selected. The elders' counsel confirms seven simple
actions before calling shared effects; the three standing menus and Military
buttons apply those same effects directly, with costs and results in their
tooltips. Free
appeals and public answers join the pool. Paid suggestions require a treasury at
least five times the cost, so a technically affordable but steep payment is not
favored. The button blocks repeated clicks while the counsel opens.
The screenshot follow-up moves the shortcut into a compact button beside Actions,
retaining exactly three full-width standing action rows. The raw decision key in
that screenshot likely reflects localization written during game startup; the
new button still needs a fresh-launch check.
See the [implementation record](docs/implementation/2026-11-05-crisis-suggested-responses.md).
Source and xTiger checks pass against the unchanged baseline; live UI, button
guard, tooltip, AI confirmation and direct-scene routing checks remain pending. The chance-based
courses use the canonical scene's odds; AI scoring remains follow-up work.

**Rabbi and Religious Scholar - 2026-11-03:** Jewish rabbis absorb prior Religious
Scholar experience into their Rabbi tracks. Half goes to Machshavah, with one quarter
each to Parshanut and Talmudics (rounding remainder goes to Machshavah). Ordination
converts the trait on gain; the yearly character pulse reconciles existing saves
and other sources of overlap. The annual Scholar of the Faith event offers rabbis
a peer study scene and 10 Machshavah XP. Lay scholars retain vanilla progression.
Live verification is pending.
### The Nagid — 2026-10-30, Daniel's request — slices 1–5 built, not live-tested The Luna probe was blocked by unavailable CK3 process ownership.

**Rabbinic sermons - 2026-11-02, Daniel's request:** a Rabbi-trait Kehillah leader can
deliver a sermon every three years, choosing Greatness through scriptural teaching or
Stability through an appeal to neighbors' obligations. Parshanut mastery scales the
pillar reward; Piety and modest Parshanut XP accompany either choice. See the
[first-slice design and verification plan](docs/spec/2026-11-02-rabbinic-sermons.md).
Source and xTiger checks passed against the unchanged 15-error/101-warning baseline;
[live choice, tooltip, AI, and cooldown verification](docs/testing/2026-11-02-sermon-validation.md)
remains pending because the required Luna tester could not access CK3 process ownership.
This focused sermon loop precedes any crisis-specific
preaching or Machshavah tenet-influence mechanic.

**Rabbinics terminology - 2026-11-02, Daniel's request:** the English display name of the
Hashkafa track is now **Machshavah** throughout trait, library, study, yeshiva, and Sanhedrin
localization. Talmudics remains the other track name. The `hashkafa` script identifiers,
localization keys, and saved values deliberately remain stable for existing games; this is a
terminology change, not a change to the track's mechanics.
**2026-11-02 prose follow-up:** the three Rabbi track tooltips now name their subjects
directly and give concise gameplay uses. The former rhetorical claims about turning text
into life, decisions people must live with, and learning a rabbi does not dismiss are removed.

**Consolidated review snapshot - 2026-11-01, Daniel's request:** all current Codex/Claude work
is being collected into one feature PR against the latest remote master. The current executable
build has real attack races, Talmud-trial and decree situations, the native-derived crisis
window with situation actions, opening acknowledgment, aftermaths and catalyst feedback. The
earlier same-day proposal/native-window paragraphs below record intermediate stages; their
"not built", mirror-only, false-date and 0/1-track claims are superseded by the dated build and
live-test notes linked in [the consolidated verification record](docs/testing/2026-11-01-consolidated-review.md).
Latest master already contains the Nagid court audience and ruler interactions; this snapshot
preserves those changes, plus the remaining UI/editorial work. The multi-community crisis spec
remains a proposal. Earlier partial live passes do not verify the newest lifecycle, paging,
feedback and presentation changes; the combined PR remains a draft pending those checks.
### Community crises as situations — 2026-10-31, Daniel's request

The earlier [CK3 situation API research](docs/research/2026-10-30-crises-as-situations.md) records the engine evidence and proposed two-community identity, save/reload, participation, and UI probes. Later dated build and test entries below supersede its 2026-10-30 implementation status.

**2026-11-11 map pins (verified live):** the crisis, decree and trial situations moved to vanilla's
`natural_disasters` group, the only group the engine draws map pins for. The crisis pin was seen in
Rouen; the decree and trial pins are not yet seen. **Backlog (Daniel's wish):** move them to a group
of their own, since a "Natural Disaster" heading is awkward for them, once a game update or a found
technique lets a mod group show pins. A fallback is to rename the heading in loc, but that renames
it for real earthquakes too. Details: `docs/implementation/2026-11-11-crisis-neighbours.md`.

**Crisis notification and option clarity - 2026-11-03:** A short banner confirms the opening
only after acknowledgment. Catalyst and other crisis reports use the side feed, matching
vanilla Struggle catalyst placement. Completed preparations use their existing catalyst notice.
Disabled preparations identify the occupied task slot, prior use, or leader absence in plain text.
The opening toast now supplies a short description through the text-only message template,
replacing the raw DESCRIPTION_AND_EFFECT placeholder seen in play. Feed headlines now identify
what happened, with a single progress line and, for recurring reports, a short vignette. The
headline omits the county link because it opens the title. The flaming-fist alert resolves the
active Situation from the community title when clicked. Discrediting the agitator now reports
what happened on either outcome, supplying the description the feed expects.
The missing-child event now uses a setting-neutral search by default and a palace scene in the
vizier crisis, where the rumor draws on the hostility already shown in the poem arc.
Short toasts mark the transition from Agitation to Armed Host or Spared. Crises that begin
with an armed host use their opening toast. Live recheck pending.
**2026-11-04 toast wording:** Opening banners now name the cause of unrest or the
specific legal threat in one sentence. The Armed Host and Spared banners describe
the immediate danger or the pending ruling on the quarter's protection.
**2026-11-04 catalyst feed:** Attack-crisis point notices now use red for danger
tracks and green for safety tracks. Each names a cause or a brief sign of the
changing mood before the points line; broader mood catalysts draw from twelve
short scenes each. Recurring reports retain their existing scenes and use red.
The scenes illustrate the shift in public mood without claiming to be a second
mechanical event. Live color and layout verification pending.

**2026-11-04 Words on the Door follow-up:** The one-time random Agitation
development is now titled Threats on the Shutter. Its two options explain
the witnesses and the cost of a public complaint. The option tooltips show
the actual six-point Spared or Armed Host change; their situation catalyst
effects are hidden from the tooltip to suppress unrelated probability lines.
The underlying prestige/stress costs and point awards are unchanged. Live
tooltip and event rendering verification pending.

**2026-11-05 crisis notification titles:** Catalyst feed notifications now use
the Struggle-style headline “Kehillah Crisis: Catalyst Triggered.” Their body
begins with the specific catalyst name, followed by its narrative and point
change; recurring reports retain their event-specific narrative beneath the
same headline. They use the base-game hostility feed icon to distinguish them
from Struggle notices. Vanilla natural-disaster reports are side-feed messages
with a dedicated natural-disaster icon, rather than banners. Live rendering
verification pending. Catalyst messages now separate the catalyst label,
narrative, and progress line; outcome names appear in blue and added points in
green. Their tooltip repeats the notification body, following the vanilla
Struggle catalyst pattern; natural-disaster messages rely on their body alone.
**2026-11-05 event-caused catalyst feedback:** When a player chooses an event
option, its outcome tooltip is the sole feedback for the resulting catalyst;
the race helper no longer sends a second catalyst message. Monthly and
interval-based pressure reports retain their random narrative variants because
they summarize changes without one specific player action. This supersedes the
per-choice mood-scene behavior described in the 2026-11-04 catalyst-feed note.

**2026-11-05 crisis recovery:** Completed attack, decree, and Talmud-trial
situations now start a one-year cooldown before the shared crisis-intro gate
allows another crisis. Cancelled opening events do not start the timer. The
duration is centralized in `kehillah_crisis_post_end_cooldown_years`, and the
Community Safety incident-risk tooltip now explains the pause; see the
[implementation record](docs/implementation/2026-11-05-crisis-recovery-cooldown.md).
xTiger counts match the pre-change baseline; live playtest not run.

**Catalyst feedback and Granada prose - 2026-11-01, Daniel's request:** attack-crisis point
changes now send Struggle-style catalyst notices with the catalyst name, actual points, and
future track. Monthly agitation and approximately weekly host reports combine their existing
narrative with that feedback; they do not send a second numerical toast for the same recurring
award. The study-hall threat and Sanhaja mobilization scene are rewritten to make the danger
and remaining choices clear. [Implementation and limits](docs/implementation/2026-11-01-crisis-catalyst-notices.md);
[checks and pending live probe](docs/testing/2026-11-01-crisis-catalyst-notices.md).
This user-directed follow-up stays on the current worktree/branch. Points and thresholds are
unchanged; explicit phase-transition signals retain their existing notification behavior.

**Opening-event acknowledgment - 2026-11-01, Daniel's request:** implemented on the current
worktree/branch. Each crisis entry offers its narrative trigger event first; acknowledgment
starts the active situation (or the existing expulsion grace counter), then applies the chosen
response. This covers Granada, accusations, preaching/crusades, debts, Holy Week, sudden hosts,
a host's next community, Talmud trials, and badge/ghiyar/servants decrees. Pending introductions
reserve the community and pause preaching/marching. Persistent clickable alerts replace the
duplicate opening banners. Trial/decree details are copied unchanged from the opening.
See the [implementation and save rules](docs/implementation/2026-11-01-crisis-acknowledgment.md)
and [validation/runtime record](docs/testing/2026-11-01-crisis-acknowledgment.md).
Source contracts pass; runtime acknowledgment, first-response catalysts, saves and alert
navigation remain pending because the required Luna live check was unavailable. This direct
request stays on the current branch and supersedes the opening-banner behavior, not the active
crisis mechanics or the earlier situation test requirements.

**2026-11-01 proposal — the situation becomes the crisis mechanic.** At Daniel's request,
[Crisis situations as the mechanic](docs/spec/2026-11-01-crisis-situations-as-the-mechanic.md) proposes:
- the situation owns the clock, superseding the 2026-10-31 "mirror, never a timer" rule;
- real catalyst points, so the bars are the odds;
- Phase Effects, and actions as situation decisions;
- new families for the Talmud trial, the libel and the expulsion edict.

Not built. Slice 0, an engine spike, comes first. §9 lists four decisions for Daniel; until he answers, a slice builds on the recommendations.

**2026-11-01 proposal — crises that strike several communities.** At Daniel's request,
[Multi-community crises](docs/spec/2026-11-01-multi-community-crises.md) splits them into two shapes:
- **shared verdicts** (a realm decree, edict, trial of the books): one situation, one race, every community of the realm as members;
- **waves** (1096, 1298, 1348): linked single-community crises that push each other's races, with a light global coordinator.

One situation with a race per sub-region is rejected for now. Not built. §6 orders the slices, starting with a spike; §7 lists five decisions for Daniel.

**Native situation UI restored 2026-11-01; live reload pending.** The [dated spec](docs/spec/2026-10-31-community-crises-as-situations.md) and [native-UI revision](docs/spec/2026-11-01-native-crisis-situation-ui.md)
describe a non-unique, county-centered CK3 situation per active community crisis.
The community title remains authoritative for stage, epoch, odds and outcome.
The native window again shows participant groups, current/future phase tracks and catalysts. The existing stories drive transitions, violence, judgment and postscript events. Warning preparations remain accessible through an expandable block in Military Community Safety while a situation-specific native-window extension is designed. The [implementation note](docs/implementation/2026-10-31-crisis-situation-integration.md)
records the title/situation bridge, phase catalysts, cleanup and quarterly
reconciliation. xTiger remains at the 15-error baseline. A two-community
identity/save probe, transition/event reconciliation, and native UI review are still required; see the [test plan](docs/testing/2026-10-31-crisis-situation-live-test.md). Daniel's screenshots confirm a Warning situation before violence and show that the compact custom window omitted useful native affordances. The restored native view has not yet been seen after a reload; its false phase date and 0/1 transition tracks remain presentation issues to resolve with the action extension.
This direct request was taken ahead of the older queue.

**Military navigation revision (2026-10-31):** Daniel's live screenshots showed
two stacked tab rows on the Armies page. The Kehillah view now uses one row for
Community Safety, Your Armies and Mercenaries, with a constant Military title.
The original army pages and non-Kehillah navigation are retained. Source and
xTiger checks passed. Daniel's warning-state screenshot confirms one tab row
and the constant title; tab clicks and the non-Kehillah view still need a check.

### The Nagid — 2026-10-30, Daniel's request — slices 1–5 built, not live-tested

[Spec](docs/spec/2026-10-30-the-nagid.md), revised the same day with Daniel's second-round
decisions. The pieces:
- **Status of the Jews:** the Settlement law is renamed; its rungs become Banned / Restricted /
  Tolerated / Favored.
- **Favored:** always "beyond the teaching", with a cost scaled by the rite's Teaching on the Jews.
  It unlocks an Invite Jewish Settlers decision.
- **Culture:** an outlook line for African Tolerance and the other tolerance traditions.
- **The seat of the realm's Jews:** the capital's community, with tier-scaled pillars and more danger.
- **The office:** founded only at Favored, by a Protector, when the seat is Flourishing. It is held
  by the seat's leader and confirmed for a fee. It survives cold rulers down to Tolerated.
- **The Exilarch:** the same office with the caliph as host.

**Build order is the spec's §15.** Slice 0, the engine spike, **ran 2026-10-30** in Daniel's open
game through xTiger ([log](docs/testing/2026-10-30-nagid-engine-spike.md)). **A real seat is
impossible.** The engine refuses `assign_councillor_type`, `appoint_court_position` and
`designate_diarch` unless the host is the character's liege. Two routes remain:
- **Route B:** service in name, a skill-scaled host modifier;
- **Route C:** a delegate from the community serving as the host's courtier.

**Daniel chose Route B on 2026-10-30.** Progress is recorded in the
[build note](docs/implementation/2026-10-30-nagid-build.md):
- **Slice 1** (Status of the Jews, Invite Jewish Settlers): built and xTiger-checked, not
  live-tested.
- **Slice 2** (the culture outlook line, the cost of Favored beyond the teaching): built and
  xTiger-checked, not live-tested.
- **Slice 3** (the seat of the realm's Jews: capital pillars, danger, demands): built and
  xTiger-checked, not live-tested.
- **Slice 4** (the office): founding, petition, confirmation for a fee, abolition, the yearly and
  quarterly upkeep, the Nagid's benefits, office names, the 1066 and 1178 seeds (Joseph of
  Granada), and debug probes `kehillah_nagid_debug.1`–`.6`. Built and xTiger-checked, not
  live-tested.
- **Slice 5** (the Route B service, 2026-10-31): the ruler names the Nagid Vizier (Dhimma only),
  Treasurer, Physician or Envoy, or no service. He carries a modifier in four tiers by the Nagid's
  matching skill; the AI picks by rule. Probes `kehillah_nagid_debug.7`–`.8`. Built and
  xTiger-checked, not live-tested.
- **Making the office visible** (2026-11-01, after Daniel saw slice 5's notices live: "I don't want
  this to just be a practically invisible modifier"): the Nagid's rank ("Nagid Joseph"), a court
  relation (the ruler sees the Nagid as his "Vizier", the Nagid sees a "Patron"), a line for the
  Nagid under the ruler in the realm view (an empty frame opens the founding or asking decision),
  and a seat badge and office news there. Built and xTiger-checked, not live-tested.
- **The audience and the ruler's interactions** (2026-11-01, from [the court-flow addendum](docs/spec/2026-11-01-nagid-court-flow-and-tax-office.md)
  §3.1–3.2, Daniel: "let's go through with 2 and 3"):
  - confirming the Nagid and naming his post are one audience event;
  - a player ruler changes his post (yearly) or dismisses him through interactions on his
    portrait, which replace the Assign decision;
  - a dismissal leaves the office vacant for three years before the next audience.

  Built and xTiger-checked, not live-tested. The addendum's tax office (§5) is set aside, and its
  duplicate-family cleanup (§4) is in the backlog.
- **Daniel plans to live-test slices 1–5 on Sunday 2026-11-01.** The build note lists the checks.
  **Next:** slice 6, envy, clergy pressure and the fall.

### Intrigue crisis view layout repair - 2026-10-30, Daniel's request

Applied the reviewed crisis-view layout fixes to the main worktree: Community
Safety now uses a vertical layout and replaces the scrollbox content placeholder,
so the tracker is inside the scrolling area. Shorter Safety and Hooks & Secrets
labels fit the four-tab header; the Safety icon follows its selected state.
Removed an accidental duplicate content override from the review copy before
transfer. Existing crisis mechanics and unrelated working edits are preserved.
Source structure checked against CK3's shared scrollbox; live visual verification
remains pending.


### Fixed adult personality completion - 2026-10-29, Daniel's request

**Built; source and xTiger checked.** Completed the 98 adult history definitions
that disabled random traits while specifying fewer than three personality traits,
adding 259 compatible traits. Existing traits, dates, family links and unrelated
working edits are preserved. Eleven children and the intentional game-generated
bookmark/world/author profiles remain unchanged. Three is the normal adult target,
not an engine requirement. Added characterization is editorial, with a full
[record and table](docs/implementation/2026-10-29-personality-trait-completion.md).
xTiger has no new reports against the 15-error baseline. History changes need a
new campaign; no live pass was performed for this static roster change.

**Granada opening rewrite - 2026-11-02:** The court scene shows a Sanhaja chief challenging Yosef’s
authority. The shorter poem scene introduces Abu Ishaq as a scholar of Islamic law, and the Almería
report shows the guards connecting a separate rumor to his verses. The first two scenes define Sanhaja
with a glossary tooltip. Dialogue and circulation details are dramatized. Live layout check pending.

**Granada bookmark - 2026-11-03:** The 1066 character blurb introduces Joseph through his duties at court and in the Jewish community, then presents the choices available in the crisis.

**Abu Ishaq's lineage - 2026-11-03:** New campaigns assign him to vanilla's Tujibid dynasty
on the strength of his documented Banu Tujib affiliation. His precise branch is unknown.
See the [biographical entry](https://islamansiklopedisi.org.tr/ebu-ishak-el-ilbiri).

### Granada's opening and Abu Ishaq's poem - 2026-10-29, Daniel's request

**Built; source and xTiger checked; live verification UNRUN.** A new first-week
scene establishes Yoseph's vizierate, Nagid role, Samuel's patronage and the
Sanhaja ruling establishment. In the revised day-30 scene, a clerk brings a
circulating copy of Abu Ishaq's invective. Two translated historical couplets
explicitly call for Yoseph's slaughter and the killing of his people; an ellipsis
marks the omitted lines. This supersedes the fictional private letter. Abu Ishaq
remains a staged courtier, but the poem's delivery no longer requires him alive
or at court. The existing four response choices and balance are preserved. References to
al-Mariyyah follow its localized title name, and the prose no longer assumes its
lord is an independent foreign ruler; vanilla makes him Badis's vassal in 1066.
Court, family, aftermath, Sephardi news and bookmark prose provide context and
consistent outcomes. The proposed realm Nagid institution remains separate.
Main-worktree xTiger has no new reports against its 15-error baseline; the earlier
isolated baseline was 8 errors. A Luna live attempt stopped when process ownership
inspection was denied; poem rendering and runtime checks remain pending.
See the [implementation note](docs/implementation/2026-10-29-granada-chain-rewrite.md)
and [test record](docs/testing/2026-10-29-granada-chain-rewrite-live-test.md).
This direct request takes priority over the older live-test queue below.

### English conquest invitation revision — 2026-10-29, Daniel's request

The Norman Conquest now opens a one-time decision for England's new ruler. William's AI is strongly weighted to choose it. The decision passes the Encouraged Jewish Settlement law, which sends the existing 20-year invitation with a special English letter. Ordinary settlers get a year to answer; a hidden review then fills a shortfall to three English communities in vacant named sites, retaining the player-adventurer London offer. Source review and xTiger pass against the unchanged 15-error baseline. An [isolated live check](docs/testing/2026-10-29-english-conquest-invitation-live-test.md) passed the decision, law invitation, ruler event and scripted London/York/Lincoln shortfall without new feature errors. The community-side letter rendering, natural one-year timer, player-adventurer path and AI pick rate remain pending. The wider recently-conquered, low-control realm rule is a separate design unit. See the [dated revision](docs/spec/2026-10-29-conquest-invitation-revision.md).
### Curated arms for newly founded Kehillot — 2026-10-29, Daniel's request

Runtime communities now roll one coat of arms from a curated eight-charge pool,
with two high-contrast color layouts. Adventurer, settlers and Norman founding
paths share the same one-time generation effect. Authored communities retain their
fixed arms. xTiger reports no new errors against the 15-error baseline. A launch
check was attempted through xTiger but did not complete while another CK3 process
was running; a live founding, save/reload and visual check remain pending. See
[the implementation note](docs/implementation/2026-10-29-community-arms-pool.md).

### Charter as a letter from the ruler — 2026-10-29, Daniel's request

`kehillah_settlement_conditions.0004` ("A Charter Is Sealed" / "The Charter Renewed") is now a
`letter_event` sent by the host ruler instead of a two-portrait scene. The ruler's outlook band
(`kehillah_outlook_band_value`, frozen when the event fires) sets the voice: salutation, a
paragraph in the ruler's voice, a closing sanction and the button text. Each band has Christian and
Muslim wording. The letter states why it was written (new charter, renewal for a new leader, or a
new ruler) and keeps the cached charter terms as its clauses. A footer outside the letter names the
outlook the voice came from, and for a new ruler it keeps the posture reading. The voice is flavour
only: the terms still come from realm policy. This replaces the three random renewal scenes from
2026-10-15, which were told from the community's side and don't fit the ruler's voice.
xTiger-clean (16-error baseline, none in the touched files). **Not yet live-checked** that the
letter window renders the opening, sender and full text.

### Community inspector on the Jewish Communities map — 2026-10-25, Daniel's request

The holding/county view now has a Kehillah inspector when any holding in a community’s county is selected, plus a vacant-site assessment in the Jewish Communities map mode. Daniel’s 2026-10-28 Granada review produced a community-first heading, corrected background bounds, 28-pixel side gutters, a lower card, separated holding/map controls, a unified three-column footer with annual risk, a host-character link and the Quarter action. Standing is removed from the card; its subtitle now selects one of 125 pillar combinations (Daniel’s definitive 125-cell matrix), and it shows the existing annual incident-risk percentage. Pillar text and metallic rims use the approved emerald/gold/slate palette; fills independently progress from red to green by tier using CK3’s native progress textures. Exact scores remain on hover. The vacant card now shares the same frame and gutters, with a place heading, compact settlement status, four aligned site-fact rows, conditional recorded history and a host-character link; detailed founding blockers are on hover. Source/exhaustive description checks and xTiger pass against the unchanged 15-error baseline; Daniel approved the active card’s appearance; the latest interactions and redesigned vacant-site card still need dedicated live checks. See [the implementation note](docs/implementation/2026-10-25-community-map-inspector.md), [palette](docs/spec/2026-10-28-community-ui-palette.md), and [test record](docs/testing/2026-10-28-granada-card-layout-check.md). This direct request was taken ahead of the older live-test TODOs below.

### Realm view: Jewish communities in a realm — 2026-10-28, Daniel's request

**Built, source and xTiger checked; live UI verification pending.** A menorah chip in the
character window opens "Jewish Communities in [realm]" for a ruler with communities or a Kehillah
leader. The view shows settlement policy, the faith's teaching, the ruler's outlook, the greatest
danger, community rows ordered by danger, and a 10-year news feed. A vassal sees communities in
their own lands and can open the full realm view. The top liege's primary title holds the 15-slot
news ring buffer; existing negative-incident hooks feed it. Later layout passes made the header
tiles and Charter/Quarter actions clickable, fixed the window background and news-panel height,
and added descriptors and a named regent. The realm view carries a CK3 1.20 character-window
override. See [the build record and remaining live checks](docs/spec/2026-10-28-realm-jewish-communities-view.md#10-implementation-record).

### Jewish Settlement Policy as a realm law — 2026-10-28, Daniel's request

**Built, source and xTiger checked; live verification pending.** The four policy rungs now live in
the realm-law group: Encouraged, Allowed, Discouraged and Banned. The old raise/lower decisions
are removed. A ruler sees the law and its costs and blockers in the ordinary laws tab; existing
charter and settlement consequences still read the policy. Later corrections fixed the
Encouraged piety cost and the policy map's display. See [the law specification and test
plan](docs/spec/2026-10-28-jewish-settlement-law.md).

### Jewish map ledger controls — 2026-10-25, Daniel's request

The Jewish Communities ledger now has a minimize control with a compact
restorable header. Closing the ledger leaves its map mode selected, and the
selected map button reopens it. A one-time reactive tip points Jewish player
characters with a populated community roster to that map. This user-directed
UI pass sits alongside the inspector work above. The source changes pass
xTiger against the pre-change baseline (0 fatal, 15 existing errors);
live UI verification is pending. See the dated [Faith map navigation
addendum](docs/spec/2026-10-13-faith-map-navigation-and-nusach.md#ledger-controls-and-jewish-character-tip--2026-10-25)
and the [attempt log](docs/testing/2026-10-25-jewish-map-ledger-live-test.md).

### V51 Bookmark rosters for 867, 1066 and 1178 — 2026-10-21, Daniel's request

**Built 2026-10-22; `ck3-tiger` clean; NOT live-tested.** Three Kehillah bookmarks:
- **1066** (five cards): Worms, Troyes, Granada, the Rif in Fez, and David ben Hezekiah as an adventurer.
- **867** "Age of the Geonim": Amram Gaon, Moshe ben Asher, Shefatiah of Oria, a Kalonymide of Lucca,
  Kairouan, and Eldad ha-Dani as an adventurer.
- **1178** "The Paths of Torah": Maimonides, Samuel ben Eli, the Ri, Judah he-Hasid, the Raavad of
  Posquières, and Joseph ibn Shoshan of Toledo.

New seats: Fez, Oria, Lucca, Tiberias, Posquières, plus two adventurer companies. Karaite and
Radhanite cards are recorded for later. The choices made while building, and the first-boot
checklist, are in [V51](docs/spec/v51-bookmark-rosters.md) section 0. **Next:** boot each bookmark,
press Play on a community card and an adventurer card, and calibrate portrait positions.

### Community rite and realm Jewish-policy map modes — 2026-10-23, Daniel's request

Two additional views are built beside the existing community map: **Community Rites** colours each
Kehillah's occupied barony by its leader's current rite, and **Jewish Settlement Policy** colours
each realm by its top liege's current policy. Source review, `git diff --check` and xTiger completed
without new errors in the changed files. The live UI check is pending: a separate CK3 process was
already running, so it was left untouched. See the [map-mode design note](docs/spec/2026-10-23-community-rite-and-realm-policy-maps.md).

**2026-10-29, Daniel's request:** all three Jewish map modes are now fixed buttons in a Jewish
group beside the vanilla Faith strip. They no longer appear only after the community button is
clicked, and they no longer shift around. Their names show under the banner's "Showing:". The mod
now carries a fenced copy of `gui/shared/mapmodes.gui` for this. The rites map gained a hover, and
the policy hover and both button tooltips were rewritten. xTiger-checked; live visual check
pending. See the [map-mode strip note](docs/implementation/2026-10-29-map-mode-strip.md).

### Ben David dynasty presentation — 2026-10-22, Daniel's historical-family request

**Implemented; source and xTiger checked; live UI verification pending.** The
Baghdad exilarch's dynasty now displays as Ben David, with symbolic lion arms
and a Genesis 49:10 motto. The arms are an artistic gameplay choice rather
than attested eleventh-century heraldry. See the [dated implementation note](docs/implementation/2026-10-22-ben-david-dynasty-presentation.md).

### Historical family roster research spike — 2026-10-22, Daniel's request

**Status: research complete; implementation on a stacked feature branch, live test pending.** The [dated spike](docs/research/2026-10-22-historical-character-roster-spike.md), [CSV tracker](docs/data/historical-character-tracker.csv), and [implementation note](docs/implementation/2026-10-23-historical-families-and-seeding.md) cover 110 tracked people, including 99 new history entries. Rashi has a young widower household with three daughters; Bodo lives in 867 Zaragoza; Sousse remains within Mahdia. Named families occupy appropriate 1066 courts before vacant seats receive random households. The former adult-child fallback is removed, and generated children have age-safe bounds. Source and xTiger checks passed; an isolated live-game check remains necessary. This user-directed work does not mark V50's pending live checks as passed.

### Hostile Christian rite names — 2026-10-22, Daniel's request

New Exclusion rites founded by mob preachers or popular rising leaders draw from
Agobardism, Amulonianism, Sisebutianism and Chrysostomianism according to the
founder's region. An existing suitable rite in the same faith remains the first
choice. Each historical label is used once per game. The decision and the
English-candidate limit are recorded in [the implementation note](docs/implementation/2026-10-22-hostile-christian-rite-names.md).
Source and xTiger checks found no new changed-file errors. An [isolated boot](docs/testing/2026-10-22-hostile-christian-rite-name-check.md)
reached the main menu, but the input fallback could not enter a campaign; rite
behavior and display remain pending.
This Daniel-directed naming unit does not close the older items below.

### V50 Community founding and place memory — 2026-10-23, Daniel's request

[V50](docs/spec/v50-community-founding-and-place-memory.md) records the source and architecture audit. The [first implementation slice](docs/implementation/2026-10-23-community-history-first-slice.md) now has a county-owned original year, last loss/refounding, optional founder/origin, and portable Domain/map summary. Source and xTiger checks pass against the existing baseline. The 1066 Domain year and 867 Kairouan date gate passed live checks; the age suffix and dynamic founding cycle still await Daniel-approved live tests. An unlimited chronological list, save migration, and historically sourced named-founder authoring remain future units. This user-directed work was taken ahead of the older live-test queue below; it does not close or reorder it.

### Pogrom warning and neighbouring news — 2026-10-21, Daniel's playthrough review

Built on a feature branch, **partly live-tested**: the [dated addendum](docs/spec/2026-10-21-pogrom-warning-and-news.md) records a 90–180 day warning, use of the elders' hub before local accusation mobs form, minimum post-declaration mustering, attack and outcome news, a dissolution notice, and hostile-rite reuse within the attacker’s faith (superseding fixed mob rites). This user-directed review takes priority over the standing TODO order. Source and xTiger checks found no changed-file findings. An [isolated boot](docs/testing/2026-10-21-pogrom-warning-live-test.md) loaded the mob events, and a subsequent scripted live check verified hostile-rite creation, same-faith reuse, and Shia isolation. Warning timing, rite UI display, siege timing, and notification rendering still require live verification.

### V49 Yeshiva Visit from the Library — 2026-10-20, Daniel's request

**Built; live-tested 2026-10-21 through the xTiger MCP server**
([log](docs/testing/2026-10-21-v49-yeshiva-visit-live-test.md)). The flow passed end to end. A
tooltip error flood and two presentation issues found in that test are fixed and re-tested in game
the same day. Not yet clicked in game: the "Plan a Yeshiva Visit" decision and the browse path. A book's page in the Library lists every
other community holding it. **Travel to study** opens the Yeshiva Visit planner with that
community as the only destination. A new **Plan a Yeshiva Visit** decision suggests books by
event, through the same plan. On arrival the traveller can take up the planned book directly. If
home lacks the work, they can copy it themselves (cheap, a long stay) or hire the host's scribes
(dearer, needs their Sofer's Workshop) and bring it back as a title-owned V48 acquisition that
survives succession. Design, assumptions and the live-test gate are in
[V49](docs/spec/v49-yeshiva-visit-from-the-library.md). The probe is `event kehillah_sefer_debug.6`.

### 1066 start screen — 2026-10-20, Daniel's request

**Status: built; source-checked, not yet seen in-game (textures need a CK3 restart).** The 1066
bookmark now offers three characters: Rashi (Troyes), Isaac ha-Levi (Worms) and Joseph ibn
Naghrilla, the Nagid of Granada. Joseph replaces Yosef ben Menahem, whose character and Norman
start are unchanged but who has no card on this screen. The bookmark is retitled "The Kehillot of
1066". Art is generated by scripts/render_bookmark_art.py from the game's heightmap and river
map (map, per-character highlight, two start-screen buttons). Portraits are copies of vanilla DNA in
period dress, not likenesses; no contemporary image of any of the three exists. To check on the next
boot: portrait position values (calibrated from one screenshot), highlight alignment, button art.

### V48 world Kehillot, founded legacy, and pillar readability — 2026-10-20, Daniel's request

**Built and `ck3-tiger` checked; live verification deferred by Daniel on 2026-10-20.** The held-title registry now supports distinct 867, 1066,
and 1178 community snapshots (14 / 32 / 27 starts), while 1066 remains the primary scenario.
Historical and runtime-founded communities record a visible founded year; institutional age adds
a capped Greatness baseline contribution. The ledger and Standing tooltip show the date, pillar
tooltips aggregate building effects and group durable/current/leadership/outlook terms, and timed
effects show their expiry dates. Judah haNasi and Ravina II now carry history-only Nasi/Gaon office
links. Design, roster, sources, editorial limits, and the required three-bookmark live test are in
[V48](docs/spec/v48-world-kehillot-founded-legacy-and-pillar-ui.md).

### Rouen and Orléans Kehillot — 2026-10-19, Daniel's request

Both northern French communities now exist as titular Kehillot at the 1066 start, with title
history, startup/registry wiring and representative lowborn leaders. Orléans begins under the
rabbinic scholar Yitzhak; Rouen begins under the lay parnas Yaakov and remains explicitly separate
from Yosef of Rodom's existing adventurer company. Historical basis, editorial limits and the
future console probe are recorded in [the implementation note](docs/implementation/2026-10-19-rouen-orleans-kehillot.md).
Per Daniel's instruction, this unit receives source review and `ck3-tiger` only, with no live boot.
### Auxerre Kehillah — 2026-10-18, Daniel's request

Auxerre is added as a 1066 Western Ashkenaz community in response to the documented correspondence between Rashi and the sages of Auxerre. The start uses the vanilla `c_auxerre` host geography and an explicitly representative rabbinic leader because the evidence establishes an eleventh-century scholarly community but does not securely identify its 1066 officeholder. Implementation and sources are recorded in [the Auxerre implementation note](docs/implementation/2026-10-18-auxerre-kehillah.md). This user-directed unit was taken alongside the V42/V41 queue and does not close those items.

### Historical Jewish leadership roster — 2026-10-18, Daniel's implementation seed

The researched Davidic/exilarchal, Sura, Pumbedita, Sanhedrin/patriarchal and Palestinian-Gaonate roster is now integrated as a staged, CK3-shaped source map with allocated IDs, proposed localized names, and institutional title-history assignments. The map reuses Saadia Gaon, Ravina II, Judah haNasi and the live 1066 Elijah ben Solomon; Hezekiah I/Gaon and Mar Zutra III each have one ID across their overlapping office lists; Pahda remains outside the Davidic dynasty. Every staged character is assigned to a relevant office sequence or explicitly marked as genealogy rather than title history. A fresh boot proved that undated records cannot live quietly in `history/characters` (one engine error per missing birth), so the 244 undated figures and proposed title histories remain under `docs/data` until defensible lifespans are sourced. Office years were not converted into invented lifespans, and the historical offices are not conflated with the current Baghdad, Sura, or Jerusalem community titles. No live title history or 1066 holder changed. See [the roster data note](docs/spec/historical-jewish-leadership-roster.md). This user-directed history-data seed was taken alongside the V42/V41 queue and does not close those items.

### V46 The Sanhedrin — 2026-10-19, Daniel's request

Spec: [v46](docs/spec/v46-the-sanhedrin.md).

**Built:**
- **The Sanhedrin** is a restorable Rabbinic head-of-faith title (`d_kehillah_sanhedrin`). It does
  not exist at any start.
- **Restoring it** is a major decision that needs mastery of all three Rabbi tracks, the top
  piety level, and enough rabbi-led communities.
- **The College:** members hold cardinal-style seats, which are clerical elector titles given to
  rabbis who lead communities. A title law makes them elect the next Nasi.
- **One vanilla override:** PAM's elector-title strip, which would otherwise destroy the seats.
- **Intents:** the Sanhedrin intent is now shown to everyone and selectable only by the Nasi; the
  Synod intent is unselectable for the Nasi.

**Status correction, 2026-10-19: live-tested.** After eight live cycles, the shipped build
(73ce2de) passes:
- restoring the Sanhedrin gives no Game Over;
- the Nasi keeps the Kehillah government, Quarter and buildings;
- seats survive 1 January;
- on the Nasi's death, play continues as the Worms successor, and the members elect Rashi of
  Troyes.

**The engine rule found.** CK3 forces a **landless** head of faith onto vanilla theocracy and
refuses the Kehillah government. So:
- a community-rabbi Nasi is **not** an engine head of faith;
- a landed Nasi (a king) is a temporal head of faith, an untested path.

Ruled out:
- the faith-level `theocracy_government_type`, which the engine ignores;
- the religion-level setting, which would also reach Karaite, Samaritan and other heads;
- the Nasi government (`kehillah_nasi_government`), kept but disabled;
- temple baronies for Kehillah leaders.

Full record: [the live test log](docs/testing/2026-10-19-synod-sanhedrin-live-test-log.md).
Spec v46 §9-10.

### V47 Heads of rite, the Gaon and the seat of the Sanhedrin — 2026-10-19, design agreed

Spec: [v47](docs/spec/v47-gaon-and-the-seat-of-the-sanhedrin.md).
- **Agreed:**
  - no heads of rite in 1066;
  - merit-based lifetime heads of rite at any time (Rabbenu for Ashkenaz, Gaon for Rabbinism);
  - "Establish the Office of the Gaon" for a merit head who leads Sura;
  - Baghdad as the Exilarchate (strong Ben David preference);
  - the Sanhedrin only in the Land of Israel, on a landed seat with a College election.
- **Live-proven building blocks:** a Kehillah head of rite through `head_of_rite`; a landed Nasi
  as head of faith. The spike code is in `docs/spikes/2026-10-19-landed-nasi-and-gaonate.patch`.
- **Phase A BUILT and live-tested, 2026-10-19 (8fd8737, 57fe3d8).**
  - Heads of rite come from the **Recognition of the Sages** doctrine (Rabbinic faith and Minhag
    Ashkenaz). A yearly acclamation event, "The Voice of the Generation", lets the most eminent
    qualifying rabbi accept the headship for life, or decline it. He is styled Rabbenu in
    Ashkenaz, Gaon otherwise.
  - The **Office of the Gaon** decision, for Sura or Baghdad, makes the headship inherited with
    the academy. A lay successor loses it.
  - Live PASS: the doctrine in the faith window; a player accepting (Rabbenu); an AI accepting
    (Gaon); the office passing through two rabbi successors; a lay lapse.
  - Fixed afterwards and not yet re-run: a lay heir kept the Gaon style.
- **Phase B BUILT, 2026-10-19 (f75070a, then restructured the same day in 487dd08 and a0538e7;
  see the v47 spec's "Phase B restructure" addendum).**
  - **Restore the Sanhedrin** is a decision shown to every Rabbinic ruler while no Sanhedrin sits,
    as a visible goal. Its requirements:
    - holding a county in the Land (the de jure Kingdom of Jerusalem);
    - all three rabbi tracks mastered;
    - top piety;
    - enough rabbi-led communities;
    - no head of faith.

    Kings, lords and community leaders can all take it. The seat is that county.
  - **Petition for Land in Eretz Yisrael** is a separate, rare decision and one way to get that
    county. A landless community leader in the Land asks his liege for his community's county,
    when the liege holds it directly and not as his capital. The odds follow the vanilla model
    (a Jewish liege, land to spare, a modest county, opinion). A player liege answers by event. A
    refusal bars asking again for 5 years.
  - **Kehillot may hold land** (Daniel). `require_landless` is removed from every community
    title, and the Nasi government is renamed to **`kehillah_landed_government`** ("Kehillah of
    the Land"), the government of any community leader who holds land. A grant switches the
    government first, because the engine refuses land to a leader on `kehillah_government`.
  - Earlier live-test findings fixed in this pass:
    - the election's self-opinion error flood;
    - a `min` on an unmodified `random_list` branch;
    - an overlong decision description.
- **Restructured Phase B live PASS, 2026-10-19 (a0538e7;
  docs/testing/2026-10-19-synod-sanhedrin-live-test-log.md).** The checks that passed:
  - Worms plays with its leader present;
  - a community leader granted his county in the Land moves to the landed government and keeps
    his Quarter;
  - the Sanhedrin can be restored on that county;
  - the election installs a community leader as Nasi, and his old community passes to its heir;
  - there is no error flood.
- **Still to check:**
  - the Petition for Land decision itself (its odds and the player-liege event 0006), since the
    test used the debug grant;
  - whether the Quarter's buildings survive a grant;
  - a king elected Nasi (v47 addendum, "Still open");
  - the Phase A lay-heir style fix.

### Open design: landed Jewish polities and other Jewish faiths (Daniel, 2026-10-19) — DANIEL-REVIEW

Raised while testing the Sanhedrin. These are design questions to settle with Daniel before any
build. Do not build them unattended.
1. **A landed Kehillah or Sanhedrin government.** The same community logic, but landed and a
   *vassal* of the host instead of an independent tributary. This would let a Nasi be a real head
   of faith, and would give Track B's landed Jewish realms a home. It needs:
   - a vassal-contract replacement for every host-charter mechanic (protection, dues,
     expulsion, settlement policy);
   - a decision on whether the Quarter survives as a domicile on a landed ruler;
   - adapting everything that reads the Kehillah government.

   The 2026-10-19 spike showed a Kehillah leader cannot simply be given a barony
   (`cannot_be_vassal_or_liege`). Independent baronies are not a CK3 concept.

   **Daniel's direction, 2026-10-19:** a fully empowered Sanhedrin needs a **county**, granted by
   the host. It should be very hard in the diaspora, through a demanding petition to one's
   liege, after the Roman grant of the Patriarchate at Tiberias and the caliphs' recognition of
   the Exilarch. That makes the Nasi a landed vassal, which the engine allows to be a head of
   faith (as the Caliph is). It would also introduce a **Sanhedrin government**:
   - landed, held as a vassal;
   - built from Kehillah components (council and officers, pillars, the Bet Din, appointment
     succession);
   - parts reusable for Jewish kingdoms that should not be plain feudal or nomadic.

   Open points:
   - Does the Nasi leave his Kehillah for the county (the Pope leaving his diocese), or does the
     community move with him?
   - Is there a landless "Sanhedrin in exile" stage before the land is granted? Today's build is
     effectively that stage.
   - What does the petition cost, and how does it depend on the host's faith and teaching?
   - Does the government need the theocracy mechanic?

   **First step before any build:** a one-cycle spike. Does a console-made landed Rabbinic
   count, holding the Sanhedrin as a spiritual head of faith, keep a non-theocratic government
   and stay playable?

   **Daniel's decisions, 2026-10-19 (same day):**
   - **The grant.**
     - It starts simple: the liege grants **the county your Kehillah is in**, if it is a
       **non-capital county in his own domain** and he is agreeable.
     - Later, a liege who is willing but whose county is ineligible may offer an **obscure
       county** instead.
     - Purchase, pledges and exchanges are not planned for now.
   - **Resistance.**
     - A liege with **less land** resists more.
     - A **more valuable** county is harder to obtain.
   - **The Nasi government *replaces* the Kehillah government for the Nasi.**
     - It is **landed** and **can be independent**.
     - It has **no pillars**.
     - It keeps the **domicile** and the **beit midrash**.
     - Under a **non-Jewish liege** it still suffers the dangers, expulsion and Jewish-policy
       effects that a Kehillah does.
   - **Order:**
     1. the spike;
     2. the simple domain-county grant plus the Nasi government;
     3. the Jewish-liege variant.
2. **Kehillot under a Jewish government.** Is a community under a Jewish ruler (Khazaria, a
   restored Israel) still a separate tributary body, part of the realm, or something between?
3. **Other Jewish faiths.**
   - **Today's systems are Rabbinic-specific:** beit midrash and yeshiva, semicha, the rabbi
     tracks, the Bet Din, the library.
   - **Karaites and Samaritans fit badly.** Karaites reject rabbinic authority; Samaritans are a
     separate tradition.
   - **Working assumption:** Kehillot stay Rabbinic (Rabbinism and Minhag Ashkenaz) for now.
     Karaite communities (their own sages, the Karaite nasi line in Egypt) and Samaritan ones
     would be separate institutions, designed later.

### V45 Rabbinic synods and Minhag Ashkenaz — 2026-10-18, Daniel's request

Spec: [v45](docs/spec/v45-rabbinic-synods-and-minhag-ashkenaz.md). It answers v25 §12 questions
6-8, with Daniel's three decisions:
- the synod founds Minhag Ashkenaz;
- the 1066 event renews Gershom's ordinances rather than issuing them;
- marriage is the only real doctrine a synod can change.

**Built:**
- **The `minhag_ashkenaz` rite** (`create = no`), seeded during 1066 setup so Ashkenazi
  characters and Kehillot begin play Ashkenazi.
- **Polygamy restored to the general Rabbinic rite** in starts after 1000. Vanilla's yearly event
  is suppressed so it can't undo this.
- **The automatic 1066 event was removed on 2026-10-19 at Daniel's request.** There is no
  conversion toast. Minhag Ashkenaz begins historically monogamous; the real Synod intent lets
  the assembled Kehillot renew and ratify Gershom's existing herem.
- **The synod tiers.** Revised 2026-10-19, per Daniel: no separate activity. The Sitting of the
  Bet Din has two gated host intents.
  - **Synod:** for the region's leading community. Every Kehillah leader is invited to debate
    and vote; its takkanot retain their defined regional or rite-level jurisdiction.
  - **Sanhedrin:** only for the head of the Sanhedrin, the seat being Jerusalem in 1066; its
    takkanot bind every community, and it alone may extend the herem to all Israel.
  - Revised 2026-10-19: a Synod hears two ordinary cases, then reserves its third phase for a
    rite-doctrine proposal and delegate vote. The doctrine ruling is presented before the
    docket's leave-taking. Ordinary Justice sittings retain all three cases (spec §10).
  - The Synod menu now contains only rite-doctrine proposals, modeled on vanilla's Ecumenical
    Council doctrine debate; community-level takkanot are no longer mixed into this intent.
- **The Second Wife case** now checks the host's rite and writes a ketubbah clause instead of
  editing the faith. It could not be drawn at all in a 1066 start before this.

**Original live pass:** the superseded event flow and the Synod/Sanhedrin mechanics passed on
2026-10-19; see `docs/testing/2026-10-19-synod-sanhedrin-live-test-log.md`.

**Revised-flow verification:** source and `ck3-tiger` checks are required, followed by a fresh
1066 boot confirming Minhag Ashkenaz exists at start, no day-30 event fires, all Kehillah leaders
are offered invitations, and the herem motion renews the existing Ashkenazi rule without changing
general Rabbinism.

**Follow-ups:**
- A lasting baseline term and breakdown line for each takkanah.
- Gameplay hooks for the community takkanot (spec §6).

### Jewish lineage traits — 2026-10-18, Daniel's request

Ben/Bat David is implemented as a paternal lineage trait modeled on Sayyid. Representative David of Baghdad starts with it, and Kehillah appointment scoring gives it a meaningful but non-dominating +15. The Kohen and Levite generated-character rates were corrected from accidental 0.05%/0.04% values to the intended 5%/4%; Elijah ha-Kohen now explicitly has the Kohen trait. Because CK3 name lists cannot condition a dynasty-name draw on a trait, HaLevi, Segal, Cohen and Cohen Tzedek were removed from random dynasty pools while authored matching families remain. Source/Tiger and live-probe status are recorded in [the implementation note](docs/implementation/2026-10-18-jewish-lineage-traits.md). This user-directed unit was taken alongside the V42/V41 queue and does not close those items.

### V42 The crisis as a place — 2026-10-14, Daniel's review of the mob preparation

Spec: [v42](docs/spec/v42-the-crisis-as-a-place.md).
- **The elders' hub** shows where things stand: secured, refused, on the road, and the harm if the
  host struck today.
- **At most four choices** an event, with "something else..." for more.
- **The leader goes, or sends a messenger** (in parallel).
- **Each person asked answers in a scene.**
- **Protective lords generally help.**
- **More warning time.**
- **Odds are shown the vanilla way:** percentages and skill-challenge duels, with no factor or
  number text.

**Status correction, 2026-10-15:** the V42 spec's dated 2026-10-14 addendum
records the navigation, messenger, answer scenes, Church letter, preacher duels
and own defence as live-tested, including fixes. The preceding "not yet
live-tested" claim here was stale. Slices 1-2 are covered by that report.
**Next:**
1. slice 3, vanilla-only odds across the V41 events (in small increments);
2. slice 4, cleanup of numbers in older text.

**Localization cleanup, 2026-10-18:** a user-directed pass completed the
older-text cleanup across Bet Din cases, council tasks, pillar notices, the
library and several event families. Player-facing prose no longer uses em
dashes or double hyphens. Static skill thresholds, tally formulas, band tables
and fixed-duration explanations were replaced with concise descriptions of
the actual tradeoffs; live script-value percentages remain where they tell the
player the current result rather than restating an implementation formula.
This was a localization-only pass. Source review and `ck3-tiger` completed
without a new fatal or error against the existing 1.19/1.20 baseline; no live
rendering pass was required for the shorter replacement text.

### V42 Sefer collection and scholarship — 2026-10-14, Daniel's request

**Named acquisition, 2026-10-20:** [V48](docs/spec/v48-sefarim-acquisition.md) replaces the Library's placeholder with a named-work acquisition catalog. Unreleased works are absent rather than shown locked. After choosing a known source, a community may buy a surplus manuscript, employ the source's Scriptorium or copy a borrowed exemplar locally; facilities gate methods rather than the catalog itself. A distant-network fallback remains when no source is known. Pending work is title-owned and survives succession. The player-facing random acquisition decision is retired while its AI route uses the same flow. The 1066 source/method UI and a clean active-profile error log are live-verified; the full purchase/external-copy/completion/succession matrix remains follow-up verification rather than a blocker for the first playable slice.

The first Books/Yeshiva panel split, clickable work descriptions, true mastery
checklist, and tier-aware starting-library seed are scripted in the Codex
worktree. **Fresh-boot seed verification passed** for Worms (tier 3, six
distinct works) and Mainz (tier 1, three distinct works). Window-relative
input later opened the Library and book detail; a primary-display check passed
the revised own-quarter panel, detail containment, and Books/Yeshiva tabs.
The standalone community-switch reset and personal mastery foldout still need
a recheck. The 2026-10-15 selected-book slice added a rabbi-only Learn Torah
starter for each held work, genre filters and badges, static Rabbinic tier
badges, attribution and representative game composition dates, and a recorded
living-master roster. A live click on Mekhilta opened its named study event and
spent 10 Piety. A fresh client showed localized metadata, a packed genre list,
and both empty and populated reader states; a portrait opens the character panel.
See the [selected-study live check](docs/testing/2026-10-15-sefer-selected-study-ui-check.md).
The corpus-card rework and its attached domicile tab are now live-verified in a fresh isolated 1.20.1 client. The repair fixed a full-width layout expansion, blocked clicks and tooltips from leaking to the quarter below, and replaced a dynamic corpus localization lookup that flooded the log after losing its `Title` context. The compact shelf, Jerusalem Talmud corpus, held-order list, Nezikin detail, progress count, and back navigation passed without a new `kehillah_lib` log entry. See the [corpus panel check](docs/testing/2026-10-15-sefer-corpus-panel-live-check.md).
The larger artifact inventory,
named acquisition, scholar demand, exceptional authorship, rewards, and canon
mechanics are staged in [V42](docs/spec/v42-sefarim-and-the-library.md).
Daniel's follow-up on composition dates, corpus/tractate grouping, and evolving
work standing is recorded in V42's dated addenda. The latest addendum adopts
exact in-game composition and circulation dates, optional historical author
links, and doctrine-based protected Torah/Tanakh and Rabbinic Bavli tiers.
Existing 933/1080/1140 acquisition gates are a partial chronology. The new
display catalog uses representative dates; a single authoritative acquisition
date table, broader historical author links, dynamic standing, and save-safe tractate
migration remain future work.
This user-directed slice was taken ahead of V41's soak and eastern-host tasks;
those remain open in their current order. The next V42 gate is the focused UI
check of those remaining states and natural-completion reader indexing before widening
the catalog or replacing title flags. See the [seed check](docs/testing/2026-10-14-sefer-seed-live-check.md)
and [primary UI check](docs/testing/2026-10-14-sefer-primary-ui-check.md).

### V41 The danger of violence, the incidents, the pogrom unfolding — 2026-10-14, Daniel's request

Spec: [v41](docs/spec/v41-danger-incidents-and-the-pogrom-unfolding.md).

**The plan:**
- **Character-driven checks,** and options unique to each leader.
- **The pogrom unfolds** in scenes, with the leader's own fate at stake. A leader baptized by force
  steps down; the player continues as the successor or as the convert. Forced converts take an
  anusim rite.
- **The crusade's preaching phase.**
- **A danger-of-violence score** (Greatness, incidents, hard times, the teaching, the lord): hard
  to reverse, possible to escape.
- **One incident director** with new incidents: host desecration, the Talmud trial, sumptuary
  laws, Holy Week humiliation, debt riots, uprisings.

**Division:** the director and the incident catalogue are Claude's; V40's Firebrand (Codex) drives
incidents through it.

**Status, 2026-10-14:**
- **Live-tested:** steps 1a, 1b, 2, 3 and 4a.
- **Built:** step 4b, the Talmud trial, the badge, Holy Week, the bonds, host desecration (an
  accusation variant), and risings that raise a mob.
- **Step 4b** passed its live test.
- **Two soak tests:** pogroms fell from 37 to 9 in 30 years after the balance fixes.
- **Refugees** are built and live-tested.
- **AI communities** now ask their lord to ride out.
- **Next:**
  1. a soak to see how often the lord's men save an AI community;
  2. a second eastern host.

### V40 Living crises and councils — 2026-10-13, Daniel's request

Spec: [v40](docs/spec/v40-living-crises-and-councils.md). Daniel wants crises to be character-driven
event chains with variety, not pop-ups fired by statistics.

**The plan:**
- **The Firebrand:** a named, recurring instigator whose acts escalate: preaching, then a
  disputation, an accusation and a mob.
- **Named allies.**
- **"Recent incidents" in a faith** (V38's pressure, made visible) call a **Council** (Christian) or
  a petition to the **Caliph** (Muslim). The communities lobby there, with pooled petitions. The
  outcome is a stricter teaching with a named decree, or protection reaffirmed.
- **What it replaces:** V38's silent yearly hardening. Vanilla's council needs the By God Alone
  DLC; this chain does not.

**Slices:**
1. The incidents counter.
2. The Council and the Caliph.
3. The Firebrand.
4. Allies.
5. Variants for the V36 events.

**Slice 1, 2026-10-14:** built and source/Tiger-checked; live verification pending.
Your Host now shows its faith's Recent incidents and Goodwill, retaining the existing
save variables and yearly fifth-decay. A completed pogrom adds 4 incidents to its county
faith. The silent annual teaching rolls are removed, including their softening mirror;
the Learned Exchange tooltip no longer promises annual softening. The existing DLC
council debate remains. The non-DLC Council/Caliph route is slice 2, not yet built;
no council threshold is advertised until it exists. See
[the implementation addendum](docs/implementation/kehillah-recent-incidents.md).
The existing running game did not register the new debug-event namespace; no counter
or tooltip assertion passed. It was left paused with its save untouched. First next
step is a fresh-boot slice-1 check, then slice 2 (Council/Caliph); see
[the actual test log](docs/testing/2026-10-14-recent-incidents-live-test-log.md).
No lower TODO item was selected for this run.

### V39 Pogroms and the popular crusade — 2026-10-13, Daniel's request

Spec: [v39](docs/spec/v39-pogroms-and-the-popular-crusade.md). It answers V22 feature 4 and closes
S11's open question: the popular bands are a mod-side peasant army.

**The plan:**
- **The Mob:** a general pogrom mechanic. A preacher's real army besieges communities one by one.
- **Its users:** the Popular Crusade, hooked on a Catholic Great Holy War, and Granada 1066.
- **The aftermath:** trauma, *Kiddush ha-Shem* and asceticism as tenets, forced converts' return,
  and refugees.

**Slices:** 0, the engine spike (eight questions, §10), then 1 the Mob, 2 the Crusade, 3 the
aftermath, and 4 Granada. **Status 2026-10-14: slices 0-5 built and live-tested** (details
and test results in the spec):
- **The Mob, against one community:**
  - the elders' hub, with visits that take travel time and show their odds;
  - the scripted march, the siege of the quarter, and the lord's men;
  - the pogrom outcome, the ransom, and pressure lines in the tooltips.
- **The Popular Crusade:**
  - a Catholic crusade call starts it, and it chains from town to town;
  - allies do not answer a call to arms on their own.
- **The aftermath:**
  - Kiddush ha-Shem, a new tenet, and personal tenets;
  - the Year of the Decrees and the Memorbuch;
  - the forced converts' return (petition or quiet return; the Bet Din's ruling).
- **Granada, 30 December 1066.**
- **Game rules:** popular crusades, and historical crises at game start.
- **Accusations** raise a real mob.

**Open:**
- refugees (via the exiles system);
- a second, eastern host;
- early answers during the months of preaching;
- the V36 rising, still abstract;
- a soak to tune how often and how hard.

V40 (councils, the Firebrand) is Codex's.

### Pillar band effects in tooltips — 2026-10-12, Daniel's request

Each Prosperity, Stability and Greatness breakdown now states the current level's applied
leader modifier. The next and previous bands are shown as hoverable labels with their ranges and
effects. **Verification complete, 2026-10-13:** the 09:30 retry finished Stability and Greatness
roster nesting at 750, Crisis/Legendary endpoint spot-checks, and rendered all three HUD bands
at exactly 150/400/700/950. This closes the remaining checks from the morning pass.
Action Lock requires a real middle-click; the input shim's `button="middle"` sends a right-click.
The final hidden probe confirmed all three Legendary leader modifiers at 950 without new runtime
script errors. Four roster score labels received the earlier live-checked layout fix; the five
other pre-existing row layout warnings remain. See [implementation note §18](docs/implementation/v1-kehillah-implementation.md),
[the morning test](docs/testing/2026-10-13-pillar-tooltip-live-playtest-log.md), and
[the retry log](docs/testing/2026-10-13-pillar-tooltip-retry-live-test-log.md) for coverage and
probe/ownership caveats. **This verification item is closed; the death-screen wording check is next.**

### Kehillah death-screen wording — 2026-10-12, Daniel's request

The vanilla death screen described Kehillah leaders and their appointed successors
as feudal rulers, speaking of thrones, vassals, peasants, armies, and dynastic
heirs. Selected epitaph and successor lines now use communal language for
characters marked as Kehillah leaders. The same vanilla lines remain intact for
other characters. This is a localization change only; succession and player
continuation are untouched. Source and `ck3-tiger` checks passed. Fresh-game
death-screen rendering and a feudal control case remain to be checked live.
On 2026-10-12, Daniel spotted the remaining short heir line, "ascends to the throne."
It now says the appointed Kehillah leader "takes office as the community's appointed
leader," while other successors retain vanilla's motion text. Source and targeted
`ck3-tiger` checks passed; live rendering remains open while CK3 is in use by
another agent.

### Dynasty succession warning and holiday modifier colors — 2026-10-12

Vanilla's "Primary Heir of the wrong Dynasty" warning is inaccurate for Kehillah rulers:
leadership passes by appointment, and a non-dynastic successor does not end the player's game.
The theocracy mechanic used to suppress the warning was removed because it made lay leaders
clergy. Both vanilla primary-heir dynasty alerts are now overridden to exempt the Kehillah
government flag while retaining their vanilla behavior for other governments. Source checked
against CK3 1.20.0.4; fresh-game UI confirmation remains open. The holiday modifier icons also
used the opposite positive/negative suffixes, which colored their names backwards in event
outcome previews. Their icon suffixes now match the effects.

Written 2026-09-07. Roughly priority order. Items 1-3 (the original correctness/verification work
this note referred to) are long since resolved and removed; numbering otherwise kept stable rather
than renumbered, since later items and other docs cross-reference these numbers by hand (e.g.
`kehillah_breakdown_custom_loc.txt`'s own header cites "ROADMAP item 4").

### Holiday event variety — 2026-10-12, Daniel's request

Five one-step events for Yom Kippur, Sukkot and Shavuot are scripted. Two use named Jewish courtiers; the others remain available without them. The Purim gift event now always has an affordable choice. Source checks passed; live rendering and seasonal delivery are pending. See [the implementation note](docs/implementation/jewish-holiday-variety.md).

**Holiday scenes by circumstance, 2026-12-27, Daniel's request:** the random holiday events are replaced by about thirty scenes, each drawn only when it is true of the player's year (a death, a wedding, a crisis, a lean year, exile, the road, the lord's attitude, a wrong done to someone); built by reading only, not linted or played. See [the implementation note](docs/implementation/2026-12-27-holiday-scenes-by-circumstance.md).

**Festival-observance refinement, 2026-10-13:** Daniel chose a Jewish flavor overlay for vanilla feasts instead of a separate Sukkot decision or new feast intent. The earlier three-choice decision prototype was removed. A source-checked hook modestly raises holiday-event frequency for Jewish rites with vanilla Ritual Celebrations. The original Feast proposal, calendar limits, and Kehillah hosting limits are recorded in [Mo'adim le-Simchah](docs/spec/jewish-festival-observance.md); the pilot implementation follows below. This user-requested tenet work ran in parallel with the higher-priority live-test TODOs above; it does not close them.

**Feast overlay pilot, 2026-10-13:** A generic vanilla Feast hosted by a Jewish character with Ritual Celebrations now receives one Jewish meal scene, minor Piety, and +5 opinion from attending close family. Recent Pesach, Sukkot, or Shavuot events select the matching meal text; otherwise it stays generic. Source checks passed; live event behavior is pending. The first implementation is recorded in [the feast overlay note](docs/implementation/jewish-festival-feast-overlay.md). Kehillah hosting and Stability rewards remain future work.

**Feast immersion audit, 2026-10-13:** The one-scene pilot does not yet make the whole vanilla activity read as Jewish. Vanilla food-name pickers still allow some non-kosher choices for Jewish hosts, and a Pesach-themed scene can be followed by ordinary bread text. See [the source audit](docs/iteration/2026-10-13-jewish-feast-immersion-audit.md) before extending Feast flavor or modifying food localization.

**Feast presentation pass, 2026-10-13:** Jewish generic Feast hosts now receive the scene without the tenet; Ritual Celebrations adds its Piety and family opinion. A household invitation and host ending frame the vanilla activity, and scoped English food wording avoids the clear non-kosher picker results found by the audit. Holiday theme flags are narrowed to 8/8/2 days, with Pesach bread phrasing guarded where identified. Source checks and an isolated boot passed; live gameplay remains pending. See [the presentation note](docs/implementation/jewish-festival-feast-presentation.md). The Kehillah government still cannot host vanilla Feasts.

**Talmud Torah tenet, 2026-10-13, Daniel's request:** A new Jewish tenet replaces Rabbinism's generic Pursuit of Knowledge slot. It grants modest Scholar lifestyle growth, opens the existing Learn Torah scheme to eligible lay readers, and adds Piety and Learning XP for mastering library works without relying on the Scholar or Rabbi trait. Source and `ck3-tiger` checks passed apart from the known 1.19-linter/1.20-game `rite` mismatch; live display and reward probes remain pending. See [the tenet spec](docs/spec/jewish-talmud-torah-tenet.md). This user-requested feature runs in parallel with the higher-priority live-test TODOs above; it does not close them.

**Talmud Torah Rabbi synergy, 2026-10-13, Daniel's follow-up:** Successful library study adds modest Rabbi track XP for actual trait holders, and the tenet lowers the work-mastery Learning floor from 10 to the existing semicha-entry floor of 8. The two-work/two-field curriculum and study-hall requirement remain. An isolated CK3 boot passed after correcting a pre-existing Learn Torah description-key error; gameplay probes remain pending. See [the dated addendum](docs/spec/jewish-talmud-torah-tenet.md#rabbi-and-semicha-synergy--2026-10-13-addendum) and [test log](docs/testing/2026-10-13-talmud-torah-tenet-check.md).

**2026-10-15 tenet presentation correction:** A live faith tooltip showed the Talmud Torah mastery rules but exposed the wrong passive modifier: Religious Scholar trait XP rather than Learning lifestyle XP. The script now uses the vanilla Learning-lifestyle modifier key, and a fresh live tooltip confirmed the correction. Ritual Celebrations retains its shared vanilla ID and effects, with a Jewish-specific Mo'adim le-Simchah subtitle, description, and existing holiday/feast hooks; a Samaritan live tooltip confirmed the name and text. Halakha retains its shared vanilla ID and existing Jewish tooltip subtitle. CK3's faith cards use generic base names; changing those labels would require a substantial vanilla GUI fork. See [the Talmud Torah correction](docs/spec/jewish-talmud-torah-tenet.md#live-tooltip-correction--2026-10-15-addendum) and [the festival addendum](docs/spec/jewish-festival-observance.md#named-jewish-tenet--2026-10-15-addendum). This user-requested correction runs alongside V42 and does not close earlier TODOs.

**Ba'alei ha-Miqra and study fulfillment, 2026-10-13, Daniel's follow-up:** The separate branch now gives Karaism a scriptural-authority tenet in Literalism's slot and a continuing Examine Scripture course that progresses Religious Scholar instead of Rabbi. Rabbinic book mastery and successful Karaite scripture courses now grant small Spiritual Fulfillment gains for playable readers. Faith-level starting statuses prohibit the opposing authority tenet in Rabbinism and Karaism while leaving generic Torah study available. Source review and `ck3-tiger` checks passed with known 1.19/1.20 syntax-model mismatches. **2026-10-13 evening correction:** a separate CK3 instance mounted this worktree and reached the main menu on the extended virtual display; live gameplay and status display remain pending. See [the new addendum](docs/spec/jewish-baalei-hamiqra-tenet.md) and [source/boot log](docs/testing/2026-10-13-baalei-hamiqra-source-check.md). This user-requested pass continues in parallel with the older live-test TODOs above.

**2026-10-14 live correction for the separate branch:** A fresh Worms game on the virtual display confirmed Talmud Torah on Rabbinism, reader eligibility and the lower mastery floor. A forced Mishnah course reached first mastery and appeared in the library. The same game confirmed that Rabbinism prohibits Ba'alei ha-Miqra and Karaism prohibits Rabbinic Halakha. The Karaite course, precise Piety/Rabbi XP/Spiritual Fulfillment deltas, and feast presentation remain open. The community map now sits in the Faith-family button row; its roster, region paint, barony highlights, locate action, and both map hover branches were checked live. See [the live log](docs/testing/2026-10-14-faith-map-navigation-live-test.md) and [the map addendum](docs/spec/2026-10-13-faith-map-navigation-and-nusach.md). This map request was handled ahead of the older TODOs at Daniel's direction.

**2026-10-14 map visibility pass, Daniel's follow-up:** The separate branch has brighter, more distinguishable customary-region colours and matching colour swatches in the community roster. Live Worms testing confirmed the Rhineland tint, host-barony highlights, swatches, and “Customary region” hover wording. An attempted province GUI pin rendered in Details mode but not in the custom map at the tested paper-map zooms; its vanilla GUI override was removed. A proven dynamic on-map pin and actual community Nusach remain open. See [the visibility log](docs/testing/2026-10-14-map-visibility-live-test.md). This user-requested map pass also ran ahead of the older live-test TODOs.

**2026-10-14 Domain overview, Daniel's follow-up:** A Kehillah-only summary now sits below the Jewish Quarter card in My Realm > Domain. It shows Standing, pillar bands and trends, host ruler, and recorded charter terms; the redundant top-left score strip is retired. The Faith-family map button still opens the cross-community roster. This requires a full `window_my_realm.gui` override and will need review after game updates. See [the implementation note](docs/implementation/kehillah-domain-overview.md) and [the live test](docs/testing/2026-10-14-kehillah-domain-live-test.md). This user-requested UI pass ran ahead of the older live-test TODOs.

**2026-10-14 main integration, Daniel's request:** Main's V35 Your Host tile and V40 recent-incidents hover were reconciled with the Domain overview. The host outlook and invitation cue now appear in Domain when the quarterly host mirror exists; its hover retains the full outlook, goodwill, and incidents breakdown. The separate Faith-family map and roster remain available. See [the integration note](docs/implementation/kehillah-domain-overview.md) and [merged live check](docs/testing/2026-10-14-domain-main-merge-check.md).

**2026-10-14 Domain visual polish, Daniel's follow-up:** The overview now has a compact icon/name/Standing header, three shaded pillar cards, and dividers before the host and charter details. A separate CK3 instance confirmed the fresh and populated charter states, the pillar and host tooltips, and no clipping or new GUI/localization errors. See [the visual check](docs/testing/2026-10-14-domain-visual-polish-live-test.md). This user-requested UI polish ran ahead of the older live-test TODOs.

### Exceptional sefarim — 2026-10-12, Daniel's request

The `kehillah_book.0007` arrival event was misleading: it only granted Piety and
Learning lifestyle XP, without adding a library work. The ordinary-book chain
now chooses one of 14 stable named subjects at completion, including two
subjects drawn from a remembered Bet Din case. The author's completion event,
personal artifact, and delayed news event use the same title and description.
The recipient event reports scholarly discussion without claiming a library
copy or dwelling on its absence. Source checks passed; live rendering and
save/reload confirmation remain open. See
[the implementation note](docs/implementation/kehillah-ordinary-book-identities.md).
**The larger system is a proposal, not built:**
[v32](docs/spec/v32-exceptional-sefarim.md) describes rare
named works created by qualifying scholars during play, with visible progress
and real library copies. First next step is a one-work data/GUI spike, then an
end-to-end vertical slice. This user-requested correction and design review
precede the older v30 live-test TODO; they do not mark that test complete.

### Expulsion and the householders (v30) — 2026-10-12, interactive

Daniel asked for expulsion and for the householder system to be rebuilt ("very tacked on ...
without clear connection to the rest of the kehillah mechanics"). Design and decisions:
[v30](docs/spec/v30-expulsion-and-householders.md).
**Built and `ck3-tiger`-checked, NOT yet live-tested**; v30 §3 is the test plan.

- **Expulsion (S9b): built.**
  - **Edict:** a realm going Banned issues an edict to every community in it, with a year's
    grace.
  - **Counterplay:** plead through the Shtadlan, offer a ransom (a deceitful host may keep it),
    leave in good order, or wait.
  - **Enforcement:** leave (the crown seizes half the leader's gold and voids the community's
    debts) or stay in hiding (a heavy Stability drag, and driven out a year later).
  - **The ending** is the existing dissolution teardown. Daniel chose this over relocating the
    Quarter.
  - Probes: `events/kehillah_expulsion_debug_events.txt`.
- **AI policy review (V17 Slice B, first pass): built.**
  - AI rulers move the policy one rung per review, with a 10% yearly chance per host and the
    five-year cooldown.
  - Named pressures only: zeal, a zealous chaplain, debts to Jews, grievance, temper, against
    justice, compassion, a patron or a prosperous community.
  - Banned needs Discouraged first and two distinct pressures.
  - The reason prints in the policy notices.
  - The host decision now reaches Banned.
- **Householders reworked: built**, then stripped back the same night at Daniel's direction.
  - It runs in the background with side notifications. The register decision and the
    arrival/departure events are removed.
  - The register is observed from the court.
  - A head carries a "Ba'al Bayit" character modifier: flavour, +0.5 gold a month, and a target
    for future events.
  - Each family adds a flat 25 to its trade's pillar, capped at 100.
  - The next family is found in this order: a councillor, then an established, skilled or
    wealthy courtier (dynasty prestige first; lowborn men found a family name), then a family
    from another community, then a newcomer.
  - **Household standing is removed**, along with its succession term and its debug probes
    .11–.13. Dynasty prestige already covers it.
  - No opinion effects.
  - AI leaders fill empty lay council seats from householders.
  - **2026-10-12 notification correction:** passive removal from the observed register is
    silent; the report showed an empty, overly prominent "A Household Is No Longer Counted"
    notice. Actual family moves still notify the player. See v30 §2.
  - **2026-10-12 presentation correction:** the remaining household messages use a dedicated
    sidebar feed filter with full descriptions, instead of Court Grandeur's large banners.
    This awaits a fresh-game UI check.
- **Next:** the live test in v30 §3. It is also the first live run of S1's collapse path
  (criterion 2).

### The host relationship (v31) — 2026-10-12, interactive

Daniel wants the host relationship to be the core challenge: dynamic, tied into vanilla, and
driven by personality, economics and ideology. Design:
[v31](docs/spec/v31-host-teachings-stances-and-factions.md). **PROPOSAL, nothing built.** This
is the S11 "friendliness" design review; the Crusades chain stays separate and builds on it.

- A "Teaching on the Jews" doctrine on each rite. Latin: Witness → Separation and Mission →
  Exclusion. Byzantine: Imperial Law. Muslim: Dhimma → Strict Pact → Abolition, on top of
  vanilla's jizya. Councils and reform movements change it.
- Zeal is scaled by the teaching. A zealous Witness bishop protects.
- Personal ruler stances: Protector, Convinced, Predator, Pragmatist.
- An anti-Jewish vassal faction: debt relief, then restriction, then expulsion.
- A tribute term: jizya, or tallage plus a confirmation fee.
- **Forced conversion, built and LIVE-TESTED 2026-10-12** (v31 §10.2, [log](docs/testing/2026-10-12-forced-conversion-live-test-log.md)). A host may demand an
  AI Kehillah leader's conversion only when his realm bans Jewish settlement. This is a
  stand-in until the teachings exist. Any leader who leaves Judaism steps down within a quarter
  and becomes a playable wayfarer; the community dissolves if he has no successor. Succession
  scoring no longer favours the convert's co-converts. Probes: `kehillah_conversion_debug.1`–`.3`.
  The live run found two bugs, both fixed and re-tested: a charter leaking onto the wayfarer,
  and the successor styled "Duke".
- **Forced conversion, part 2, built and live-tested 2026-10-12** (v31 §10.3; the AI host's own demand is inconclusive: the test's debug ban skipped the review cooldown, so re-test with `kehillah_expulsion_debug.2`). Hosts can reach
  player-led communities through a copied vanilla interaction. AI hosts demand "convert or leave"
  while an expulsion edict stands. A player convert may carry on as the heir. Probe:
  `kehillah_conversion_debug.4`.
- **Slice A, the teachings, built and LIVE-TESTED 2026-10-12** (v31 §4–5, [log](docs/testing/2026-10-12-teachings-live-test-log.md)). Every Christian and
  Muslim rite gets a "Teaching on the Jews" at game start: Witness, Imperial Law (Eastern) or
  Dhimma. The AI policy review scales zeal by the teaching and refuses Banned under a protective
  teaching. Forced conversion now follows the teaching: the Strict Pact, Exclusion or Abolition
  allow it; a non-Abrahamic host still needs Banned. **In 1066 every host is protective**, so
  this adds variety but no pressure until rites move (Slice E, councils and reform) or the
  faction and incidents exist (Slices D and G). Probes: `kehillah_teaching_debug.1`–`.5`.
- **Balance finding, 2026-10-12 soak (session 0f):** across about 58 logged years, the AI policy
  review ran about 35 times and moved a policy 3 times (1 down, 2 up). Nothing reached Banned and
  no edict was issued. Expulsion and forced conversion therefore never happen in ordinary play.
  The host relationship needs pressure that builds over time (v31 incidents, the vassal faction).
- **Decided 2026-10-12:** tribute starts at 20% of income; every convert steps down. Still open
  (v31 §14, §16): secret Jews after conversion, non-rabbinic Jewish faiths, reaching a
  player-led community with forced conversion (answered: v31 §10.3).
- **Tribute, part 1: BUILT 2026-10-30, not live-tested** ([addendum](docs/implementation/2026-10-30-host-tribute.md)). Every charter has a Tribute term: None, Customary (20%, the default) or Heavy (30%). **Changed 2026-11-08:** the rungs now carry an engine `tax =` share, so the tribute is a monthly line in both gold tooltips; the quarterly scripted transfer is gone and the Domain tab shows "Tribute to host N%". Whether the engine sees domicile income (§11.2) is untested: [checklist](docs/testing/2026-11-08-engine-tribute-test-checklist.md). **Reverted 2026-11-11 (live):** it doesn't. A Kehillah has no holding taxes to share, so the engine charged nothing. The quarterly scripted transfer is back, and the Domain tab shows "Tribute 20% −X" with a tooltip saying the payment is quarterly and not in the monthly totals ([addendum](docs/implementation/2026-10-30-host-tribute.md)). Not live-tested since the revert. The levy, the confirmation fee and the regional names are not built.
- **Next:** live-test v30. Then v31 §11's spikes (doctrine group on rites, tributary
  tax on a Kehillah, custom faction), then the slices in §12. Open questions for Daniel: §14.

### Shabbat autonomous queue — 2026-10-09 evening to 2026-10-11 morning (works ABOVE everything below)

Daniel is offline for Shabbat. The `JewishCommunities-ShabbatHeartbeat` task runs every 5 hours on
branch `autonomous/shabbat-2026-10`. Same rules as Sukkot: BUILD means implement and live-test;
make small design choices and note them; no long specs. CK3 runs on a **virtual display**
(VirtualDrivers VDD, duplicating the 2560×1440 screen), so the physical monitor may be off; see
the shim guide. Current state is in the
[clerical succession log](docs/testing/2026-10-09-clerical-succession-live-test-log.md).

- **Interfaith marriage and Jewish descent — corrected 2026-10-11 (interactive,
  Daniel's request):** all existing Jewish faiths default to Forbidden outside
  Judaism and Matrilineal descent. The corrected marriage trigger was verified
  live with an eligible Jewish/Jewish pass and Jewish/Christian denial. The
  rite-creation UI showed Forbidden/Permitted and all three descent choices.
  The Find Spouse list for a Jewish courtier returned 0/125 with the Religion
  filter set to Not Judaism, confirming no non-Jewish candidate appeared.
  Completed rite creation and mixed-parent birth checks are still open; see
  [v27](docs/spec/v27-interfaith-marriage-and-descent.md) and the
  [live test](docs/testing/2026-10-11-interfaith-marriage-live-test-log.md).

- **Patronyms and priestly lines — BUILT 2026-10-11, not live-tested** (interactive, Daniel's request;
  [v28](docs/spec/v28-patronyms-and-priestly-lines.md)). Israelite cultures now print "ben"/"bat"
  patronyms; `kohen`/`levite` are seeded on generated Jewish characters and inherited father to son; 26
  random `dynn_Ben_*` names were pruned. Live check: `event kehillah_patronym_debug.1` and look at a
  named character with a defined father. Exilarch "Ben David" guidance is in the spec.

- **Lay courtiers as "Jewish Clergy" — FIXED 2026-10-10 (interactive, Daniel's report), mechanism
  verified live, shipped effect awaits a fresh boot**
  ([log](docs/testing/2026-10-10-lay-courtier-clergy-live-test-log.md)). A side effect of H1's
  `mechanic_type = theocracy`: the engine generates a theocratic ruler's courtiers as
  faith-organization members, so Kehillah courts filled with clergy wives and townsfolk (76
  courtiers with no clerical role, live). `kehillah_laicize_character_effect` strips the
  membership on court arrival and in a quarterly sweep, keeping it for the Rabbi trait,
  `devoted`/`cleric` and the Dayyan seat. A probe showed `leave_organization` sticks.
  - **Superseded 2026-10-11 (Daniel's call): Parnasim are no longer clergy, and vanilla's death
    screen still works.** H1's `mechanic_type = theocracy` was removed. CK3 gives a non-dynastic
    "Continue as" only when **both** the dying ruler and his successor are faith-organization members,
    measured live. So `kehillah_on_death_player_continuation` enrols a dying lay Parnas and his
    successor just in time, and the new leader leaves the organization on taking office. **Verified
    live:** a lay Parnas died and vanilla's screen offered "Continue as Parnas Amos". Amos was lay
    afterwards. No trait was added, and rabbis stay clergy through their trait. See implementation doc
    section 15.
  - **Done 2026-10-11 (implementation doc section 16):**
    - Leaders are named "Rav" only when they have the Rabbi trait, otherwise "Parnas".
    - "Rabbenu" is earned at piety level 4 and kept once earned.
    - The Dayyan must be a rabbi, and is styled "Rav <name>".
    - The rabbinic organization is named "Hakhamim".
    - The Chief Rabbi court position and its toggle decisions are removed. The community rabbi is the
      leader if he is a Rav, otherwise the Dayyan. "Seek a Rabbi" seats its find as Dayyan.
    - **Verified live:** the names, Rabbenu, Hakhamim, the Catholic fallback, and the Dayyan's "Rav"
      styling.
    - **The Chief Rabbi refactor, verified live (fresh boot):**
      - All 15 Dayyan seats were filled by rabbis at game start, with no seating errors.
      - `kehillah_debug.118` bound Isaac as the community rabbi while he was a Rav, and the Dayyan once
        his trait was removed.
      - Only "Seek a Rabbi" remains among the rabbi decisions.
      - A full search, from an empty seat to a candidate chosen, seated Rav Gad as Dayyan, and the
        Greatness term rose from 43.2 to 55.2.
      - No new errors and no missing localization.
  - **Follow-ups, all done 2026-10-11 and verified live:**
    - **The Dayyan can be fired and reassigned in a Kehillah.** Two vanilla locks were exempted in
      the council override: the clerical-doctrine `can_fire`/`can_reassign` rule and
      `can_change_once`. Firing him through the UI empties the seat, at a -20 opinion cost, and
      Seek a Rabbi becomes available.
    - **"New Realm Priest" now reads "New Dayyan"** with "Your Dayyan, X, takes his seat on the Bet
      Din with your blessing", through custom localization on the engine message. Other realms keep
      vanilla's text.
    - **Removing the Rabbi trait now also removes organization membership** via
      `kehillah_remove_rabbi_trait_effect`. Only debug events remove the trait; debug event .9 now
      yields a truly lay leader.
    - **The Bet Din's "rabbi to sit as Av Beit Din" requirement line** shows in red when unmet and
      disappears when met.
    - **Bonus: header art.** The Bet Din and Yeshiva Visit activities had no header image, which left
      a blank planner header, about 16,000 "Missing on demand texture" lines and a boot "missing
      Header Background texture" error. They now use vanilla's Adult Education study hall
      (`header_background` field plus the list icons). The header renders and the boot error is
      gone. The new list icons have not yet been looked at in the UI.
  - **Pre-existing activity errors noticed, not touched:**
    - Learn Torah journey: "no default guest intent" and "max_guests below 0".
    - The Bet Din's four default invite rules are "already an entry in the valid invite rules".

- **PROPOSAL: cross-pillar building gates (Daniel's question, 2026-10-11; not decided).** Every
  building line is gated today on the pillar it feeds:
  - Synagogue, Beit Midrash and Sofer's Workshop are gated on Greatness and feed it.
  - Countinghouse, Market Stalls and Workshops are gated on Prosperity and feed it.
  - Hekdesh is gated on Stability and feeds it.

  So a strong pillar snowballs and a weak one stays weak. The idea is that each line's upper tiers are
  gated on a different pillar:
  - learning on Stability;
  - communal institutions on Prosperity;
  - commerce on Stability or Greatness.

  This affects every building and the balance. Decide after V29's Stability-gated Yeshiva has been
  seen in play.

- **V33 PRESSURES and V34 OUTLOOK: built 2026-10-12/13; V34 live test pending** ([v33](docs/spec/v33-pressures.md), [v34](docs/spec/v34-outlook-teachings-and-founding.md)).
  - **V33:** Stability rests at Healthy and is pulled down by the host, policy, war, holy war, tension and teaching. It falls fast and recovers slowly. Prosperity follows the county. Overcrowding is a soft population limit. Soak: [2026-10-13](docs/testing/2026-10-13-v33-pressures-soak.md); Prosperity is still too flat.
  - **V34:** an outlook on the Jews for every character. Teachings change by a head of faith's outlook (yearly, and at councils) and by vanilla rite drift. Masmudi (the Almohads) teaches Abolition. Popular risings found Exclusion rites. The policy review reads outlook, and a policy change revises existing charters. Natural founding: about one community every 5 years.
  - **V34 section 7, invitations (2026-10-13):** a yearly open-door review lets a ruler with no Jews raise their policy by outlook, and Encouraged sends invitations: news, plus a pull on settlers and exiles.
  - **Live-tested 2026-10-13.** An invitation answered gives +60 Prosperity / +30 Stability and +5 outlook for the lord. More outlook sources: Jewish friends and rivals, crusade pledges. The Shtadlan's **Seek an Invitation** council task courts lords abroad. A **Prosperity floor** of 150 (no community starts in Crisis). The AI's settlers weight was raised: the gates probe found 5 of 23 communities eligible, but the AI chance was 1-11%. A 25-year soak of the AI founding rate is pending.
  - **V35 player clarity (2026-10-13)** ([v35](docs/spec/v35-player-clarity-outlook-and-invitations.md)): outlook bands in the host-attitude line, the invitation news and the Shtadlan's messages. "The Lord Grows Warmer/Colder" notices. An invitation event with the lord shown, for communities that can answer it. Settlers' destinations say why they draw.
  - **V36 host levers and crises (2026-10-13)** ([v36](docs/spec/v36-host-relationship-levers-and-crises.md)): violence scaled by the lord's protection (his outlook and the charter's security term). "The Lord's Demands", in which a Cold or Hostile lord demands a levy or forces a worse charter, answered by paying, the Shtadlan, an appeal to the head of the faith, or refusal. Levers: Present a Gift, Forgive the Debt, and generous loan terms.
  - **V36b/c and V37 (2026-10-13):**
    - The Lord's Favour.
    - Outlook traits.
    - A colder world: outlook "prejudice", Christian -15, Muslim -10.
    - Accusations ([v37](docs/spec/v37-accusations.md)): the blood libel or blasphemy, answered by the Shtadlan, paying for protection, an appeal, or barring the gates. The outcome is scaled by the lord's protection.
  - **Next:** a V34 live probe, then a soak. Prosperity tuning (development x8 or a floor). More outlook sources. The anti-Jewish faction.

- **V30, COMMUNITY NEWS: built and verified live 2026-10-12** ([spec](docs/spec/v30-community-news.md); test log run 20).
  - Quiet feed notices under a 'Community News' filter: your host lord dies; and, in your minhag region, a charter ends, new leadership, a pillar in Crisis, a new or Renowned+ yeshiva, a Bet Din concludes.
  - V29 §12 also added 'Yeshiva News' (newcomers, chavrutot, works and subjects mastered), and fixed every mod message's blank body.
  - Open: the 'minhag practice' line in the Bet Din notice is waiting for takkanot (v25 P7).

- **V29 §11, THE LEADER'S YESHIVA: built and verified live 2026-10-12** (test log runs 16-17; the
  "send to a community with no rabbi" option is not yet exercised)
  ([spec §11](docs/spec/v29-yeshiva.md)).
  - Yearly ordination with "The Graduating Class" choice (keep / send / recommend to the lord).
  - The head's depth in the focus sets study XP and whether renown holds.
  - The 1066 heads are seeded as masters.
  - Teaching-focus buttons in the library panel.
  - Also removed 2026-10-12: Take Stock decision, View Kehillah Communities interaction.

- **V29 §10, THE LIVING YESHIVA: built and verified live 2026-10-11** (test log runs 12-13;
  open: the arrival event `.0301` was not reached live, and only some students got a rebbe link)
  - **Cleanup 2026-10-11:**
    - Removed the zman system and Seek Semicha (decision plus ceremony event `kehillah_semicha.0001`).
    - Kept the childhood guardian-endorsement path (`.0002`/`.0003`).
    - Checked with ck3-tiger and a scan for dangling references; not booted live.
  ([spec §10](docs/spec/v29-yeshiva.md)).
  - **Enrolment:** continuous, for unordained rabbinic Jewish men aged 16+ with Learning above 8.
    Courtiers enrol automatically, travelling students arrive over time, and rabbinic players of any
    government travel there and enrol.
  - **On enrolment:** the Rabbi trait, but no offices until ordination.
  - **Study:** counts only while the student is present (no activity a war can cancel).
  - **Graduation:** a quarterly check (two years present), then ordination by the Rosh Yeshiva.
  - **The yeshiva's specialization** gives a study bonus.
  - **Relations:** rebbe/talmid (shown in the court list as "Rav X's Talmid") and chavruta.
  - **Display:** a student list in the panel.
  - **Replaces** Hold a Zman, Seek Semicha and the journey's zman option.
  - **Later:** upkeep per student; richer events.

- **V29 THE YESHIVA: FIRST IMPLEMENTATION PASS BUILT AND VERIFIED LIVE 2026-10-11**
  ([log](docs/testing/2026-10-11-yeshiva-live-test-log.md)).
  - **Verified live:** the Worms seed; the great map building (spike 1 passed); the Rosh Yeshiva
    position; the scholar event; founding at Mainz; and the Greatness fame row.
  - **Verified live in a third run:** the quarterly fame pulse; the zman, ordained (+10 track XP,
    +2 fame) and unordained (credit, then ordained on the spot).
  - **Not covered:** traveller events.
  - **Section 9, the Worms gameplay loop: BUILT AND VERIFIED LIVE 2026-10-11** (test log runs 6-10).
    - Hold a Zman, with events during the term.
    - Ordinations by the Rosh Yeshiva, with two terms needed for semicha.
    - Alumni seated as Dayyanim elsewhere.
    - Fame tiers and their notices, and the Great Yeshiva.
    - The Yeshiva section of the library panel.
  - **New communities and seeds (2026-10-11):**
    - Lucena, Jerusalem, Mahdia (with the ruined Kairouan hall) and Sura.
    - Baghdad is now the Exilarch's seat with the Yeshiva of Pumbedita.
    - Narbonne is seeded.
  - **Historical Kairouan office (2026-11-11):** Nissim ben Jacob (d. 1062)
    now retains the historical Yeshiva seat of Kairouan from an approximate
    1056 accession to his 1062 death. After the 1057 dispersal it is only a
    displaced, titular academy. This preserves his title and Gaon style in
    character history without creating a 1066 Kehillah; Mahdia remains the
    refugee community.
  - **Decided 2026-10-11:** players see the yeshiva's **renown** as tiers only (Modest, Respected,
    Renowned, Illustrious, with "growing toward" or "nearly" the next). The number stays behind the
    scenes.
  - **Not built yet:**
    - V29 section 4, where the tracks affect the Bet Din, responsa and charters;
    - Seek Semicha's retirement (kept for now);
    - the host's "Jewish attractiveness" benefit (needs V16/V18 hooks);
    - the Yeshiva panel in the domicile window;
    - the map-view marker.
  The design, agreed with Daniel 2026-10-11:
  ([spec](docs/spec/v29-yeshiva.md)).
  - **Founding:** a rare "Found a Yeshiva" decision, aiming for 10–25% of communities. It needs
    Stability Healthy, Greatness Strained, the House of Debate, a qualified Rav (high Learning, a
    track at 65+) and gold. There is no regional cap. A founding draws ordained rabbis as Dayyan
    candidates and judges.
  - **Rosh Yeshiva:** the leader can hold it.
  - **The zman:** a mod-owned activity grown from today's Yeshiva Visit, not vanilla University
    Visit.
  - **Map building:** a great or special building in the host's province. Its host benefits are tied
    to Jewish attractiveness, development, a little prestige and charter goodwill.
  - **Travellers:** a vanilla travel point of interest whose events reach Jewish and non-Jewish
    travellers.
  - **Seeding:** Worms only. Not Baghdad: the Geonic academies had ended by about 1040.

- **H1. DONE — VERIFIED LIVE 2026-10-09 (Shabbat heartbeat 1)**
  *(SUPERSEDED 2026-10-11: the theocracy mechanic below was removed; see the lay-courtier entry above)*
  ([log](docs/testing/2026-10-09-lay-clerical-continuation-live-test-log.md)).
  Clerical continuation for lay (Parnas) leaders without a new trait. **The answer was a
  government field, not a trait.** `_governments.info` documents `mechanic_type = theocracy`
  as, verbatim, "Should rulers be considered clergy" — that is how vanilla's non-monk clerical
  rulers (bishops under `ecclesiastical_government`, `theocracy_government` holders) are
  clergy at all; neither carries the `devoted` monk trait. `kehillah_government` now sets
  it. Deliberately NOT the `government_is_theocracy` flag: church authority,
  bishop-theocratic succession and theocratic elective all gate on the flag or on a doctrine
  rabbinism lacks.
  - **Why the scripted `join_organization` never worked** (the other half of H1's question):
    vanilla keeps a faith organization's membership equal to its clergy — "A faith's
    organization members are exactly its clergy, so this never touches the laity"
    (`common/on_action/game_start.txt`) — so a script join onto a non-clergy character is
    reverted. That is also why the join read as absent on all three lay appointees right after an
    appointment succession. The call is left in `kehillah_update_leader_flavor_effect` as an
    inert fallback.
  - **One collision, guarded:** vanilla's `clerical_appointment_law` starts on any ruler with
    the theocracy mechanic at county tier or above, and `_laws.info` says starting laws are
    picked in *definition order* (index is display order only), so vanilla's file would win and
    the Kehillah would silently lose `kehillah_appointment_succession_law`.
    `common/scripted_triggers/kehillah_clerical_appointment_law_override.txt` forks vanilla's
    trigger with one exclusion for this government.
  - **Probes:** `kehillah_household_debug.8` reports clergy / organization / player heir /
    title heir / which succession law is actually in force, read-only; `.9` strips the Rabbi
    trait first so the pure lay path can be checked on its own.
  - **Live result:** with the Rabbi trait stripped, a pure lay leader reads `CLERGY YES`,
    `ORGANIZATION YES`, `PLAYER HEIR YES` and *non-dynastic* heir, and `kill 29176` produced
    **"Continue as Rav Mishael"** plus "Choose a New Destiny..." — not Game Over. Continuing
    worked: "Rav Mishael, 42 — This is you", holding Kehillah of Worms. The realm law was still
    `kehillah_appointment_succession_law`, so vanilla's `clerical_appointment_law` did not take the
    slot. No new `kehillah` errors.
  - **Still open, no longer gating:** the one unexplained rabbinic-path Game Over from the morning
    run. `kehillah_debug.104` only arms a trace flag, so it cannot have caused it, and clergy
    status no longer depends on a trait at all. Worth one rerun.

- **H2. CLOSED — VERIFIED LIVE 2026-10-10 (Shabbat heartbeats 3 and 4)**
  *(header corrected 2026-10-10, heartbeat 5: it still read "one path still open" while this
  entry's own body already said "H2 is now closed". The only remaining item is the honestly-null
  natural-move-on-an-unpaused-clock observation below, which the body calls close to settled. A
  stale header is exactly what made heartbeat 4 build a duplicate succession term today — see
  the ba'alei batim slice 2 entry.)*
  ([log](docs/testing/2026-10-10-baalei-batim-paths-live-test-log.md)). All four player-facing
  option paths exercised with real clicks and a real negative control, and the exact household
  count measured on each side of every click with a purpose-written `h2_count.txt` run file.
  - **All four options behave.** Arrival option b pays the player **+15** and the register goes
    3 → 4; option c refuses and the count holds, rendering the **refused-return** variant
    ("the family settles in the community it came from instead" — the origin holder, Speyer,
    existed). Departure option b costs **−50** and the family stays; option c costs nothing and
    the family stays; option a — the control — drops the count by exactly 1. That control is the
    load-bearing part: the "stays" options have no departure effect to cancel, so a no-op event
    would have faked both PASSes.
  - **One real bug, found and fixed: a player who receives a family was never told.**
    `kehillah_household.0003` gates on `exists = scope:kh_mig_house.var:kehillah_household_head`,
    but that variable is written in exactly one place (`kehillah_household_refresh_effect`) and
    `kehillah_household_migrate_effect` does not write it — so at the moment
    `kehillah_household_leave_effect` fires the event the head is absent (any AI donor whose
    yearly pass has never run, i.e. the normal early-game state) or stale (naming the *donor's*
    pick). `trigger_event` onto a false `trigger` fails **silently**: no event, no error, nothing
    in `debug.log`. The register moved correctly every time; nobody was informed. Fixed by
    refreshing the recipient before the event, which also fixes the new community's stale
    adults/seats/standing, plus a `debug_log` so the next silent non-firing is visible.
    **The fix is source-verified and ck3-tiger clean, NOT yet re-run live** — the next heartbeat
    should re-run `.10` and confirm `.0003` appears with its description naming the donor.
  - **Update 2026-10-10 (Shabbat heartbeat 4): the re-run happened, in heartbeat 3's lost
    subagent session, and its result was recovered from `debug.log`. The fix above is right
    and stays, but it could not be proven, because the family `.10` was handing over did not
    exist as people** — the new guard fired twice ("a player received a family with no head at
    their court"). No recipient-side refresh can invent a head for a family with no members.
    Two donor-side defects behind it, both now fixed:
    - `kehillah_household_save_lowest_effect` **preferred the ghost**. `order_by` is
      `0 - standing`, so every real family scored negative while an entry with no standing
      variable scored exactly 0 and beat all of them — the least-trustworthy entry on the
      register was always the one chosen to leave. Missing standing now sorts last, via a
      sentinel rather than an exclusion, so a community can always still lose a family.
    - **`.10` was not testing the real path.** Real play is refresh-then-depart
      (`kehillah_household_yearly_effect`), so a genuine departure always picks from a
      just-recounted register where every entry has a head and a standing. `.10` reached into
      an AI register nothing had ever refreshed; it now refreshes the donor first.
    Note the consequence: **ordinary play was never exposed to the first defect**, since
    refresh writes standing on every entry it keeps. Both are hardening, plus a probe that now
    represents the path it claims to test. Speyer's register gave it away — six entries, the
    first with neither `kehillah_household_of` nor `kehillah_household_head`, and
    `kehillah_household_add_effect` sets `household_of` unconditionally, so that entry cannot
    have arrived by the normal route. **VERIFIED LIVE 2026-10-10**
    ([log](docs/testing/2026-10-10-courtier-institution-live-test-log.md)): zero occurrences of
    the no-head guard line, both `.10` assertions pass, and the popup renders in real English
    naming the donor ("A Family Arrives" / "...has arrived from Kehillah of Córdoba..."). The
    migration's own delta is a clean +1, confirmed two ways — the `.10` internal assertions and
    a `kehillah_household_origin` probe — after the raw count (0 → 3) turned out to include two
    locally-founded households swept in by root's own bootstrap. Independent corroboration that
    a real person moved, which was the whole point: the arrived migrant appears as a Chief Rabbi
    candidate in Check C's appointment panel, which a ghost family could not do. **H2 is now
    closed.**
  - **A natural move on an unpaused clock: NOT OBSERVED**, honestly null — ≈2y9m of unpaused
    time, no popup. Close to settled anyway, because `.4` ran the real
    `kehillah_household_yearly_effect`, its real 30% roll **hit**, and a genuine `.0002` fired
    and resolved end to end. At 30% a year against a community sitting exactly at its cap, the
    null is unremarkable.
  - Also recorded from this run, in [the shim guide](docs/testing/automation-shim-guide.md): a
    skill change does not reach a trigger on a **paused** game without
    `force_character_skill_recalculation`, which is why `h2_setup.txt` could not clear
    `diplomacy >= 12` at +12, +15 or +100; and where `ck3.exe` actually lives (the E: drive).
  - *Historical note, superseded:* heartbeat 1 recorded an H2 test as "in flight" that was cut
    off and produced nothing, and heartbeat 2 correctly reset this item to untouched. Both are
    now moot.
- **H3. DONE 2026-10-09 (Shabbat heartbeat 1).** The `kehillah_restore_quarter_effect` /
  `kehillah_restore_track_2/3_effect` "Failed to fetch variable for 'kq_countinghouse' /
  'kq_workshops' / 'kq_market_stalls'" errors on `kehillah_on_title_gain`. They **predate
  today**: only the first `if` in each restore helper checked `exists = var:$VAR$`, so
  every tier comparison after it read `var:$VAR$ >= N` on a track the community never built —
  and that is from the file's first commit (7a64e2a, 2026-09-07). Pure log noise, never a
  behaviour bug: "no variable" and "variable below this tier" both correctly restore nothing.
  Every comparison is now paired with its own existence check. (**Correction, same session:** an
  earlier version of this entry credited the fix with dropping ck3-tiger's warning count from 127
  to 111. Don't rely on that — a controlled A/B of the same tree showed tiger's own totals move
  by ~10 warnings run to run, in vanilla files, so its counts are not a usable before/after
  measurement. The fix stands on the source read and on the error lines matching exactly the three
  unbuilt tracks.)

- **H4. All five slices built. Slices 3, 4 and 5 VERIFIED LIVE (slice 3 on 2026-10-10,
  heartbeat 2; slices 4-5 on 2026-10-10, heartbeat 4 —
  [log](docs/testing/2026-10-10-courtier-institution-live-test-log.md)). Slices 1-2 are the
  inert gate and the records layer both of the above exercise.**
  **The one carried qualification is now CLOSED: all three credit bands have a live verdict
  as of 2026-10-10 (Shabbat heartbeat 5) — [log](docs/testing/2026-10-10-credit-bands-live-test-log.md).**
  The FOUNDATION band (Learning 6-7) had never been observed; it now passes, on a real
  courtier, awarding the field credit and only the field credit.
  V21's ordination path: the Rabbi trait stops being
  reachable only through history, an office, or a Bet Din invitation. Slice numbering is
  [V21 section 6](docs/spec/v21-rabbi-ordination-paths.md)'s own.
  - **Slice 1 (gates) — built.** `common/scripted_triggers/kehillah_ordination_triggers.txt`:
    one named candidate trigger composing the faith, adult/free/capable, Learning and gender
    checks, reusing `is_rabbinic_authority_jewish_trigger` (not the broader Jewish trigger — a
    Karaite must not receive a trait called Rabbi) and the existing
    `kehillah_leadership_gender_eligible_trigger`. Thresholds live in
    `common/script_values/kehillah_ordination_values.txt`. Committed inert on purpose.
  - **Slice 2 (records) — built.** `kehillah_study_specific_work_effect` now guards every
    `add_trait_xp` and records an unordained reader's progress instead
    (`kehillah_mastered_works` plus `kehillah_apprentice_fields`).
  - **Slice 3 (Seek Semicha) — VERIFIED LIVE 2026-10-10**
    ([log](docs/testing/2026-10-10-semicha-ordination-live-test-log.md)). All eleven checks pass,
    with non-vacuous negative controls: the Greatness reward landed at exactly 15, the three
    requirement lines render as real English, and the ceremony shows one portrait because the
    player is the community's own holder. **One real bug found and fixed:** the readiness trigger
    read `variable_list_size` on lists that do not exist until a character has studied, which the
    engine logs as an error for most of the population the decision is shown to — the same shape
    of bug as H3, now paired with `has_variable_list`. Still untested: the landed-ruler and
    landless-adventurer institution branches, the defer option across a save/load, and losing
    access to the Beit Midrash (all V21 section 7). Learn Torah's decision and the study scheme admit a
    candidate, not only an ordained rabbi; a candidate with two works from two fields can
    present himself at a Beit Midrash and be recognised
    (`common/decisions/kehillah_semicha_decisions.txt`, `events/kehillah_semicha_events.txt`,
    `common/scripted_effects/kehillah_ordination_effects.txt`). Tier 1 is enough to ordain;
    a Yeshiva only improves the ceremony. **No roll on the outcome** — section 3.4 forbids a
    permanent random rejection after the player's investment — and deferring touches no
    variable at all, so recorded progress cannot be erased. Probes:
    `events/kehillah_semicha_debug_events.txt` (`.1` read-only state dump; `.2`/`.3`/`.4` force
    candidate, curriculum, study hall).
  - **Slice 4 (the rabbinic apprenticeship) — built 2026-10-10, NOT live-tested.** Section 3.3.
    One year per childhood birthday on which a qualifying rabbi is the guardian right then
    (`kehillah_observe_rabbinic_education_effect`, on vanilla's `on_birthday_childhood`), so four
    *accumulated* years in any order — swapping a rabbi in at fifteen buys one year, not four.
    At adulthood, Learning 8+ earns the whole curriculum as a variable the curriculum trigger
    accepts (not two fake library entries, per the spec); Learning 6-7 earns one study FIELD and
    nothing more; below 6, nothing, but the years record survives as biography.
    `kehillah_semicha.0002` is a hidden sorter five days after the sixteenth birthday — five
    because vanilla applies the education trait at birthday+2 and that trait is often what carries
    a student across Learning 8 — and `.0003` is the endorsement the player sees. Withheld only
    for mentor opinion at or below -50, or cynical AND arbitrary together. Probes: `.5` read-only,
    `.6` grant a completed apprenticeship, `.7` run the sorter without waiting for a birthday.
  - **Slice 5 (the older routes) — built 2026-10-10, NOT live-tested.** The Bet Din semicha offer,
    the Chief Rabbi office and `kehillah_hire_rabbi_effect` all now read
    `is_rabbinic_authority_jewish_trigger`. The Bet Din path had no faith check at all
    (`government_has_flag` says a character leads a Kehillah, not what it believes) and the office
    checked only same-faith-as-employer, which a Karaite leader's Karaite appointee passes. The
    Chief Rabbi grant itself is now behind the check too, not just the appointment. Nothing is
    removed from anyone. The slice-3 run's probe reporting `FAITH PASS` at Worms is what makes
    this safe — without it this was a plausible way to make the office unfillable at the only
    playable start.
  - **Slice 4's courtier branch was still broken, and fixed 2026-10-10 (Shabbat heartbeat 4).**
    Heartbeat 3 added the courtier branch to `kehillah_semicha_institution_available_trigger`
    and its live verdict — recovered from the lost run's `debug.log` — was
    `H4PUPIL: INSTITUTION FAIL`. The cause is one clause, and not the one anyone was looking at:
    **`government_has_flag` is TRUE for a COURTIER of a Kehillah ruler**, not only the ruler.
    Measured directly on the H4 pupil Huna Landsberg (65937), a titleless child ward at Worms:
    "pupil IS a Kehillah government holder". That single fact closed all three branches at once
    — branch 1 matched the flag then demanded `exists = domicile`, which a courtier has not got,
    while the `NOT = { government_has_flag ... }` guard shut branches 2 and 3. The community data
    was never at fault: Worms MATCHES his location and HAS a Beit Midrash tier 1+. Fixed by
    dropping that guard from branch 3; a Kehillah leader still cannot reach it (`is_ruler = no`
    is false for them), so leaders are still judged on their own quarter alone. Purely additive,
    and the mirrored resolver needed no change. Full write-up, the rule it implies, and an audit
    of every other `government_has_flag` call site in the mod (all already safe, so nothing else
    changed) are in **[implementation doc section 14](docs/implementation/v1-kehillah-implementation.md)**.
    **VERIFIED LIVE 2026-10-10**
    ([log](docs/testing/2026-10-10-courtier-institution-live-test-log.md)): the same probe that
    reported `INSTITUTION FAIL` before the fix now reports
    `H4PUPIL: INSTITUTION PASS -- the courtier branch added 2026-10-10 is working`, with the
    years record surviving the sorter as biography. Note this run does **not** prove the
    curriculum/foundation credit bands — that pupil's Learning was below the foundation band, so
    both credits were correctly absent.
  - **The credit bands, and a double-credit bug: fixed and VERIFIED LIVE 2026-10-10**
    (same log, "Follow-up run, same day"). **Correction:** an earlier note here credited
    heartbeat 3's recovered run with passing the bands, because its pupil held *both* credits.
    That was not a pass — the bands are exclusive, so holding both was the **symptom** of a
    defect. `kehillah_award_apprenticeship_credit_effect` tangled the band test with its
    don't-re-award test, so an already-credited pupil fell through to the lesser award and a
    Learning-8 student collected the consolation prize too. That matters because the readiness
    trigger's other OR arm counts `kehillah_apprentice_fields`, so one apprenticeship could be
    counted twice. **Ordinary play was never exposed** — the only caller, `kehillah_semicha.0002`,
    is scheduled from `on_16th_birthday` and fires once per character; the debug sorter `.7` is
    what reached it. Now idempotent, and live-verified across three sorter runs: exactly one
    credit after the first, unchanged after the second and third.
  - **The FOUNDATION band: CLOSED, VERIFIED LIVE 2026-10-10 (Shabbat heartbeat 5)**
    ([log](docs/testing/2026-10-10-credit-bands-live-test-log.md)). All three bands pass, on three
    distinct real courtiers at Worms: FULL (Naftali_Hertz Epstein, 65975), **FOUNDATION (Uriel
    Lowborn, 52527 — the first live observation of this band)**, BELOW (Hadassah Lowborn,
    65973). No double-credit in either run, no new `kehillah` errors.
    - **Two probes, and the first one's failure is the useful part.** `kehillah_semicha_debug.10`
      *sets* the subject's Learning per band. It confirmed FULL and then correctly **withheld**
      a verdict on the other two rather than reporting the band it aimed at. Measured reason:
      the Worms leader reads **Learning 17 with his base skill floored to 0**. 1.20 has no
      `set_learning_skill`, only the additive `add_learning_skill`, which moves the
      BASE while the `learning` trigger reads the TOTAL including modifiers — so the
      foundation band is unreachable in either direction on a scholarly character, i.e. on
      exactly the person one would naturally test on.
    - `kehillah_semicha_debug.11` inverts it: **select a courtier already in each band**
      instead of moving anyone into one. No modifier arithmetic, and it exercises the gate
      against a Learning value the game actually produces. `.10` is kept for
      modifier-free subjects, with a header pointing at `.11`.
    - Transferable: **prefer selecting a subject who already satisfies a condition over
      manufacturing one who does.** A probe that sets a skill and assumes the band is the same
      mistake as a probe that assumes a building got built.
  - **Slice 5 — VERIFIED LIVE 2026-10-10 (same log).** The faith gates did not make the Chief
    Rabbi office unfillable at the only playable start: the appointment panel at Worms offers
    7 of 7 characters as candidates.
  - **V21 section 7 gaps — two of three CLOSED 2026-10-10 (Shabbat heartbeat 4)**
    ([log](docs/testing/2026-10-10-section7-institution-gaps-live-test-log.md)). Two new probes
    for this: `kehillah_semicha_debug.8` (read-only branch coverage, one subject per branch) and
    `.9` (destroy the study hall; **often a one-way door** — it now says so before removing
    anything).
    - **Landed-ruler branch: CLOSED, both directions.** Positive verdict `BRANCH 2b PASS` with
      subject Al-Qa'im Abbasid (31533), seated in Baghdad — the province `d_kehillah_baghdad`
      occupies, found by scanning rather than hardcoding. Correct negative at Worms, where the
      host county's holder rules from another seat, so `capital_province` doesn't match. Note
      this is a *mechanics* result: the institution trigger has no faith gate by design, so a
      caliph passing it is not a claim he could be ordained — the candidate trigger refuses him.
    - **Losing the Beit Midrash: CLOSED.** Reproduced twice. Every branch flips to FAIL when the
      building goes, and the student's records survive — section 3.4's rule that only the
      *ceremony* needs an institution.
    - **Landless-adventurer branch: STILL OPEN, honest null.** No character with
      `landless_adventurer_government` stands in any community's province in 1066. Needs a save
      where one actually does; manufacturing one would test the probe's own character rather
      than the game.
    - **A real bug found along the way, in a different probe.** `.4` ("rebuild the study hall")
      reported success while `add_domicile_building` was being refused by `can_construct` — the
      stock Worms start sits under an unresolved Christian host charter, so new communal
      buildings are blocked, which is correct V16 behaviour wrongly reported. `.4` now asserts
      the building exists afterwards. **Second time this shape has bitten** (see the shim
      guide's "What ck3-tiger does NOT catch"); an audit of every `add_domicile_building` call
      site found no *gameplay* bug — `kehillah_worms_developed_start_effect` was already
      hardened on 2026-09-26.
  - **Next for H4:** the landless-adventurer branch above, and a slice-4 run on a pupil whose
    Learning sits in each band, to finish what the slice-4 pass left open (see the
    curriculum/foundation qualification above). (The "defer across a save/load" gap is already
    closed by source: `.0001` option b has no effects, so there is nothing to lose.)

### Kehillah council (V26) — added 2026-10-09

Built 2026-10-01/02 on `kehillah-council` but never entered here; see
[V26](docs/spec/v26-kehillah-council-and-baalei-batim.md). The council is on for Kehillot,
using vanilla's five seats renamed (Shtadlan, Gabbai, Rosh ha-Shmirah, Ne'eman, Dayyan), with
the Gabbai and Shtadlan court positions retired. Wave 1 task effects are scripted (revenue,
construction, bet din cooldown, host petition, Night Watch, spouse clones).

- **Wave 1: VERIFIED LIVE 2026-10-09** ([log](docs/testing/2026-10-09-council-wave1-live-test-log.md)).
  Seat names, Kehillah default tasks at game start, the quarterly fix-up, no leakage onto other
  rulers' councils, and the "Rebbetzin" spouse card all pass. Two bugs were found and fixed:
  `on_get_position` gated on an unset scope, and the spouse card read "Duchess". Probe:
  `events/kehillah_council_debug_events.txt`. Not yet measured: the wave 1 effect magnitudes.
- **Ba'alei batim slice 1: VERIFIED LIVE 2026-10-09** ([log](docs/testing/2026-10-09-baalei-batim-live-test-log.md); natural yearly moves not yet observed). Daniel asked for
  communities that feel alive and interconnected. Each community now keeps 2–4 registered
  householder families with standing. Families arrive from, and leave for, other real
  communities, nearby ones far likelier. Player events cover arrivals and departures, and a
  "Review the Householders" decision shows the register. See V26's "Slice 1 built" section.
- **Ba'alei batim slice 2: SHIPPED 2026-10-09, de-duplicated and LIVE-TESTED 2026-10-10
  (Shabbat heartbeat 5) — the term is correct and reaches nobody**
  ([log](docs/testing/2026-10-10-household-standing-succession-live-test-log.md)).
  A household-standing term in `kehillah_leadership`'s `candidate_score`, so leading families
  compete for the leadership. See V26's new "Slice 2" section.
  - **Correction, 2026-10-10.** The line above this entry used to read "Next: slice 2", and
    v26's spec said standing "does not yet feed succession". Both were already false: the term
    went in on 2026-10-09 in commit 84242d9, alongside H1's succession work, and nobody
    recorded it. The stale claim then caused a bug. Heartbeat 4 was cut off mid-task having
    read it, concluded the term was missing, and **added a second one** -- two terms counting
    the same family standing twice. Caught uncommitted at the start of heartbeat 5 and merged
    into one term. The lesson is the repo's own: a stale status line is not cosmetic, it is
    an instruction to the next session.
  - The merge kept the cut-off run's two genuine improvements -- a `has_variable`
    guard on `kehillah_household_of` before the `var:` read (the
    H3 "Failed to fetch variable" shape; most houses in a candidate pool have neither
    variable), and the weight extracted to `kehillah_household_standing_score_weight_value`.
    The weight stays at the shipped **0.5**, not the 0.4 that run proposed: retuning succession
    scoring in the same unattended change as a refactor would leave the live test unable to say
    which edit moved an ordering. Cap stays 30.
  - Net behaviour change is therefore just the bug fix: a family that has **migrated** no longer
    carries its former community's standing into a succession elsewhere.
  - **Live verdict 2026-10-10: GUARD passes 3/3 households, POOL fails 3/3.** The term reads a
    registered family's standing correctly. It then applies to nobody, because the candidate
    list contains no character it can reach. All six candidates for the Worms succession were
    either **Lowborn with no dynasty at all** — so `exists = house`, the term's first
    condition, fails before standing is consulted — or **of the leader's own house**, which V26
    never registers by design. The pool is composed entirely of the two groups the term cannot
    score.
  - **The A/B is NOT OBSERVED, not PASS and not FAIL.** The boosted family was POOL NO, so the
    unchanged heir ordering is what should happen whether the multiply-and-cap works or not;
    recording it as a pass would repeat heartbeat 3's credit-band mistake. It needs a save with
    a POOL YES household. The probe machinery is proven — `.12` saved and boosted, `.13` restored.
  - **Not structurally impossible, just unreached.** `kehillah_household_refresh_effect`
    already counts `kehillah_household_seats` as `is_councillor_of` over
    `every_house_member`, and standing pays 15 per seat — so a householder on the council
    would be both in the pool and high-standing. Nothing in the mod ever puts one there. The
    register and the officer corps are two populations that never meet.
  - **DECIDED 2026-10-12 (Daniel, v30): option 1, seat householders.** AI leaders now fill empty lay
    council seats from registered families, and the register is observed from the court. The text
    below is the original question.
  - **OPEN, needs Daniel (logged in BLOCKERS.md).** Connecting them is a design call, not an
    unattended fix: seat householders preferentially when filling council/court slots; give
    Kehillah officers dynasties so they have houses at all; or accept that only seated families
    compete and say so in the spec. Clean otherwise — no new `kehillah` errors, no
    `Failed to fetch variable`.
- **Later (V26 council build order step 2):** contracts/loans, sefarim, disputes, scholars,
  sister communities, charter petition.

### Rabbi gameplay loop — interactive direction, 2026-09-29

Daniel's current priority is to connect mentor/yeshiva semicha, book mastery, Bet Din
participation, source-based rulings, responsa, authored world works, and the Chief Rabbi
office. The incremental design and proof order are in
[V24](docs/spec/v24-rabbi-gameplay-loop.md); V21 and V23 remain proposals, not shipped
features. This explicitly takes priority over the older autonomous queue for this
interactive pass.

- **Bet Din writing and choice pass, scripted 2026-10-12; live UI check pending.**
  All nine case openings, outgoing questions and incoming letters now use one
  set of facts and the [writing guide](docs/implementation/kehillah-writing-style.md).
  Translated source context appears on citation-choice hovers. A returned
  responsum appears in the hearing, where the host may cite or ignore it,
  instead of stopping at a separate acceptance event. Trait and skill pairs,
  Talmudics experience, and specific mastered works now offer distinct routes
  to stronger arguments. Verdict events state the ruling and its quality.
  The detailed [implementation note](docs/implementation/kehillah-bet-din-writing-pass.md)
  records the score changes, remaining limits and source references. The
  active CK3 session was left untouched; the letter round-trip and UI text
  still need a live check.

- **Source-aware ransom ruling and named responsum: PLAYER-FACING EXCHANGE VERIFIED LIVE
  2026-10-10 (Shabbat heartbeat 5); the letter round-trip still unproven**
  ([log](docs/testing/2026-10-10-ransom-ruling-live-test-log.md)).
  *(Header corrected 2026-10-10: it read "FULL LIVE EXCHANGE PENDING 2026-09-29".)*
  - **Verified live:** reached through its real entry point (`kehillah_din_sources.71`),
    the case opens as "A Captive's Ransom" in clean English and offers the named-outside-Rabbi
    option ("Ask Rav Isaac for a responsum") with no missing loc keys. Dispatching it produced
    zero new script errors, and the docket ran on through judge 2, judge 3 and the closing
    ruling. The correspondent was confirmed by tooltip to be a different character (Rav Isaac
    the Bearded of Mainz, 9000101) — the first-name match with the player is coincidence, not a
    self-consult bug.
  - **Still unproven:** the 25-day letter round-trip (`.72` → `.73` → `.76`),
    which fires on the AI correspondent and did not complete inside the observation window.
    Reported as NOT OBSERVED rather than inferred from the dispatch succeeding.
  - **Probes for it, built 2026-10-10 (Shabbat heartbeat 6), NOT yet run live:**
    `kehillah_rabbi_loop_debug.9` (read-only: is a letter out, and who holds it),
    `.10` (deliver `.72` now, skipping its 3-day post), `.11` (fire `.73` now,
    skipping the second 3 days). `.11` refuses until the AI has actually answered, tested by
    the reply quality the AI's own option writes, so a PASS cannot come from poking a hidden
    event. The chain itself now logs `.72`'s arrival and chosen option, `.73` reached vs.
    discarded, and `.76` shown. Source note: the leg needs about **6** unpaused days, not
    25 — the 25 is the lifetime of the correspondent's reservation variables, and `.74`'s
    timeout sits at day 12.
  - **One real bug, found and fixed: all nine cases read**
    `involved_activity.var:kehillah_din_advice_case` **unguarded.** Written in exactly one
    place (the delayed-reply events), so it is unset whenever a case first opens — three engine
    errors per opening. One defect authored once and copied eight times; now paired with
    `exists` across 18 sites. **Log noise, not a behaviour bug** — the same verdict H3
    reached for this identical shape. See the header comment in
    `events/kehillah_bet_din_events.txt` before adding a tenth case.
  - **OPEN, needs Daniel (BLOCKERS 2026-10-10): there are two implementations of this consult,
    one of them dead code.** The `kehillah_bet_din_case7_*` / `kehillah_case7_*`
    family has real loc, tooltips and richer precedent archiving, but
    `kehillah_bet_din_case7_pick_correspondents_effect` has **zero call sites** (verified:
    it appears exactly once in the repo, its own definition), and the engine's static analysis
    reports its variables as used-but-never-set. The wired-up mechanism is the generic per-case
    `kehillah_din_sources.71`–`.76` chain. Wire the richer one in or delete it;
    leaving it is what misled probe `kehillah_rabbi_loop_debug.8`, which tests the dead
    path and therefore can never pass.
  - **What the feature is**, kept verbatim from the entry this header replaced:
    `kehillah_mastered_works` records
    successful study separately from encountered works. Mishnah and Bavli Nashim
    mastery unlock different arguments for the acting judges in the captive-ransom
    case. If all three judges lack both works, the host can choose a named outside
    Rabbi who mastered one; a delayed question and answer return to the current
    holder of the asking community, who may adopt the argument before the docket
    continues. The old generic annual responsa pulse is retired. The delayed
    title-routing primitive passed a live [scope spike](docs/testing/2026-09-29-responsa-letter-scope-spike.md),
    and the player-facing exchange is now proven too (see the verdict at the top of this
    entry). The player-recipient leg -- the reply arriving back -- is the part still
    unproven. *(That sentence read "the whole player-facing exchange and player-recipient
    path still need live proof" until 2026-10-10.)* This is the first V24/V23 case slice, not source integration for
    all cases or a full precedent archive; see the dated [V24 addendum](docs/spec/v24-rabbi-gameplay-loop.md).

- **Bet Din participant reward slice: LIVE-PROBED 2026-09-29; AI-hosted player guest still open.** Good/great rulings
  give the three actual ordained judges 1/3 Talmudics XP; a positive docket gives
  non-host attendees small piety, prestige, Learning XP, and a relationship gain.
  **AI-host status correction, 2026-10-16:** no AI Kehillah has hosted one in the
  20-year soak or the forced Jan-Dec 1087 retest. Eligibility, AI Watch priority,
  venue weight, a +10000 override with forced attempt, and the landless venue
  filter have all been checked or tried; the attempted activity never reaches
  creation. The venue filter remains as a correct landless venue definition,
  while AI hosting remains open. See the [soak report](docs/testing/2026-10-16-20-year-soak-report.md).
  **2026-11-15: a way through is proven live.** A landed AI stand-in creates the activity and hands
  it to the AI Kehillah leader with `set_activity_host`; host-gated phase code, events and completion
  then run for the leader ([handoff probe result](docs/testing/2026-10-19-activity-host-handoff-probe-plan.md#result)).
  **BUILT 2026-11-15, xTiger-clean, NOT live-tested:** AI-hosted Sittings through a stand-in
  ([design and build record](docs/spec/2026-11-15-ai-hosted-sittings-via-stand-in.md),
  [live checklist](docs/testing/2026-11-15-ai-hosted-sittings-test-checklist.md)). A yearly pulse has a
  landed AI plan the real Sitting at an AI community's Quarter. `on_start` hands it to the leader,
  who takes Justice, Synod or Sanhedrin, adds AI judges and delegates, and **invites players**.
  The docket opens after a 60-day gathering. This is the visit path for player guests. Player-hosted
  Sittings are unchanged.
  **Synod host rule changed 2026-11-15 (Daniel):** Devotion level 3 (Devoted Servant) replaces
  leading the minhag region in Greatness, superseding v45's host rule. Synods now also bind, count
  quorum, invite and vote **by rite**, not region. The Bet Din followed: judges are same-rite leaders in
  diplomatic range, any community may convene, the Ashkenaz herem needs Minhag Ashkenaz, and Synod
  news reaches the whole rite. Cherem, Sanhedrin election scoring and Minhag Ashkenaz seeding still
  use regions ([addendum](docs/spec/2026-11-15-ai-hosted-sittings-via-stand-in.md#addendum-2026-11-15-a-synod-host-needs-devotion-not-regional-leadership)).
  Book mastery remains the main Rabbi XP source. A dedicated console probe is in
  `events/kehillah_rabbi_loop_debug_events.txt`. Do not mark the whole
  participant experience done until an AI-hosted player guest is checked. The first
  live pass (2026-09-29) confirmed a real case's +1 XP for all three judges,
  then exposed an older closing-event bug: both score triggers still read
  retired global variables even though the docket score lives on the activity.
  This made all tiered session rewards silently fall through. The triggers
  now read `involved_activity.var`. The fresh-boot retest reported a positive
  score and displayed the **adequate** close: host Greatness +10, Stability
  +5, Piety +50, and named non-host attendees each shown gaining +10
  Prestige, +10 Piety, +15 Learning XP and opinion. The close executed
  without a new reward error. This verifies the UI/effect path, though a
  numeric before/after on an attendee and an AI-hosted player guest remain
  untested. [Live log](docs/testing/2026-09-29-rabbi-loop-bet-din-live-test-log.md).
- **Bet Din case-writing pass, 2026-09-29:** The docket now includes a communal
  captive-ransom petition drawn from Mishnah Gittin 4:6 and Geniza evidence. The
  presiding judge chooses a funding policy; the second judge can persuade the
  bench to change it; ruling quality and funding cost resolve separately. The
  silversmith case's successful second-judge argument now changes the verdict.
  The dowry compromise now tests Diplomacy and its text no longer sides with
  the family demanding the original sum. The ransom host-to-resolution chain
  is [live-probed](docs/testing/2026-09-29-bet-din-ransom-live-test-log.md);
  player-controlled dissent and the revised silversmith response remain open.
- **V21 ordination through rabbi mentorship and local semicha: BUILT 2026-10-09/10**, all five
  slices, slice 3 verified live -- see the Shabbat queue's H4 above, which is the current account.
  This line previously read "Next: V21 ordination..."; it is kept so the ordering below still
  makes sense. **Next from here:** a
  book-mastery option in a Bet Din case and V23 letter from that case. Prove one dynamically
  authored circulating sefer end to end before adding the historical catalog.

### v0.1 milestone — Sukkot autonomous queue (added 2026-09-25; works ABOVE the numbered items below)

Daniel's v0.1 direction is in [docs/spec/v22-v0.1-milestone.md](docs/spec/v22-v0.1-milestone.md):
a fun, legible 50-year Ashkenaz 1066 loop, Jewish gameplay first. The Sukkot heartbeat runs
(2026-09-25 to 2026-09-28, branch `autonomous/sukkot-2026`, see CLAUDE.md "Overnight automation")
work this list top-down before the older numbered items.

**Daniel's instruction for this window (2026-09-25): iterate and LIVE-TEST, don't write detailed
specs he can't review.** The heartbeat has the PC to itself — it may launch, drive, and close CK3
freely. A BUILD item is done only once it has actually been played or probed live. When a build
needs a design choice, make the smallest reasonable one, write it down in a few lines (commit
message or a short dated note in the relevant existing doc), and keep building — no new multi-page
spec docs. Markings: **BUILD** = implement + live-test; **DANIEL-REVIEW** = do not build; at most
short research bullets for when Daniel is back.

- **S0. BUILD/TEST — Clear the pending live regressions in one batched session.** Bet Din semicha
  guard + restitution cap (item 7), V18 Norman Conquest founding (dynasty tie), V20 starting
  pillars, V16 §8 open tests. Turns "source-fixed" into "verified". One pass, record results, move
  on — don't let it eat the window.
  **PARTIAL, 2026-09-26.** Two runs, logged in
  [docs/testing/2026-09-25-s0-regression-live-test-log.md](docs/testing/2026-09-25-s0-regression-live-test-log.md)
  and [docs/testing/2026-09-26-s0-s2-live-test-log.md](docs/testing/2026-09-26-s0-s2-live-test-log.md).
  - **V18 Norman Conquest founding + dynasty tie: VERIFIED PASS** (2026-09-25). Closes the item
    BLOCKERS.md left open after three failed mechanisms.
  - **Bet Din semicha guard: VERIFIED PASS** (2026-09-26), with a genuinely non-vacuous positive
    control this time.
  - **Bet Din restitution clamp: ROOT CAUSE FOUND, FIXED, AND VERIFIED LIVE, 2026-09-26
    (heartbeat 4)** —
    [log](docs/testing/2026-09-26-s0-restitution-and-s2-tooltip-log.md) §1. `kehillah_debug.108`
    returns CLAMP PASS / DEBIT PASS / CREDIT PASS against a low-gold accused (7 against an award
    capped at `medium_gold_value`), with zero `add_gold`/`pay_short_term_gold`/`Negative value`
    lines anywhere in a fresh boot. *Caveat:* this exercises the transfer primitive under the real
    clamp, not `kehillah_bet_din.0051`'s option-to-direction wiring — a genuine Silversmiths'
    Quarrel on a real docket is still the only end-to-end confirmation.
    `add_gold` is **additive only** and cannot go negative by any
    shape. The engine says so itself, in its own generated
    `logs/effects.log`: `add_gold` — "adds gold to a character"; `remove_short_term_gold` —
    "removes gold from a character"; `pay_short_term_gold` — "the scope character pays gold to the
    target character, `{ target = X gold = Y }`". A literal negative is rejected at **script-load
    validation**, a computed one at runtime, which is exactly why the 2026-09-25 clamp fix moved
    the error's timing without removing it and why `.103` found the probe characters holding gold
    exactly as script read it. **There was never an affordability check to outwit.** Vanilla uses
    `add_gold = -` zero times in `common/` or `events/`, against 849 `remove_short_term_gold` and
    925 `pay_short_term_gold`; this mod already used the correct primitives in six other places,
    and this one effect was the lone hand-rolled exception — which is why it was the lone site
    that errored. Both restitution branches now make one `pay_short_term_gold` call, zero-sum by
    construction rather than by two calls agreeing. The min/max cap stays, for a design reason
    now (a Bet Din should not order restitution beyond a litigant's means) rather than an engine
    one. **How it was finally caught:** the previous heartbeat's own `.108` probe used three
    *literal* negative `add_gold` calls and was rejected at script load before it ever ran,
    logging the answer instead of the measurement it was written to take (commit `fe8ba31`).
    **Tooling note: `ck3-tiger` does NOT flag `add_gold = -5`** — only the live game's load
    validation does, so clean tiger output was never evidence here.
  - **V20 starting pillars and the V16 §8 open tests: NOT YET COVERED.** Neither run reached
    them. Still open for a later heartbeat.
    **Do the V20 check AFTER the 2026-09-26 Worms-start fix, or it verifies the wrong number.**
    `kehillah_worms_developed_start_effect` had been a no-op above synagogue tier 1 —
    `add_domicile_building` *does* consult `can_construct`, contrary to that effect's own header,
    so tier 2 failed its Greatness gate (150) and tiers 3–5 cascaded off the missing tier 2. V20's
    day-three snapshot was therefore keeping its "opening pillars equal the full baseline" promise
    faithfully against a baseline missing four synagogue tiers. Fixed by lifting Greatness for the
    duration of the grant and restoring it immediately (commit `4267d36`).
    **VERIFIED LIVE 2026-09-26 (heartbeat 5) — PASS.**
    [log](docs/testing/2026-09-26-heartbeat5-live-test-log.md) §1.
    `kehillah_debug.111` on a fresh Worms start reports `SYNAGOGUE 5` plus all eight other
    buildings `PRESENT`, with **zero** `add_domicile_building` lines in `error.log` against a
    pre-fix symptom of four. Note recorded there: zero errors alone was *not* accepted as the
    pass, since a boot into any other community shows zero too — the positive `SYNAGOGUE 5`
    reading is what closes it.
    **This check also found a separate, previously unknown bug, now fixed (commit `9236d57`):**
    every new 1066 game opened with a spurious "The Community Frays" collapse warning on day one,
    because the first quarterly pulse (1066.9.16) consumed the pillars two days before day three
    wrote them (1066.9.18) — reading all three as 0.00, seeding all three bands as Crisis, and
    burning the five-year warning cooldown so a *genuine* early crisis would have gone unwarned.
    Fixed by guarding the consumers on a new `kehillah_pillars_are_live_trigger` and having the
    day-three snapshot seed the bands itself. See the log's §1a for why initializing earlier was
    rejected (this codebase already rejected it, for a reason that still holds) and why the
    obvious `kehillah_start_pillars_initialized_from_baseline` marker is a trap.
    **FIX VERIFIED 2026-09-27 (heartbeat 8) — PASS**,
    [log](docs/testing/2026-09-27-heartbeat8-live-test-log.md) §1. It needed no boot: heartbeat 7's
    usage limit left its CK3 process running overnight, and its logs held a complete fresh
    1066-Worms boot no session had read. Zero `below the Stability floor`, zero `firing the
    Stability warning`, zero `Community Frays` in a boot that demonstrably passed day three.
    Zero was *not* accepted on its own (the watch logs nothing on the healthy path, so silence
    would also mean "never ran") — the positive control is `seeded a band for a community that had
    none recorded` appearing 45 times, all at day three, i.e. 15 communities × 3 pillars each
    reporting no band on record, which the day-one pulse would have already written. Still
    unverified: that the watch fires when Stability is *genuinely* low — that is S1 criterion 2.
    Same logs also turned up a separate game-start `set_employer` error on the **Troyes** start
    (Rashi's, so S4's and S7's showcase character), now fixed — log §2.
    **"The V16 §8 open tests" is under-specified as an S0 bullet — corrected 2026-09-26.** Read
    against the spec, V16 §8 is **nine** separate live tests, not a mop-up: several need multiple
    boots (host succession *and* a county changing realm by conquest; a fresh Christian *and*
    Muslim start), one needs a save-migration fixture (§8.3), one is a performance measurement
    rather than a pass/fail (§8.6's registry scan at scale), and **§8.8 (armed-watch retinue)
    overlaps S12, which is DANIEL-REVIEW** — it should not be built or promised in player-facing
    text before he weighs in, so testing it now would be testing ahead of a design decision.
    Treat this bullet as a pointer to that list rather than as one task, and pick individual
    numbered items off it; don't let it sit at the top of S0 looking like a single afternoon.
- **S1. BUILD — Leave the Kehillah (ruler → landless adventurer), and Stability dissolution
  (V2 §4.4, Wave 4), sharing ONE teardown effect.** A voluntary decision ("Step Down and Take to
  the Road" or similar) and the Stability-floor collapse both call the same effect: narrate,
  `change_government` to `landless_adventurer_government`, followers travel on, legacy fragment of
  Greatness. Voluntary departure hands the community to an AI successor; dissolution ends the
  title. Mirror the founding path's verified teardown order in reverse. High crash-risk area: read
  the implementation doc §6/§8 and the founding-path notes first. Add a warning event one band
  above the floor so collapse is never a surprise. **Done when**, live: (1) the player steps down,
  plays on as an adventurer, and the community continues under an AI leader; (2) Stability forced
  to 0 via debug event shows the warning, then collapse, and the player plays on as an adventurer;
  (3) that adventurer can re-found a community; error.log clean of new errors throughout.
  **CRITERION 1 LIVE-TESTED 2026-09-27 (heartbeat 8) — HALF PASS, and it found the real bug.**
  [log](docs/testing/2026-09-27-heartbeat8-live-test-log.md) §6.
  - **The departing leader's half: PASS.** The decision is available with a named heir, taking it
    visibly works (adventurer decision list, changed portrait, vacated-office and realm-teardown
    notices), and `kehillah_debug.100` returns **six for six**: landless_adventurer government, a
    domicile (camp) exists, holds a primary title, that title is no longer a Kehillah title, the
    adventurer succession law is active, the banked-Greatness scratch variable was cleaned up.
  - **The community left behind: FAIL.** `kehillah_debug.113` reports the handover happened
    (`HOLDER IS NOT ROOT`) and then: `FAIL the new holder does NOT have the Kehillah government`
    and `FAIL the new holder has NO domicile -- the 15-25 day Game Over fuse, now pointed at an
    AI`. Criterion 1 requires "**and the community continues under an AI leader**". It does not.
  - **Same bug as S3(a), now confirmed — and it is SILENT.** `error.log` did not grow across that
    group at all and holds no error text for any of it. Only the mod's own probes catch it; "error.log
    is clean" has never been evidence that a succession worked.
  - **Criteria 2 (collapse) and 3 (re-founding) remain untested.**
  - **Criterion 1 is now a FULL LIVE PASS, 2026-09-27.** The successor-
    domicile cause was fixed with the smallest engine-proven mechanism:
    `kehillah_succession.0010` creates a temporary dynamic title with
    `government = kehillah_government`, which atomically makes the Jewish
    Quarter, restores the pre-existing community title as primary, then
    destroys the scaffold. This preserves the title-owned pillars and the
    recorded quarter state rather than copying either. A real Worms
    **Step Down and Take to the Road** handoff passed the successor
    government/domicile/primary-title breadcrumbs, all six departing-
    adventurer invariants, and the watched community's continued holder,
    domicile, and pillar state after further time; no new succession or
    `change_government` errors. [Log](docs/testing/2026-09-27-successor-quarter-live-test-log.md).
    The ordinary death/appointment route uses this same deferred event
    but remains explicitly untested after a separate clean CK3 process
    became unresponsive before it could accept New Game input.
- **S2. BUILD — Pillar transparency and impact.** State as of 2026-09-25 (read from code): bands
  only gate building tiers (Greatness, one Prosperity tier), courtier quality (Greatness), one
  Crisis-Stability random event, and map-view colour. There is no band-change notice, no ongoing
  effect from simply *being* in a band, and no "what the next band gives" text. Build exactly:
  1. **Per-band leader modifiers, 3 pillars × 5 bands**, applied/replaced on the quarterly tick
     (remove the old band's modifier when the band changes; Healthy = small or none). Starting
     proposal, verify every modifier key exists in vanilla 1.19 before using it: Prosperity →
     `monthly_income_mult` (about −20% / −10% / 0 / +10% / +20%); Stability → influence gain and
     stress gain (Crisis hurts, Flourishing helps); Greatness → `monthly_prestige_gain_mult` plus a
     Learning bonus at Flourishing/Legendary. Numbers in script_values so they're tunable.
  2. **Band-change notice.** Store each pillar's previous band on the title; when it changes on the
     tick, send the player a `send_interface_message` saying the pillar, old → new band, and what
     modifier or unlock was gained or lost. No notice if the band didn't change.
  3. **Next-band text.** In the existing pillar tooltip/breakdown (map view row and community-list
     tooltip), add one line per pillar: current band, points to the next band up, and what that
     band adds.
  4. **Debug harness:** a debug event that sets a chosen pillar to each band in turn, so every
     modifier and notice can be triggered on demand.
  **Done when**, live: for each pillar, pushing it up one band and down one band shows the notice,
  swaps the modifier on the leader's character sheet, and the tooltip names the next band —
  downscaled screenshots in the test log. ck3-tiger clean. No change to how pillars are
  *calculated* in this item; that's S10's job if the soak test finds problems.
  **DONE, 2026-09-26 (all four parts live-verified). Parts 1, 2 and 4 verified 2026-09-26**
  ([log](docs/testing/2026-09-26-s0-s2-live-test-log.md) §3): pushing all three pillars up a band
  and then down a band produced the notice both ways (a real "The Community's Prosperity Has
  Shifted" banner), and `kehillah_debug.102` confirms exactly one band modifier per pillar
  afterwards with no stale leftovers from the previous band. **Part 3 (next-band text) is built and
  wired but NOT yet confirmed rendering** — it lives in `KehillahBdNextBand{Prosperity,Stability,
  Greatness}`, called from `KEHILLAH_BD_*_TOOLTIP` (`localization/english/
  kehillah_breakdown_l_english.yml:95-97`), which `gui/kehillah_community_map_view.gui:578,817`
  uses for the map-view widget's pillar rows. A 2026-09-26 tester reported it as dead code after
  hovering the *community-list interaction's* tooltip instead — the wrong surface, corrected in
  that log's §4.
  **S2 IS NOW COMPLETE — part 3 VERIFIED LIVE 2026-09-26 (heartbeat 5)**,
  [log](docs/testing/2026-09-26-heartbeat5-live-test-log.md) §2. All three pillar tooltips name
  the correct next band with the exact right number, measured against `kehillah_debug.111`'s
  independently-computed figures rather than against a tester's expectation: Prosperity 255
  (Strained) → "145 more to Healthy", Stability 369 (Strained) → "31 more to Healthy", Greatness
  459 (Healthy) → "241 more to Flourishing". `error.log` growth **+0 lines** on each of the three
  hovers, against the old ~2,000 lines/second, and process working set *fell* across the hovers.
  Worth keeping in mind for future checks of this kind: as originally briefed this test would have
  been taken at game start, where all three pillars are 0 and the tooltip renders its
  `always = yes` fallback — the very branch that produced the original wrong text. It was
  redirected mid-run to advance past day three first, and that redirection is what also turned up
  the day-one collapse-warning bug recorded under S0.
  **Part 3 history, 2026-09-26 (heartbeat 4)** —
  [log](docs/testing/2026-09-26-s0-restitution-and-s2-tooltip-log.md) §4. The correct surface was
  finally hovered. The line **does render** (so it was never dead code), but it rendered *wrong*
  — "0 more to Strained" on a community not in Crisis — and spammed `error.log` at roughly
  **2,000 lines/second** while hovered: 288 lines → 378,909 across three hovers, and ~2.2GB →
  ~5.1GB of process memory. One cause for both: the code was written for character scope and
  hopped back to the title with `primary_title = { var:... }`, but the pillar variables live on
  the **title** (implementation doc §10). Where that hop missed, the guarded custom-loc branches
  fell through to their `always = yes` fallback (the Strained line) while the *unguarded* script
  value threw every frame and clamped to 0. Now fixed by matching the sibling that always worked
  in this same widget, `[Title.Custom('KehillahProsperityScore')]`: `type = landed_title`, direct
  reads, `has_variable` on every branch, and all 15 loc call sites moved off `Title.GetHolder.*`.
  **Source-fixed and ck3-tiger clean; the re-hover to confirm the correct band name AND a quiet
  `error.log` is still outstanding.** Part 3 stays PARTIAL until then.
- **S3. BUILD — Succession hardening.** (a) Root-cause the recurring non-fatal `change_government`
  "illegal government" error on appointment succession (implementation doc, 2026-09-23 addition).
  (b) Live-verify that an officer with a better score beats a family heir (the long-open
  holder_court_position re-test, see "CORRECTED 2026-09-07" below). (c) Succession of a *founded*
  community (never tested). (d) Give the player a real role in choosing a successor — smallest
  workable version of V3 / iteration notes §4: an interaction "Endorse as Successor" on one
  eligible courtier (one at a time, adds a fixed score in `kehillah_leadership.txt`, shown in the
  succession candidate tooltip). **Done when**: (a) is fixed or its cause documented with
  evidence; (b), (c), (d) each observed in a live console-kill succession.
  **BUILT 2026-09-26, live test in flight.** (a) is deliberately *instrumented* rather than
  blind-fixed for the third time: `kehillah_trace_title_gain_effect`
  (`common/scripted_effects/kehillah_succession_effects.txt`, armed by `kehillah_debug.104`) logs
  whether the just-gained title is yet visible to `any_held_title` at the instant `on_title_gain`
  fires — which is `can_get_government`'s entire predicate — and
  `kehillah_on_title_gain` now guards the inline `change_government` with that same predicate,
  deferring to `kehillah_succession.0010` a day later when it would fail. That event logs its own
  verdict, so one live succession settles the cause and validates or refutes the guard at once.
  (d) is built: `kehillah_endorse_successor_interaction` writes
  `kehillah_var_endorsed_successor` on the community title and
  `kehillah_leadership.txt` adds `kehillah_endorsement_score_value` (30) to that one candidate.
  (b) and (c) still need the live observation.
  **(a) IS ANSWERED, 2026-09-27 (heartbeat 8) — cause CONFIRMED, deferral REFUTED, deliberately
  NOT patched.** [log](docs/testing/2026-09-27-heartbeat8-live-test-log.md) §6. A real voluntary
  step-down ran the exact path. Three findings, in order:
  1. **The `exists = domicile` gate works.** Zero `illegal government` and zero
     `change_government` errors anywhere in the boot, on the path that produced that error on
     2026-09-06, 09-20, 09-23 and in heartbeat 6. Four sessions of a recurring error, silenced.
  2. **The cause is the domicile, stated by the instrumentation rather than inferred.**
     `kehillah_succession.0010` one day later: *"the new leader STILL has NO domicile one day after
     title gain -- deferring longer would not help either"* and *"STILL cannot get the kehillah
     government a day later -- root holds a landless title but has NO domicile, so the engine has
     nowhere to put a kehillah_quarter."* `kehillah_government.txt:117` declares
     `domicile_type = kehillah_quarter`; nothing on the handover path gives the successor one.
     It was never a timing problem — which is why two rewrites aimed at timing both missed.
  3. **So the one-day deferral is refuted as a fix.** Waiting cannot help; nothing is in flight to
     wait for. Silencing the error also did not fix the succession — see S1 above for what the
     community is actually left in.
  **What makes it decidable now:** the *departing* leader's transition demonstrably DOES get a
  domicile, by dedicated code — `kehillah_departure_finish_effect` logs "leader has no domicile
  before the camp is created (expected)" → "created the wayfarer title" → "domicile exists after
  create". So creating a domicile at transition time is possible in script; the arriving heir just
  has no equivalent. **The remaining question is a design one — where does the successor's Jewish
  Quarter come from — and it is the top item for the next heartbeat.** Do not attempt a fifth blind
  fix: read implementation doc §6/§8 and the founding path first, and live-test any change on a
  real step-down.
  **FIXED AND LIVE-VERIFIED ON THE VOLUNTARY HANDOFF, 2026-09-27.** The
  missing domicile is now provisioned in `kehillah_succession.0010` by a
  temporary `create_adventurer_title` with `government =
  kehillah_government`, then the real community title is restored as
  primary and the temporary title is destroyed. This is the same
  engine primitive already live-proven by the founding path; no new
  timing guess or post-hoc `change_government` call is involved. The
  live handoff retained the community title's pillars and restored its
  recorded buildings. S3(b), (c), and (d) still need their own live
  observations; ordinary death/appointment is also still a worthwhile
  regression once CK3 accepts a new game.
- **S4. BUILD — Chief Rabbi: search like "Find a Physician", or serve yourself.** (Daniel,
  2026-09-25.) Build exactly:
  (1) **"Seek a Chief Rabbi" decision, modelled on vanilla's physician recruitment** (the
  `hire_physician_decision` item in `game/common/decisions/90_minor_decisions.txt`, which opens
  event `health.3001` offering candidates at skill tiers and gold costs, with a cooldown flag —
  copy that shape). Shown when the Chief Rabbi seat is empty and the Beit Midrash unlock exists.
  The event offers ~3 candidates: where possible, **real existing rabbis** (Jewish, rabbi-eligible
  under the existing gender/rabbi gates, not a community leader, preferring other communities'
  courts and landless scholars; Learning-ranked, cost scaled by Learning and by the gap between
  their community's Greatness and yours), padded with generated candidates at low/mid/high tiers
  if too few real ones exist. On choosing: move to your court and appoint to
  `chief_rabbi_kehillah_position`. AI communities with an empty seat use the same decision
  (`ai_chance`).
  (2) **The leader as their own Chief Rabbi.** A ruler can't hold a court position in their own
  court, so model it as an explicit toggle decision, "Serve as the Community's Rabbi": available
  when the leader has the rabbi trait and Learning ≥ a script_value threshold (~14 — **corrected
  2026-09-26: the build chose 12**, `kehillah_serve_as_rabbi_learning_threshold`, and Rashi's
  history was pinned to `learning = 12` to clear it exactly; read 12, not 14), and no rabbi
  is appointed. While active (character flag), every consumer of the Chief Rabbi seat — the pillar
  contribution in `kehillah_breakdown_values.txt`/`kehillah_scripted_effects.txt` and the dispute
  events in `kehillah_dispute_events.txt` — reads "the appointed Chief Rabbi, or the leader if
  serving". Do this through ONE new scripted trigger/value pair used at every site, not per-site
  special cases. Small drawback, so it's a choice (e.g. a stress or influence-gain cost for doing
  two jobs); appointing a rabbi ends the toggle. **Rashi starts the game serving as Troyes's own
  Chief Rabbi** (Daniel, 2026-09-25): `kehillah_setup_troyes_start_effect` turns the toggle on for
  him, and Troyes starts with no separately appointed rabbi. Check his actual in-game Learning and
  set the threshold so he qualifies; if the drawback makes his start feel punishing, soften it for
  him or overall and note it. He is also the Scholar in S7's bookmark, so this is his opening state
  there too.
  (3) One flavour event, "your student has been called to X": a rabbi you trained is recruited by
  another community's search; small Greatness gain for you.
  **Done when**, live: the player recruits a real rabbi from another community through the search
  event; Rashi begins a new 1066 game as Troyes's own Chief Rabbi and the breakdown tooltip shows
  his contribution; an AI community fills an empty seat.
  **ALL THREE PARTS BUILT 2026-09-26. (1) AND (2) VERIFIED LIVE 2026-09-27 (heartbeat 8); (3)
  STILL UNTESTED.** [log](docs/testing/2026-09-27-heartbeat8-live-test-log.md) §4-5.
  - **(1) "Seek a Chief Rabbi" — PASS, end to end.** The decision showed un-greyed, and the event
    "Word Comes Back" offered three candidates at real Learning/cost tiers: Ulla (16 Learning, 84
    gold), **Feivel Yitzhaki, "Son of Rav Shlomo"** (13, 72), Shimshon Horowitz (3, 32). Feivel was
    chosen deliberately as the one identifiable as a **real rabbi from a real other community**
    (Rav Shlomo is Rashi, at Troyes) — a generated-candidate pick would have satisfied the item
    vacuously. Afterwards: `SEAT FILLED`, `ACTING RABBI YES`, and `TOGGLE OFF` — **the appointed
    rabbi displaced the serving leader, which is S4's own "the appointed rabbi always wins" rule
    observed rather than assumed.**
  - **(2) Rashi as Troyes's own Chief Rabbi — PASS**, with no `CONTRADICTION` line. That silence is
    the load-bearing part: all four consumer sites read
    `kehillah_has_acting_chief_rabbi_trigger`, so the trigger disagreeing with the seat and the
    toggle would break every one of them at once.
  - **(3) is now the cheapest remaining S4 item and was reachable in that very run** — Feivel
    leaving Troyes should have fired `kehillah_rabbi_search.0002` at Rashi 3-10 days later. Nobody
    looked; the session had moved on. Pick it up in the next boot.
  - **(3) built 2026-09-26 (heartbeat 4).** `kehillah_install_chief_rabbi_effect` notes the
    rabbi's old liege *before* `add_courtier` moves them (afterwards the link is gone), and if
    that liege was a **different Kehillah**, fires `kehillah_rabbi_search.0002` to them 3–10 days
    later. Hiring a stranger, a landless scholar or some bishop's courtier fires nothing. The
    losing community *gains* Greatness (`kehillah_rabbi_departed_greatness_gain` = 6, against 10
    for hiring) — a community whose scholars are wanted elsewhere has exactly the reputation
    Greatness measures, and its real loss is already priced in without help, since the empty seat
    stops contributing that same tick. The two figures differ on purpose so two AI communities
    can't pump each other's Greatness by passing one rabbi back and forth.
  - **The live-test blocker on (1) is now cleared: `kehillah_debug.110`** grants the Beit Midrash
    (which is what gates the seat, via `has_domicile_parameter = kehillah_unlocks_chief_rabbi`),
    clears the search cooldown, and reports the seat/toggle state — including whether the shared
    `kehillah_has_acting_chief_rabbi_trigger` agrees with the seat's actual state, which is the
    load-bearing check on part (2), since all four consumer sites were rewired onto that one
    trigger.
  - (2) is built through one shared trio, as this item demands:
    `kehillah_has_acting_chief_rabbi_trigger`, `kehillah_acting_chief_rabbi_learning_value` and
    `kehillah_save_acting_chief_rabbi_effect`. All four previous call sites were rewired (the
    pillar value, the breakdown custom-loc row, the dispute-scope effect, both dispute events'
    Chief-Rabbi option gates). Toggle: `kehillah_serve_as_rabbi_decision`, drawback is stress
    (Influence is retired from this government, so an influence cost would cost nothing).
    Rashi now has an explicit `learning = 12` in `history/characters/troyes_1066.txt` so his
    documented starting state is deterministic rather than a stat roll.
  - (1) is built as `kehillah_seek_chief_rabbi_decision` →
    `events/kehillah_rabbi_search_events.txt`, on vanilla's physician-recruitment shape, with the
    candidate pool walked out of `kehillah_registered_communities` (real rabbis in real courts)
    and generated candidates only as a thin-pool fallback. Gated on the Beit Midrash, because
    that is what gates the court position itself.
  - Live-testing (1) needs a community that has actually built the Beit Midrash — a debug probe
    to reach that state is the missing piece for the next heartbeat.
- **S4b. BUILD — Chief Rabbi coherence pass.** (Daniel, 2026-09-27, interactive session — an
  unlisted item added above the remaining numbered ones because it is a correctness complaint
  about shipped S4/S5 content, not new scope.) His report, verbatim in substance: *"you can
  currently serve as chief rabbi and have an assigned chief rabbi"*; the office should only be
  available if you are not already the chief rabbi, and *"if there's already a chief rabbi, maybe
  you can replace him with yourself with the decision"*; *"chief rabbis should be the ones who
  preside over bet din conferences"*; and responsa should be *"gated on rabbi trait (with
  increased likelihood to target a player)"*.

  **BUILT 2026-09-27, `ck3-tiger`-clean, NOT YET LIVE-TESTED.** Four changes:
  - **The office and the seat are mutually exclusive, asymmetrically.** Appointment is refused
    while the leader holds the rabbinate (`chief_rabbi_kehillah_position`'s `valid_position`, plus
    `kehillah_seek_chief_rabbi_decision` greyed out so the search can't run for a prize that
    cannot be seated). The decision, in the other direction, **deposes** a sitting Chief Rabbi
    (`kehillah_replace_appointed_rabbi_effect`) at the cost of the ordinary
    `revoked_court_position_opinion`. The leader's own intent wins over the appointment system,
    never the reverse. The gate needed a new trigger,
    `kehillah_has_taken_up_rabbinate_trigger` — the existing
    `kehillah_serving_as_own_rabbi_trigger` yields to an appointed rabbi by design and so can
    never block one; its own header records why.
  - **The Chief Rabbi presides.** A Bet Din Conference cannot be convened without an acting Chief
    Rabbi by either route, and whoever that is is bound as Av Beit Din
    (`kehillah_bet_din_av_beit_din`, set in `kehillah_bet_din_open_docket_effect` through the
    shared S4(2) resolver — its sixth consumer site). **All 14 host-bench skill checks across the
    six cases now read the Av Beit Din's skill, not the convening leader's**, via
    `scope:kehillah_av_beit_din`. The two co-judge seats are untouched and still answer for
    themselves. Design consequence worth knowing: appointing a brilliant rabbi now genuinely
    decides your dockets, and a leader who would rather be the one judging takes the office
    himself — which is what ties this bullet to the one above.
  - **Responsa need semicha.** `kehillah_responsa_answerer_is_rabbi_trigger`, in lockstep with
    `kehillah_responsa_answerer_learning_value`'s two branches. Learning alone was the whole gate
    before, so a well-read leader with no semicha received she'elot addressed to a posek.
  - **The player is written to more often.** `chance_of_no_event` costs an AI 40% of its rolls
    (~33%/yr against the player's 55%). Done that way because `chance_to_happen` takes a literal
    only; `chance_of_no_event` takes a script value.

  Probes: `kehillah_debug.118` (read-only state, meant to be read alongside `.115`) and
  `kehillah_debug.119` (exercises the replacement path end to end and asserts seat/toggle/opinion).

  **Relation to `docs/spec/v23-responsa-network-and-precedent.md`**, written the same day by a
  parallel heartbeat run: V23 proposes retiring this automatic pulse as the *player-facing*
  responsa loop, keeping it at most as "a passive, infrequent incoming letter ... for an
  established scholar". The semicha gate and the player bias are exactly what that description
  wants, and cost nothing if V23 lands — they harden the prototype in the meantime rather than
  building against it. V23's own dependency note ("the office redesign must settle how a leader
  chooses to act as Rabbi, Shtadlan, or Gabbai") is the part this item moves: the leader's choice
  to act as Rabbi is now exclusive and reversible, which is the precondition V23 names.

  **That wart is fixed** — see S4c below, same day. It read: the office's
  `on_court_position_revoked` strips `kehillah_rabbi_trait`, so a rabbi dismissed by the
  replacement path loses his semicha even if he arrived holding it.

  **Open for a live pass:** whether the preside gate is too tight in practice. It thins the pool
  of communities that can host, and hosting is how a leader without semicha gets it
  (`kehillah_bet_din_grant_rabbi_trait_effect`). AI leaders take the serve-as-rabbi decision at
  `base = 100` and three historical leaders ship with the trait, so the pool should not go empty —
  but that is reasoning, not an observation. Watch it in the S10 soak run.
  **S4b LIVE-VERIFIED 2026-09-28 -- PASS.** [Log](docs/testing/2026-09-28-heartbeat-s4bcd-s5-live-test-log.md) sections 1 and 4. `kehillah_debug.119`
  returns five for five on the replacement path: `SEAT CLEARED PASS`, `TOGGLE EFFECTIVE PASS`,
  `OPINION PASS`, `SEMICHA PERMANENT PASS`, `PRESIDE GATE PASS`. The semicha assertion was **added
  for this run** -- `.119` exercised the replacement path but had never looked at the deposed
  rabbi's trait, and that path is exactly the site whose teardown hooks used to strip it. Mutual
  exclusion (`EXCLUSION PASS`) and the responsa semicha gate also read correctly.
  **The preside-gate question is partly answered, and the answer is worth knowing: the gate is
  visibly CLOSED on an untouched Worms start** (`PRESIDE GATE BLOCKED` -- no appointed rabbi, and
  the leader has not taken the office). That is the rule working rather than a bug, but it means a
  fresh community cannot convene a Bet Din until it settles its rabbinate. Not too tight here (the
  seat is trivially fillable, see S4c), but a *young* community is still the untested case.
- **S4c. BUILD — Semicha is permanent; the Chief Rabbi is not a building unlock.** (Daniel,
  2026-09-27, same session as S4b.) *"Let's not strip rabbi traits on removing a chief rabbi"* and
  *"make it so that the chief rabbi isn't gated by the bet midrash, and a community can always have
  one."*

  **BUILT 2026-09-27, `ck3-tiger`-clean, NOT YET LIVE-TESTED.**
  - **Semicha is permanent.** `chief_rabbi_kehillah_position`'s three teardown hooks
    (`on_court_position_revoked` / `_invalidated` / `_vacated`, each removing
    `kehillah_rabbi_trait`) are gone; the trait is granted on receipt and kept. It was making the
    trait a badge of current employment: S4b's replacement path unmade the other man's ordination,
    and a community whose beit midrash fell down unmade its rabbi. Semicha is not a job title. Side
    benefit: a dismissed Chief Rabbi stays a candidate S4(1)'s search can find in another court,
    which is exactly what that pool is trying to populate.
  - **The Beit Midrash no longer gates the office**, in `valid_position` or on the search
    decision's `is_shown`. A rabbi is the first thing a Jewish community has, not a reward for
    having built a study hall, and with S4b gating the Bet Din on having an acting Chief Rabbi it
    was gating the entire court system on masonry. The `kehillah_unlocks_chief_rabbi` domicile
    parameter is still set by all three tiers but has no consumer — left as the hook for a future
    "has somewhere to STUDY" check, which is a different claim. The Beit Midrash keeps Learn Torah,
    the library tiers and its Greatness contribution: it is a multiplier on scholarship now, not
    the permission slip. **The Treasurer still gates on the Countinghouse, deliberately** — the
    rule is now "gate when the building IS the work", and a treasurer with no chest has no work
    where a rabbi with no study hall still teaches, rules and buries the dead.
    **S4c LIVE-VERIFIED 2026-09-28 -- PASS, both halves.** [Log](docs/testing/2026-09-28-heartbeat-s4bcd-s5-live-test-log.md) section 5. It needed a
    new probe, `kehillah_debug.121`, because **every community in the 1066 setup starts with a Beit
    Midrash -- so nothing in ordinary play reaches the state S4c is about.** The probe tests the
    claim in the hard direction: demolish all three tiers, prove the demolition landed
    (`STRIP PASS`, checked on the unlock parameter -- without that control a pass would equally be
    satisfied by a probe that removed nothing), and only then appoint. `UNGATED PASS`,
    `SEMICHA GRANTED PASS`, `PRESIDE GATE PASS`.
    **The second half is the one the probe cannot do itself:** `valid_position` re-evaluates on a
    monthly tick, so the session ran on to 1067.6.12 (about seven months) and `.118` re-read
    `ACTING RABBI BOUND`. The un-gating survives revalidation, not merely the moment of
    appointment. Semicha permanence is verified separately, under S4b above.
  - **Bug fixed in S4b itself, found while doing the above.** The co-judge ranking in
    `kehillah_bet_din_open_docket_effect` ran *before* the Av Beit Din was bound, and
    `kehillah_bet_din_eligible_judge_trigger` excludes only the host — so an **appointed** Chief
    Rabbi (a learned courtier, i.e. population 2 of that trigger) could be drawn into a co-judge
    seat as well as the presiding one, staffing a court of three with two people and counting his
    Learning twice in the tally. He is now resolved first and excluded from the pool. Note this
    slightly *tightens* turnout math, which matters for the frequency question below.
- **S4d. BUILD — Bet Din frequency, first tuning pass.** (Daniel, 2026-09-27: *"help me
  brainstorm how to increase the bet din frequency"*, then approved levers 1-4 of the five
  offered.) **BUILT 2026-09-27, `ck3-tiger`-clean, NOT YET LIVE-TESTED.**

  What was actually braking it, read from code rather than guessed: 16 communities spread across 13
  tagged minhag regions, so the only population that scores highly as a co-judge — same-region
  community leaders — is typically 0–2 people. The Rhineland (Worms/Speyer/Mainz/Cologne) and
  Provence (Narbonne/Béziers/Lunel) clusters were fine; **Baghdad has no same-region peer at all**
  and Toledo is close to it, so both depended on a Learning-16 courtier or a wandering adventurer
  turning up. On top of that, a hard 3-year per-host cooldown.

  1. **Cooldown 3 → 2 years** (`kehillah_bet_din_conference_cooldown_years`). The hard ceiling;
     nothing else matters until it moves. 2 not 1 because the guest-arrival window ahead of a
     docket is up to three months, and a leader at a Beit Din more often than not stops reading as
     a leader who sometimes holds court. One number if still too rare.
  2. **Outside-scholar bar 16 → 12** (`kehillah_bet_din_scholar_guest_learning_threshold`). That
     number was set as a *prestige* bar ("a renowned scholar, not merely a capable one") but was
     doing duty as the *eligibility* bar in the shared judge trigger's population 2. 12 is what the
     cases themselves treat as a genuinely learned judge, so the feature now means one thing by it.
  3. **The host's own household can sit as dayanim**, at a new lower bar
     `kehillah_bet_din_local_dayan_learning_threshold = 8`, or on holding `kehillah_rabbi_trait` at
     any Learning. A Beit Din of three was normally three local men; requiring every seat but the
     host's to come from outside structured a routine communal court as a diplomatic summit.
     Implemented as population 4 of `kehillah_bet_din_eligible_judge_trigger` **and** a matching
     widening of `kehillah_bet_din_invite_rule_jewish_courtiers` — both, because a man the invite
     rules never offer a seat to never becomes an attendee and so can never be ranked into one,
     however eligible the trigger thinks he is. Pairs with S4c: semicha is permanent now, so a
     community accumulates eligible dayanim over a career instead of losing them.
  4. **`max_guests` 6 → 8.** This *replaces* the fourth lever as originally proposed, which was to
     halve the session length. **That proposal was wrong**: it read
     `kehillah_bet_din_case_phase_days = 30` as the pace of a case and concluded a session occupied
     the host ~90 days. It is a hang guard for an unanswered popup; a real docket runs about three
     weeks (`2 * kehillah_bet_din_case_step_days + 1` per phase). That value's comment now says so
     explicitly. What actually limits how often a Bet Din *happens* rather than is *attempted* is
     turnout — a session with fewer than two eligible attendees is invalidated outright — so with
     the invite pool widened by levers 2 and 3, six slots had become the binding constraint on it.

  Probe: `kehillah_debug.120`, read-only, reports the available co-judge count, the region-leader
  and own-household populations separately, both bars, the cooldown state and the S4b preside gate.
  The levers are otherwise invisible until a session runs or fails quorum months later.

  **S4d LIVE-PROBED 2026-09-28 -- PASS on a healthy region; the Baghdad question is untouched.**
  [Log](docs/testing/2026-09-28-heartbeat-s4bcd-s5-live-test-log.md) section 1. `kehillah_debug.120` on Worms: **co-judge count 30** against the
  invalidation floor of 2, region leaders 5, own household 5, off cooldown, both bars reading 12
  and 8 as set. Worms is the best case (the Rhineland cluster), so this shows the four levers did
  not break a healthy region and that this one has room to spare -- **it says nothing about Baghdad
  or Toledo, which is what the frequency problem was actually about.** Those two want the same
  probe, and a community with no same-minhag-region peer is the case that decides whether the
  unbuilt fifth lever is needed. Also recorded in the log because it is easy to misread later as a
  bug: an **appointed** rabbi is excluded from the co-judge count by design -- he presides, so he
  cannot also be one of the two judges beside the bench.

  **Open decision for Daniel, recorded not taken:** population 4 checks
  `kehillah_leadership_gender_eligible_trigger`, the hook every new leadership role in this mod goes
  through; the three older populations never have, so women can already sit as co-judges today via
  populations 2 and 3. Making the trigger consistent — in either direction — is one line, but it is
  a design call and not a tuning one, so it was not taken inside a tuning pass.

  **Not built, offered and deliberately left for review:** the fifth lever (adjacent-region or
  distance fallback when the home region cannot field a panel, which is the structural fix for
  Baghdad and Toledo rather than a probabilistic one), and the larger idea this conversation
  actually pointed at — **a second, smaller local Beit Din that is not an activity at all** (a 2–4
  event chain, own court, no travel, Chief Rabbi presiding, cooldown in months), fed by a **docket
  that accumulates real pending business** (disputes, semicha requests, agunah cases) so that the
  Chief Rabbi *asks permission to convene* when it fills. Frequency would then track how eventful
  the community is instead of a flat timer, and the officer would behave like an agent rather than a
  stat block. Also unbuilt: a landed or gentile host ruler convening a court for the Jews of his
  realm (S9a/Track B territory, roughly doubles who can start one).
- **S5. BUILD — Responsa.** Build exactly: an on_action pulse (roughly one question every 1-2
  years for a leader or Chief Rabbi with Learning ≥ ~12) firing an event where a named leader of
  another real community sends a question (start with 6 question texts, halakhic/communal flavour,
  no invented historical attributions). Three options (lenient / stringent / send to a greater
  authority), each a Learning-tiered check affecting Greatness, opinion with the asker, and a
  small effect on the asking community's Stability. A title counter `kehillah_responsa_count`,
  shown in the standing/map-view tooltip; at 10 answered, a decision to compile them into a book
  via the existing book system. **Done when**, live: the debug-fired event resolves all three
  options, the counter increments and displays, and the compile decision appears at the
  threshold.
  **BUILT 2026-09-27 (heartbeat 8), ck3-tiger clean, NOT YET LIVE-TESTED.** Files:
  `events/kehillah_responsa_events.txt` (one event, six questions — see its header for why one and
  not six), `common/scripted_effects/kehillah_responsa_effects.txt`,
  `common/decisions/kehillah_responsa_decisions.txt`,
  `common/customizable_localization/kehillah_responsa_custom_loc.txt`,
  `localization/english/kehillah_responsa_l_english.yml`, plus a `RESPONSA` section in
  `kehillah_script_values.txt`, three triggers, one opinion modifier, and the pulse in
  `kehillah_on_actions.txt`. Harness: **`kehillah_debug.116`** (reports every gate, states the tier
  it EXPECTS before the roll, then fires the event) and **`kehillah_debug.117`** (sets the counter
  to *exactly* the compile threshold, so the `>=` boundary itself is tested, not a comfortable
  margin above it). Run files ready in `run/`: `s5_responsa_state.txt`,
  `s5_responsa_arm_compile.txt`, `s5_responsa_readback.txt`.
  Three design choices recorded in the commit and the file headers rather than decided silently:
  the deferral is **not** Learning-tiered (a deferral is not an exercise of skill, and tiering it
  would mean a learned person defers *better*), only rulings increment the counter (a question
  passed along is not a responsum of yours), and the counter lives on the **title** because under
  this government the next leader need not be your son. The compile decision reuses the existing
  book system — genre `flag:talmudics`, tally 4/answer, which puts ten responsa at the book
  system's middle (famed) tier and fourteen at illustrious, checked against its actual cuts.
  **S5 LIVE-VERIFIED 2026-09-28 -- PASS on every criterion this item names.** [Log](docs/testing/2026-09-28-heartbeat-s4bcd-s5-live-test-log.md)
  sections 2 and 3.
  - **All three options resolve, and the counter reads exactly 2.** That last number is the
    load-bearing one: a deferral is deliberately not a responsum of yours, so three firings
    answered with lenient / stringent / defer must leave 2 on the books. They did.
  - **The tier tooltips agree with an independently computed figure**, not with a tester's
    expectation -- `.116` states the expected tier *before* the roll, and all three firings
    reported `EXPECT GREAT` against tooltips showing the great-tier text.
  - **The Greatness arithmetic was traced, not assumed:** 487 -> 501 (+14 great) -> 515 (+14 great)
    -> 512 (-3 deferral penalty).
  - **"Gather the Responsa" appears at exactly the threshold and produces a book.** `.117` sets the
    counter to exactly 10 rather than to a comfortable margin, so the `>=` boundary itself is what
    was tested. Taking it produced the artifact, reset the counter, set volumes to 1, and paid the
    famed-tier +80 Greatness (base 60 + 20 for a tally of 40 clearing the famed cut of 30) --
    computed independently and matched exactly.
  - **Two real bugs surfaced here, both in the shipped BOOK system rather than in S5**, and both
    fixed the same day. (1) **Every book this mod has ever produced came out masterwork**: eight
    tier reads inside `scope:newly_created_artifact` asked the *artifact* for a character variable,
    so all eight fell through to their masterwork `else`. The reward arithmetic reads the same
    variable in character scope and was always right, which is exactly why this survived a live
    test -- the numbers matched and nobody looked at the artifact. (2) **Compiling grew error.log by
    ~250,000 lines in one second**: a decision's effect block is evaluated to build its tooltip, and
    `set_variable` writes nothing in that pass, so calling `kehillah_book_complete_effect` inline
    right after setting the variables it reads threw on every rebuild frame (1,853 rebuilds x 9 read
    sites). Moved into a hidden `kehillah_responsa.0002` at `days = 0`. **The rule worth carrying
    forward: never write a variable and read it back in the same decision effect.** Log sections 6-8
    have the full account, including why `ck3-tiger` cannot catch either.
  - **Design change made during the run:** `kehillah_responsa_learning_threshold` lowered 12 -> 8.
    The gate was 12 and `kehillah_responsa_learning_good` is 12, so the gate admitted nobody who
    could land *below* the good cut -- the whole POOR tier, the only outcome where answering costs
    you standing, was unreachable script. 8 is `kehillah_bet_din_local_dayan_learning_threshold`,
    S4d's own bar for a real judge. Log section 9.
  - **Still untested:** the POOR and GOOD tiers (reachable now, but the Worms leader has Learning 32
    so every firing landed GREAT -- needs a low-Learning answerer, and it is the cheapest thing left
    on S5); and the yearly `on_action` pulse firing **on its own**, together with S4b's 40%
    against-the-AI bias. Every firing in this run was armed and fired by probe.
- **2026-11-07: S6 REMOVED at Daniel's request; see the Near-term TODO note. The entry below
  is kept as history.**
- **S6. BUILD — Community goals.** Build exactly: a decision "Set the Community's Goal" (one active
  goal at a time, 10-year deadline, stored as title variables) offering 4 goals checked on the
  quarterly tick: **Build the Yeshiva** (the building exists at tier N), **A Name Among the
  Communities** (Greatness reaches Flourishing), **Secure Our Rights** (the charter's security or
  construction term improves), **A Daughter Community** (a new community is founded by one of
  your courtiers or dynasty — if that turns out hard to detect, swap in "Prosperity reaches
  Flourishing" and note it). Completion: a notice, a pillar reward, and a permanent title modifier
  or counter as legacy; missing the deadline: a small Stability loss. Active goal + progress shown
  in the standing tooltip. AI communities pick a goal at random, weighted by their weakest pillar.
  **Done when**, live: one goal is set, completed via debug state, the reward and legacy appear,
  and a failed deadline applies its penalty.
  **DONE — VERIFIED LIVE 2026-09-29**, [log](docs/testing/2026-09-29-s6-goals-live-test-log.md).
  The decision and goal-choice event render with real text; after setting "A Name Among the
  Communities", `.123` reports GOAL ACTIVE / DEADLINE RUNNING and the standing tooltip shows the
  goal and "268 more Greatness to Flourishing" (432 + 268 = the 700 threshold). `.124`: all six
  asserts PASS (Greatness 432 → 472, exactly the +40 reward; counter 0 → 1). `.125`: all four PASS
  (Stability 369 → 344, exactly −25; counter unmoved), and the failure toast was seen rendering. No
  new error.log lines from any goal file. One bug, in the debug probe only: `.123` read
  `kehillah_var_goals_completed` unguarded and threw three error lines on any community that had
  never completed a goal. Fixed the same day.
  Original build note: **BUILT 2026-09-28 (Sukkot heartbeat), `ck3-tiger` clean — 0 fatal, 0 error, 58 warnings, which
  is BELOW the standing 59-warning baseline and with nothing anchored on any file the build
  touches.** Files: `common/scripted_triggers/kehillah_goal_triggers.txt` (read its header first —
  it carries the design account), `common/scripted_effects/kehillah_goal_effects.txt`,
  `common/decisions/kehillah_goal_decisions.txt`, `events/kehillah_goal_events.txt`,
  `common/customizable_localization/kehillah_goal_custom_loc.txt`,
  `localization/english/kehillah_goal_l_english.yml`, plus two message types, a COMMUNITY GOALS
  block in `kehillah_script_values.txt`, the `KehillahBdGoal` row appended to
  `KEHILLAH_BD_STANDING_TOOLTIP`, one call in the quarterly pulse and one in the founding effect.
  - **The deadline is the ENGINE's, not a stored date.** `kehillah_var_goal_timer` is set with
    `years = kehillah_goal_deadline_years` and CK3 removes it on expiry, so "goal set, timer gone"
    IS the expired state. Nothing ticks and nothing compares dates. Vanilla's own
    `00_councillor_effects.txt:690` uses a script value in that same `years` field, so the tunable
    is not a guess.
  - **Three design choices recorded rather than made silently** (full reasoning in the commit and
    the file headers): the daughter-community goal detects **dynasty only** and is **pushed** from
    `kehillah_found_community_effect` rather than polled, because a founder is a landless
    adventurer by the founding decision's own gate and the link to whatever court they once sat in
    is gone by then — the same erasure S4(3) works around by reading the old liege *before*
    `add_courtier`; legacy is a **counter, not a title modifier** (S6 allows either); and AI
    weighting is **absolute, not relative** — each pillar against the Healthy band rather than
    against the other two, which is a shape this codebase uses everywhere instead of one it has
    never used.
  - Harness: `kehillah_debug.123` (read-only, and it reports which goals would be OFFERED, not
    only the one set), `.124` (completion path end to end) and `.125` (failure path). Both `.124`
    and `.125` assert the **arithmetic** — exactly pre-value plus the reward, exactly one more
    completed goal, exactly pre-value minus the penalty — so a reward applied twice fails here
    where a "did it go up" test would pass; `.125` additionally asserts the legacy counter does
    **not** move on a failure. Run files: `s6_goal_state.txt`, `s6_goal_complete.txt`,
    `s6_goal_fail.txt`.
  - **KNOWN LIMITATION, found by source-reading during the build and NOT a live finding: "Secure
    Our Rights" is currently unreachable by anything the player does.** The charter rungs it reads
    (`kehillah_charter_cache_security` / `_construction`) are written once, at charter
    establishment, from the host realm's Jewish Settlement Policy — and the only things that write
    that policy today are debug events 72-75. `tributary_contract_set_obligation_level` appears in
    exactly two files: the charter effects (all at establishment) and the debug events. So in
    ordinary play the rung changes only when the **host changes**, via
    `kehillah_maintain_host_charter_effect` re-pointing the charter after a conquest. **S9a, the
    very next item in this queue, is what makes the goal player-drivable**; the goal was left in
    rather than cut because its mechanism is sound and its dependency is one item away.
- **S7. BUILD — Bookmark with the three prototype characters.** A 1066 bookmark featuring the
  Scholar (Rashi of Troyes), the Shtadlan (a Sh'um or Cologne leader), and the Financier (a landless
  Jewish adventurer near Rouen, created for this). ck3-tiger checks bookmark portraits — a missing
  one crashes the game. Must boot and be selectable live.
  **DONE — VERIFIED LIVE 2026-09-29**, [log](docs/testing/2026-09-29-s9a-s7-live-test-log.md). The
  bookmark boots and lists all three with real text; Yosef starts as an adventurer ("The Rodom
  Traders", "mi-Rodom", 406 gold = 300 scripted + the vanilla adventurer treasury), Rashi as leader
  of the Kehillah of Troyes. One bug: the two new cards had no per-character background art
  (`VFSOpen Error ... _troyes_rashi.dds / _rodom_yosef.dds`), so they drew a flat colour; fixed
  with copies of Isaac's art as placeholders (the founder-test bookmark has the same gap, left
  alone). Marker positions still unjudged against terrain.
  Build note: **BUILT 2026-09-29, `ck3-tiger` 0 fatal / 0 error.** Rashi (9000201, leads
  Troyes) and a new, explicitly **invented** Financier — Yosef ben Menahem "mi-Rodom" (9000300,
  dynasty 9000060, `history/characters/rouen_1066.txt`), a landless adventurer whose company
  `d_kehillah_rodom` is set up exactly as vanilla's `d_laamp_wake` — were added to the existing
  `bm_1066_kehillah_worms` rather than a new bookmark, so its art is reused and Isaac is the
  Shtadlan. Placeholder portraits (same shape as the founder test's). +4 tiger warnings, all the
  same missing-portrait-art / missing-coat-of-arms kinds Isaac already has. **Deferred:** renaming
  the bookmark away from "The Kehillah of Worms" (its loc is in `kehillah_l_english.yml`, which
  had uncommitted parallel edits at the time); "Rodom" as Rouen's Hebrew name is marked TO VERIFY;
  bookmark `position`s are guesses a screenshot should correct.
- **S8. BUILD — The Financier path.** The S7 adventurer can take up the post-Conquest invitation and
  found an English community themselves (V18 currently founds them only as AI): after the Conquest
  resolves, the player adventurer gets an invitation event (accept → travel/found in London via the
  existing founding effect with an Encouraged-tier charter; decline → AI founding as now). Then one
  royal-finance loop: reuse the existing loan contract with the King of England as a repeat
  borrower (larger sums, royal favour as opinion + charter security) — no new finance system.
  **Done when**, live: the invitation appears for a player adventurer, accepting founds the
  community with the right charter, and a royal loan originates, accrues and repays.
  **PART A (the invitation) DONE — VERIFIED LIVE 2026-09-29**,
  [log](docs/testing/2026-09-29-s8a-london-invitation-live-test-log.md). As the S7 Financier:
  accepting founds "Kehillah of London" under the player (Kehillah government, Jewish Quarter in
  Middlesex, a host charter, England Encouraged) and it survived 46 days past founding with no
  Game Over; declining leaves the AI to found it; exactly one London either way, and the 60-day
  fallbacks found nothing pending afterwards. The first run found the invitation throwing ~15,600
  tooltip-preview errors while on screen — the Decline option called the AI founding effect
  directly, and CK3 dry-runs option effects for tooltips. Decline now hands off to `.0012` a day
  later; retest: zero errors. The fallback is scheduled on both king and invitee (an event does
  not fire on a dead character). Code: `kehillah_norman_conquest.0010`-`.0012`,
  `kehillah_norman_london_invitation_eligible_trigger`, probes `kehillah_debug.130`/`.131`.
  **PART B (royal loans) DONE — VERIFIED LIVE 2026-09-29 (S8 COMPLETE)**,
  [log](docs/testing/2026-09-29-s8b-royal-loans-live-test-log.md). Every three years the host of a
  player-founded London asks it for a loan (`kehillah_norman_conquest.0020`) through the ordinary
  loan contract at 2x principal; sealing it earns +20 decaying Royal Favour. Live: request offered,
  full challenge chain, gold −300 exactly, crown owes 390, FAVOUR PASS, on the debtor list, and the
  next yearly request correctly SKIPPED while the crown still owed. **Found and fixed on the way:**
  (1) every loan to an AI ruler defaulted at term by construction (the repay decision is player-only)
  — an AI borrower now repays at term when it can afford to, a change to every community's loans;
  (2) `kehillah_loan_contract`'s `valid_to_continue` was false for the whole negotiation, so the
  engine voided the contract mid-chain and the next stage silently never fired — every loan since
  the 2026-09-17 chain overhaul. Repayment at term then verified in a focused run: accrual +0.25 per
  pulse, `an AI borrower repaid at term`, lender gold +391 over the window (390 + ordinary income),
  CROWN OWES NOTHING. **Backlog:** a debtor who dies or is purged
  takes the debt with him — no repayment, no default, a stale debtors-list entry; whether an heir
  inherits a royal debt is a design question for Daniel. Deferred: the charter-security half of
  royal favour (needs subject-contract writes).
- **S9a. BUILD — Host-ruler settlement-policy decisions (non-Jewish player).** Two decisions, "Raise"
  and "Lower Jewish Settlement Policy" (one rung each, 5-year cooldown), writing the existing V16
  title variable. Raising: costs piety/clergy opinion, grants a notice to Jewish communities in the
  realm. Lowering: small piety gain, lost income expectation spelled out in the tooltip. **No AI use
  yet** (V17 wants event-led AI; that's with Daniel). **Done when**, live: a non-Jewish player moves
  the policy both ways and the Kehillah sees the notice and the changed charter outlook.
  **DONE — VERIFIED LIVE 2026-09-29**, [log](docs/testing/2026-09-29-s9a-s7-live-test-log.md). `.127`/`.128`
  RUNG PASS and COOLDOWN PASS in both directions (Allowed → Encouraged → Allowed → Discouraged), no
  STORAGE FAIL, the Discouraged floor holds (`SKIP`, no `FLOOR FAIL`), six communities under the
  Emperor each notified, and the Lowered notice rendered with real names. The ledger badge followed
  every step, and at Discouraged the charter line reads "Grandfathered rights exceed the current
  policy — charter review needed". Taken through the UI as the Emperor (`play` needs his INTERNAL
  id): real text, 100 Piety paid exactly (963 → 863), the chaplain's −15 shown, Lower blocked with
  the floor reason, the cooldown blocking both. Zero error.log lines from any S9a file. The
  chaplain's actual opinion breakdown was not hovered (tool outage) — tooltip-evidenced only.
  Build note: **BUILT 2026-09-29, `ck3-tiger` 0/0/59 (baseline).** Files:
  `common/decisions/kehillah_settlement_policy_decisions.txt` (header carries the design limits),
  `common/scripted_effects/kehillah_settlement_policy_effects.txt`, a values file, an opinion
  modifier, a loc file, two message types, `kehillah_policy_review_on_cooldown_trigger`. Choices
  made, smallest-reasonable: shown only to an **independent** non-Kehillah ruler (a vassal's title
  is never the one its communities read); the cooldown lives on the **realm title**, so a successor
  inherits it; **Lower stops at Discouraged** until S9b exists (Raise still climbs out of a
  debug-set Banned); piety cost and chaplain objection are waived for a Jewish ruler/chaplain.
  **Finding: the host draws no tribute from any charter today** (the contracts carry only
  subject-side modifiers), so "lost income" is honestly phrased as lost future settlement — a real
  host income stream is a design question for Daniel (V17 / S12). Harness: `kehillah_debug.126`
  (state), `.127` raise and `.128` lower through the real effects asserting exactly one rung plus
  cooldown plus "Allowed is stored as absence", `.129` clears the cooldown; run files
  `s9a_state/raise/lower/clear_cooldown.txt`, fired **as the Kehillah player** against its host so
  the notice lands on the player it is for. The decision UI itself needs a `play` switch to the
  host (the Emperor, for Worms).
- **S9b: BUILT 2026-10-12, not live-tested** ([v30](docs/spec/v30-expulsion-and-householders.md)).
  The ending is dissolution (Daniel's call), not "S1's departure path with followers and treasury
  share" as written below. The original item:
- **S9b. BUILD — Expulsion.** Lowering to Banned starts a warning event for every community in the
  realm, then after ~1-2 years an expulsion event with counterplay options (petition/bribe the
  ruler via the Shtadlan → chance to restore Discouraged; leave in good order → S1's departure
  path with followers and treasury share; stay illegally → Stability drain, later forced exit).
  Depends on S1. **Done when**, live: both the reprieve and the departure outcome have been played
  through with no errors in error.log.
- **S10. BUILD/TEST — 50-year soak test.** Debug event + observe run logging every community's
  pillars yearly at speed 5; run it (the PC is free), record drift / dead loops / runaway numbers,
  fix the worst findings.
- **S11. DANIEL-REVIEW — Friendliness toward Jews and the Crusades chain.** Top priorities for v0.1
  but design-heavy; to be designed with Daniel after Sukkot. Runs may only add short research
  bullets to V22 §5 (e.g. which vanilla 1.19 on_actions/GHW hooks exist for a crusade call and army
  movement). No spec docs, no builds. **Research bullets DONE, 2026-09-25 (heartbeat 2)** --
  V22 §5's new "Vanilla 1.19 hooks available for the Crusade chain" block: no
  "crusade declared" on_action exists, but `on_army_enter_province` does and vanilla's own
  `great_holy_war.0060` already uses it to spot a crusading host arriving. Nothing built.
- **S12. DANIEL-REVIEW — Host charter polish; community watch → landed military force (vassal or
  independent).** Short research bullets at most.

4. ~~**Quick-win UI**: expand the Take Stock decision into a real breakdown...~~ **CLOSED, 2026-09-23,
   per user decision — no longer needed.** `kehillah_view_standing_decision` itself was never built
   out (still a one-line `custom_tooltip` stub, confirmed by reading it) — but the actual need this
   item was chasing (see what's growing/shrinking a pillar and why) is now served by the map view's
   per-pillar contributor breakdown (v12/v13, `kehillah_breakdown_custom_loc.txt` +
   `kehillah_breakdown_l_english.yml`, live-verified) and the community-list interaction's own
   Stability/Prosperity/Greatness tooltips (v9). A dedicated Take Stock rewrite would be duplicating
   visibility that already exists elsewhere, not adding new visibility. If a future session still
   wants a decision-based breakdown specifically (rather than the map view), the
   `KehillahBd*`-prefixed customizable-loc lines already do the per-line work and can be reused
   directly — nothing here needs to be re-derived, just wired to a different call site.
5. **DONE, 2026-09-10 (research), then 2026-09-10 (v9 build on top of it).** GUI feasibility research
   pass: [docs/spec/gui-spike-community-list.md](docs/spec/gui-spike-community-list.md) — ended up
   reading different files than this item originally named (the user's own Military-pane idea
   narrowed the actual question, see the spike's §2), but answered the same "concrete, evidence-based
   plan for opening a window bound to scripted data" ask: no cross-file additive `.gui` mechanism
   exists (5,166 `blockoverride` uses surveyed, all same-instantiation fill-ins), so any new window
   means either reusing a screen already driven by script (an activity's guest list; a character
   interaction's target-search list) or a permanent fork of a vanilla `.gui` file. Built on top of
   that, [docs/spec/v9-community-list-ui.md](docs/spec/v9-community-list-ui.md) shipped a real
   map-wide community list: `kehillah_view_communities_interaction` (common/character_interactions/
   kehillah_character_interactions.txt) reuses vanilla's own character-interaction target-search
   screen (`vbox_character_list`/`portrait_base`), populated from `kehillah_registered_communities`
   via `populate_recipient_list`, with a per-candidate Stability/Prosperity/Greatness breakdown
   tooltip via the interaction's own `ai_accept` acceptance-breakdown row — zero vanilla `.gui` file
   touched. See that file's own header comment for the full mechanism verification (a real correction
   to v9's own assumed design: decisions cannot open interactions by script; there is no dedicated
   button, the interaction is reached via the ordinary right-click interaction menu, same as vanilla's
   own `offer_courtier_interaction`). **Not live-tested** — see that same header. This item's own
   original "own-community" and "map-wide" dashboard split (items 9/10 below) is effectively answered
   for the map-wide half by this build; a richer own-community dashboard (more than
   `kehillah_view_standing_decision` already shows) is still open.
6. **DONE, 2026-09-08. Regional/unified leadership**: see
   [docs/spec/v4-regional-communities-and-batei-din.md](docs/spec/v4-regional-communities-and-batei-din.md)
   for the design (a titular duchy-tier `d_kehillah_shum` grouping Worms/Speyer/Mainz by de jure
   nesting, no new government/succession construct in v1) and
   [docs/testing/2026-09-08-shum-live-test-log.md](docs/testing/2026-09-08-shum-live-test-log.md)
   for the live-test pass that closed it out — Speyer and Mainz exist as AI-run peer communities,
   the Greatness-gated "Convene the Bet Din of Sh'um" decision and its three-option takkanah event
   are live and confirmed working end to end (UI, gate, and the symmetric per-title effect at the
   raw-value level). This still doesn't resolve the "aggregate score for a dashboard" question —
   the spec deliberately sidesteps it by applying takkanah effects symmetrically per-title rather
   than defining a blended regional number — so the sort-primitive and aggregate-definition
   problems flagged here originally are still open for whenever a real dashboard needs them.
   **PER-COMMUNITY AGGREGATE NOW DEFINED, 2026-09-14** (user decision, mid-build on item 10):
   `kehillah_var_standing`, the arithmetic mean of the three pillars, maintained as a real title
   variable — see [docs/spec/v12-community-map-view.md](docs/spec/v12-community-map-view.md) §2.3
   for the definition, why it is the mean and not the sum (it shares the pillars' scale, so their
   band thresholds and `kehillah_pillar_at_least_trigger` apply to it unchanged), and where it is
   maintained. v4's own symmetric-per-title takkanah mechanism is unaffected and unchanged. The
   *regional* roll-up — several communities into one figure — is still genuinely open and needs its
   own spec; do not improvise one.
   **SUPERSEDED, 2026-09-08 — see item 7 below.** The 15-year single-ruling decision this item
   shipped is being replaced, not kept alongside its replacement.
7. **Bet Din Conference, Part 1 — BUILT, ck3-tiger-clean; live-tested PASS 2026-09-08, then
   REOPENED the same day by two structural bugs that pass missed (docket fired all at once, activity
   never ended). Fixed, and the fix itself LIVE-TESTED — PASS — 2026-09-24, see the "DOCKET LOOP
   FIX" paragraph below.**
   Redesigns item 6's takkanah decision into a travelled-to gathering activity (Hunt/Grand Wedding-
   scale, not a lighter travel-event chain), convened every 3 years instead of every 15, drawing 3
   hardcoded test cases from what will eventually be a large pool. Each case is ruled on by the
   three community leaders (player and AI) via a stat-tiered skill check, affecting Prosperity/
   Stability/Greatness; one test case can add a permanent tenet to the faith (Rabbeinu Gershom's
   herem against polygamy) — **confirmed live**: a `doctrine_polygamy` → `doctrine_monogamy` change
   on rabbinism's faith actually fires in a running game, not just on paper. The live-test pass
   itself found a real bug `ck3-tiger` structurally cannot catch — an unguarded `global_var` read in
   a chained `after` block, re-evaluated every tooltip-rebuild frame while hovering an option, that
   turned one clean failure into a ~28MB/minute error-log storm — fixed with `exists =` guards at 16
   sites. Full build record, the live-test account, and what's still open going into a fuller pass:
   [docs/spec/v5-bet-din-conference.md](docs/spec/v5-bet-din-conference.md) sections 8-9 and
   [docs/testing/2026-09-08-bet-din-conference-live-test-log.md](docs/testing/2026-09-08-bet-din-conference-live-test-log.md).
   **Travel confirmed too, same day, in a follow-up pass**: the real activity-hosting UI is F9 in
   the right-edge HUD strip (found by reading `gui/hud.gui` after direct exploration missed it — a
   nearby cup/goblet icon had been mistaken for it). F9 lists "The Bet Din Conference" alongside
   Hunt/Pilgrimage/University Visit; hosting it opens a real map planner (Worms selectable, Brussels
   correctly rejected as "not your Realm Capital") with two real "Co-Judge" portraits. Starting it
   and unpausing showed the phase go `Waiting` → `Engaged` after ~12 in-game days of real travel,
   with the docket opening on its own via the real `on_phase_active` — confirming the one thing v5
   §3 chose a full custom activity_type *for* genuinely works. One cosmetic bug found: the host
   dialog's title renders as a raw loc key, unfixed. No art assets exist yet either (4 missing-icon
   warnings, cosmetic only). The hundreds-of-cases content pass is Part 2, and
   doesn't start until a case-idea draft exists (see the backlog entry below).
   **DOCKET LOOP FIX, 2026-09-08 — NOT YET LIVE-TESTED, and it downgrades the "LIVE-TESTED: PASS"
   above.** Playing the build described above showed two structural bugs the live-test pass missed:
   the whole docket (all ten events) fired inside a single day, and the activity never ended,
   because nothing in the activity type ever called `progress_activity_phase_after` — the one thing
   that ends a phase in CK3. The pass missed both because it never followed a real hosted session
   past case 1; its console-driven half exercised the event chain but never the phase lifecycle.
   **Fixed**: the docket is now three predefined phases, one case each, each case **drawn at random
   from those the session has not heard yet** (so the draw-without-repeat machinery Part 2 wanted
   exists now — only its case *content* is still gated on the case-idea draft); events within a case
   are 3 days apart; a case's resolution ends its phase instead of summoning the next case; and the
   activity's own `on_complete` fires a rewritten closing event that reads a new **session score**
   (each case's verdict tier summed: great +2 / good +1 / poor −1) and pays out on a landmark /
   strong / adequate / failed tier. `ck3-tiger` clean (0 fatal, 0 error). Full account, including
   why the earlier pass missed this and what specifically still needs a live pass:
   [v5 spec section 11](docs/spec/v5-bet-din-conference.md).
   **LIVE-TESTED, 2026-09-24 — PASS.** Hosted for real, followed through all three cases to the
   close: correctly paced (not one-day mass-fire), phases advance one case at a time, random draw
   varies (and turned up two cases not documented in this doc — Part 2's pool has grown since this
   was last updated), and the docket closes exactly once with the activity actually ending. Full
   account in v5 §11's own status paragraph. **Two new, unrelated, single-fire bugs found in the
   process**: a missing `exists =` guard in `kehillah_bet_din_semicha_events.txt`, and an unguarded
   negative `add_gold` in the Silversmiths' Quarrel case resolution. **Source-fixed 2026-09-25,
   awaiting live regression:** the Semicha event now refuses a stale host-dependent offer, and
   restitution is capped at the accused's actual gold while preserving a matched transfer to the
   accuser. See `BLOCKERS.md`.
   **Design-only addendum, 2026-09-08**: [v5 spec section 10](docs/spec/v5-bet-din-conference.md)
   proposes widening the panel with up to 2 additional non-leader Jewish scholars, found via a
   `guest_invite_rules` search and scored on proximity/Learning/Piety/traits, each getting a real
   event (not folded into the tally) — raising a case's event count from 3 to up to 5. Not built;
   worth weighing before Part 2's case format locks in, since it changes per-case authoring cost.
8. **Wave 4** (dissolution) and **Wave 5** (community lifecycle: creation/destruction/migration),
   per [docs/spec/v2-pillar-economy-and-lifecycle.md](docs/spec/v2-pillar-economy-and-lifecycle.md)
   §8's build order. **Creation half of Wave 5 is now built and live-tested** (2026-09-19 onward):
   "Found a Jewish Community" (`kehillah_found_community_effect`,
   `common/scripted_effects/kehillah_found_community_effects.txt`) places a new landless title
   anywhere a landless adventurer stands, with AI eligibility enabled — see
   `docs/testing/2026-09-23-founder-path-cleanup-live-test-log.md` for the live-test PASS and the two
   real bugs it found and fixed. **Destruction and migration (dissolution, the actual rest of Wave 4
   and Wave 5) are still entirely unbuilt** — do not read the founding work above as having closed
   this item, only its creation half.
9. **Own-community GUI dashboard** — richer than `kehillah_view_standing_decision`'s current single
   desc block. Item 5's research has landed; this is now unblocked, just not built.
   **2026-10-12 UI polish:** the already-shipped HUD strip now shows each pillar's
   trend and a colored Roman tier (I–V), with a wider explicit background;
   exact scores and contributors remain on hover. **Verified live after
   the 2026-10-12 reboot:** the first rendering revealed a short background
   and displaced hover hitboxes; both were fixed with a fixed window/hbox
   layout. All three visible tiles and their matching breakdown hovers passed
   ([log](docs/testing/2026-10-12-pillar-hud-polish-live-check.md)).
   **Worth a second look now that item 4 is closed (2026-09-23) for the same underlying reason**:
   the map view (v12/v13) already shows your own community's row (highlighted) alongside everyone
   else's, with the same pillar/breakdown data this item wants. Not closed here unilaterally, since
   this item is specifically about a dedicated *own-community* view rather than "your row in the
   general list" — but if that distinction doesn't matter in practice, this may be another
   already-satisfied item, not a real gap.
10. **Map-wide/regional GUI dashboard** — **first draft shipped as part of item 5** (`kehillah_view_
    communities_interaction`, a clickable per-community list with pillar tooltips, reached via the
    right-click interaction menu rather than a dedicated window). What's still open past that first
    draft: a dedicated entry point (a real button, not "right-click anyone") needs either
    `gui/scripted_widgets/` to be live-test-verified first (the spike flagged it as real but unproven,
    zero vanilla usages found) or a Military-pane fork (the spike's confirmed-but-costly fallback);
    and the list itself is not sortable/filterable the way a true dashboard would be.
    **SECOND DRAFT BUILT 2026-09-14, CORE ROSTER CONFIRMED LIVE THE SAME DAY:**
    [docs/spec/v12-community-map-view.md](docs/spec/v12-community-map-view.md). This takes the
    `gui/scripted_widgets/` route the paragraph above names as unproven, and is this repo's first
    use of it — a dedicated toggle button and a roster panel of every community in the world, each
    row showing standing plus the three pillars and carrying a locate button that moves the camera
    to the community's live host county (`Title.SelectTitle`). No vanilla file is forked. The spec's
    §1 records why a literal CK3 map mode is not available to a mod at all (colouring is engine-side
    with no script-drivable `color_mode`; a Kehillah owns no county to colour; the map-mode bar is a
    hand-written button list, not a datamodel) — read that before anyone re-scopes "add a map mode"
    as though it were a data change. **Per v12's own status line (checked 2026-09-23, do not rely on
    this summary staying current — read that line directly): the roster itself is confirmed live**
    (button, draggable window, real rows with portraits/leaders/host counties/standing/pillars,
    sorted, own row highlighted) across five live passes the same day it was built.
    **Still unverified**: the 2026-09-20 rework of the map-mode recolor (painting only a community's
    own barony instead of its whole host county) hasn't been re-tested since; the region hierarchy
    (§7); the locate button and tooltips specifically. Sorting is script-side (standing, descending);
    filtering is still absent and still deliberate.

**Current state:** Phase 1 is verified working live, end to end, as of
2026-09-06 — bookmark start, buildings, officers, and a full
console-kill → appointment succession → continue-as-successor cycle all
confirmed in a running game, government/courtiers/treasury intact across
the handoff. The original crash was misdiagnosed the first time (section
6 of the implementation doc); the actual cause — vanilla's
`is_playable_character` trigger has no branch for a custom landless
government — is recorded in section 8 there, with the fix in
`common/scripted_triggers/kehillah_is_playable_character_override.txt`.
The same session also carried out a building/officer/pillar content
rework (implementation doc section 9): Shtadlan's Chambers and the
Communal Watch are gone, the Shtadlan and standing firm are now
ungated, Hekdesh/Sofer's Workshop/Slaughterhouse and four new minor
positions are in, and the four community goals are now three pillars
(Prosperity/Stability/Greatness, spec §3).

**2026-09-07 update — the three pillars now have a full economy, not
just a display.** See
[docs/spec/v2-pillar-economy-and-lifecycle.md](docs/spec/v2-pillar-economy-and-lifecycle.md)
for the full input/output design (band scale, baseline convergence,
dissolution) and its §8 for the 5-wave build order. Status:
- **Wave 1** (organic dispute event, epidemic/physician hooks) —
  implemented, live-tested for the epidemic hooks' non-interference;
  the dispute event itself is probabilistic and hasn't fired in a test
  window yet.
- **Wave 2** (Prosperity variable, band triggers, baseline convergence)
  — implemented and live-tested; see
  [docs/testing/2026-09-07-live-playtest-log.md](docs/testing/2026-09-07-live-playtest-log.md).
  This pass also found and fixed the session's one major bug (pillar
  variables were never `set_variable`-initialized, so `change_variable`
  silently no-op'd on all of them) and a benign-but-unresolved "illegal
  government" error firing on every succession.
- **Wave 3** (sfarim tiers, band-gated building tiers, courtier
  quality/cap/retention, light loan contracts) — implemented, not yet
  live-tested. Runbook and console test harness ready:
  [docs/testing/wave3-testing-runbook.md](docs/testing/wave3-testing-runbook.md)
  and `events/kehillah_debug_events.txt`.
- **Waves 4-5** (dissolution, community lifecycle) — not started.

**2026-09-08 update — regional/unified leadership shipped and live-tested**, outside the
Prosperity/Stability/Greatness wave numbering above (it's a v4 spec item, not v2's). See
[docs/spec/v4-regional-communities-and-batei-din.md](docs/spec/v4-regional-communities-and-batei-din.md)
and [docs/testing/2026-09-08-shum-live-test-log.md](docs/testing/2026-09-08-shum-live-test-log.md).
Speyer and Mainz now exist as AI-run Kehillot alongside Worms, all three nested under a titular
`d_kehillah_shum` duchy (the first landless-county-inside-a-duchy structure this mod has built,
confirmed clean live), and "Convene the Bet Din of Sh'um" is a real, working decision. This pass
also found and fixed a real pre-existing-adjacent bug: `kehillah_pillar_at_least_trigger` could
read a pillar variable before the same tick's `kehillah_init_pillars_effect` had set it (courtier
seeding at game start raced the variable-set); it now guards with `has_variable` first, matching
a vanilla precedent the trigger's own header already cited but hadn't fully copied.

**2026-09-10 update — v8 Task Contracts shipped, ck3-tiger-clean, not yet live-tested.** See
[docs/spec/v8-task-contracts.md](docs/spec/v8-task-contracts.md). Four `task_contract_type` entries
(`kehillah_translation_contract`, `kehillah_loan_contract`, `kehillah_exotic_goods_contract`,
`kehillah_hebrew_tutor_contract`, common/task_contracts/kehillah_task_contracts.txt) let a nearby
non-Kehillah, non-coreligionist county holder occasionally offer the community leader work through
CK3's real EP3 Task Contracts system, fired by a new `kehillah_task_contract_pulse` on_action
(chance_to_happen 40, common/on_action/kehillah_on_actions.txt) and a five-event offer chain
(events/kehillah_task_contract_events.txt, namespace `kehillah_task_contract`: a hidden router plus
one flavored Accept/Decline event per type). Translation, exotic goods, and hebrew tutoring all
resolve immediately, inside the contract type's own `on_accepted`, via a skill-tiered `complete_task_
contract` call — verified against a real non-travel vanilla contract (`admin_contracts.txt`'s
`overdue_taxes`) before choosing that shape over an engine-timed completion.

**The loan contract replaces `kehillah_extend_loan_decision`**, per explicit user request ("I think I
prefer the contract mechanic for loans over a decision! Feels more compelling and character driven").
Direction is inverted from the other three types — the employer IS the lender, the Kehillah ruler is
the borrower — and the contract's `on_accepted` writes the SAME three ledger variables
(`kehillah_loan_amount_owed`/`kehillah_loan_lender_title`/`kehillah_loan_years_elapsed`) the old
decision used to write, at the same values, via the same script values. `kehillah_repay_loan_decision`
and the quarterly accrual/default block (`common/scripted_effects/kehillah_scripted_effects.txt`) are
both completely untouched, per the task's own explicit constraint — which is also why the contract's
own closure (`on_invalidated`, once `var:kehillah_loan_amount_owed` clears either way) is deliberately
NEUTRAL rather than claiming success or failure: distinguishing repayment from default after the fact
would require touching one of those two untouched files, or building a fully parallel tracking system
duplicating a signal the player already sees directly. Documented as a real, deliberate scope cut, not
an oversight — see that contract type's own header comment for the full account. The retired decision
is preserved in git history with a documented pointer comment in its place (common/decisions/
kehillah_decisions.txt).

Also verified and corrected one thing the spec's own draft had gotten wrong: the real effect for a
player declining an offered contract is `invalidate_contract = yes`, called ON the contract scope —
not `invalidate_task_contract = <scope>`, which does not exist anywhere as a callable effect in the
installed game files. And confirmed `create_artifact`-family effects have no real precedent inside a
`task_contract_reward` block anywhere in vanilla, so the exotic goods contract's reward is gold +
opinion only, per the spec's own named fallback, rather than forcing an artifact in.

ck3-tiger clean (0 errors, 0 warnings on every file touched or created). Not yet live-tested.

**2026-09-14 update — Commission a Translation overhauled into a real challenge chain, at the
user's own explicit request, ck3-tiger-clean, not yet live-tested.** `kehillah_translation_contract`
(common/task_contracts/kehillah_task_contracts.txt) no longer resolves inside its own `on_accepted`
off a single learning-check; it now hands off to a five-event challenge chain
(events/kehillah_translation_events.txt, namespace `kehillah_translation`, effects in
common/scripted_effects/kehillah_translation_effects.txt) mirroring "Write a Book"'s own tally/
threshold shape: Securing the Text → The Difficult Passages → A Second Opinion (reuses
`kehillah_book.0003`'s exact random-courtier/lucky-roll shape under its own constants) → Revise or
Rush → The Finished Copy, which resolves a genuine TRIUMPH/SUCCESS/FAILURE tier (a real failure
floor, not just a quality band) and then poses the user's own requested final choice: deliver
honestly, or keep the true copy for the Kehillah's own library and hand over a lesser one, with a
real, Intrigue-modified risk of being caught. `create_artifact_book_effect` (EP1-gated, same macro
"Write a Book" already uses) fires for the stolen copy specifically — named after whichever of ten
real, dated pre-876 Greek/Arabic works was requested — which does not violate this file's own
earlier "no create_artifact precedent inside a task_contract_reward block" finding, since the
artifact is created in the calling EVENT, before `complete_task_contract` ever fires.

**The offer now names a specific, real work**, picked by `kehillah_translation_pick_work_effect` in
the router before the flavored offer event fires: five works transmitted from Greek (Euclid,
Ptolemy, Galen, Hippocrates, Dioscorides) and five original Arabic works (al-Khwarizmi's algebra and
astronomical tables, al-Kindi, Jabir ibn Hayyan, and Masha'allah ibn Athari — a Jewish-born
astronomer who helped cast Baghdad's own foundation horoscope, kept in the pool deliberately for
that resonance), all pre-876 or, for the Greek set, squarely Byzantine-court-held regardless of
exact Arabic-recension dating. **The employer gate is new**: `kehillah_translation_contract` is now
only offered to non-Muslim, non-Greek/Byzantine-heritage rulers (`faith.religion = religion:
islam_religion` and `culture = { has_cultural_pillar = heritage_byzantine }`, both real, precedented
vanilla triggers, checked rather than guessed — `heritage = heritage_byzantine` as a direct
comparison appears nowhere in the installed game; `has_cultural_pillar` is the real idiom), on the
in-fiction logic that a ruler who already reads Arabic or Greek has no need of a Latin translation.
**And "more learned rulers request it"** is a weighted-`random_list` change in the ROUTER event
(events/kehillah_task_contract_events.txt) — this contract type has only ever had one candidate
employer per pulse, so the lever available was making THAT candidate more likely to roll this
contract type specifically, not widening a pool.

ck3-tiger clean (0 fatal, 0 errors; one new warning, `strict-scopes: expects scope:story to be set`
on the new `create_artifact_book_effect` call, mirroring the identical pre-existing, already-accepted
warning on "Write a Book"'s own call to the same macro). Not yet live-tested.

**2026-09-17 update — the loan contract's direction was reversed back to the Kehillah as LENDER,
and both the loan and Hebrew tutor contracts got real challenge chains**, at the user's explicit
request ("Wait it should be that you loan money to them! Can we also set it up in a way that we
have an event chain with challenges to succeed? Same for the tutor in Hebrew even..."). See
`kehillah_loan_contract`'s own header (`common/task_contracts/kehillah_task_contracts.txt`) for the
full account.

**The reversal was not just a preference — it fixed a real, live bug.** The v8 build (2026-09-10,
above) had inverted the loan's direction so root/`task_contract_taker` (the Kehillah) was the
borrower and `scope:employer` was the lender. Tracing it end to end while making this change:
`kehillah_loan_debtors` (a `variable_list`) is only ever walked by the accrual/default block inside
`kehillah_quarterly_pillars_effect` (`common/scripted_effects/kehillah_scripted_effects.txt`,
~line 1867), which runs on `primary_title` and only ever fires via `kehillah_quarterly_pulse`
(`common/on_action/kehillah_on_actions.txt`), itself gated `government_has_flag =
government_is_kehillah`. Under the inverted design, `on_accepted` added the Kehillah to the
**employer's** (a non-Kehillah foreign ruler's) `kehillah_loan_debtors` list — since that character
never gets `kehillah_quarterly_pulse`, the list was never walked: `years_elapsed` never
incremented, loans never came due, and the quarterly default codepath was dead for every loan
originated through the contract since 2026-09-10. Restoring the original direction (the Kehillah
is the lender, `kehillah_loan_debtors` lives on the Kehillah's own title again) fixes this for
free — it is also what `kehillah_script_values.txt`'s own "THE LENDER IS THE TITLE" header note
(the succession-safety argument for storing the lender as a title, not a character) was written
for in the first place.

**The ledger itself is unchanged** — `kehillah_loan_amount_owed`/`kehillah_loan_lender_title`/
`kehillah_loan_years_elapsed` are still written with the exact same values, just onto the borrower
(now correctly `scope:employer`) instead of root. `kehillah_repay_loan_decision` and the quarterly
accrual/default block remain completely untouched, exactly as the original v8 constraint required
— both already operate on "whichever character holds the debt variable," so the reversal needed
zero edits to either.

**Both contracts now hand off to a real three-event challenge chain** instead of resolving inside
their own `on_accepted`, mirroring the translation contract's own v11 overhaul:
- `kehillah_loan_contract` → `events/kehillah_loan_events.txt`, namespace `kehillah_loan_challenge`
  (Assessing the Borrower → Negotiating Terms → Sealing the Loan). Resolves to SUCCESS or FAILURE
  only (two tiers, not three — a financial negotiation's one real stake is "does the loan happen at
  all"). On SUCCESS, the chain's final event runs the exact origination effect that used to live in
  `on_accepted`, relocated verbatim. On FAILURE, the deal falls through via `invalidate_contract =
  yes` (the same effect a declined offer already uses) — no gold changes hands, nothing is written
  to the ledger.
- `kehillah_hebrew_tutor_contract` → `events/kehillah_hebrew_tutor_events.txt`, namespace
  `kehillah_hebrew_tutor` (The First Lesson → Patient or Rigorous → The Pupil's Progress), the v11
  spec's own section 5 shape, written at the time but never built. `tutor_great`/`tutor_good`
  (`common/task_contracts/kehillah_task_contracts.txt`) keep their existing values verbatim — only
  a new `tutor_poor` failure tier was added (this contract previously had no failure state at all),
  mirroring `exotic_goods_poor`'s shape.

ck3-tiger clean (0 fatal, 0 errors) on every file touched or created. **Not yet live-tested** — a
future live-test session should confirm: the loan actually disburses to the employer on a SUCCESS
resolution, the Kehillah's own quarterly tick now correctly accrues and eventually
repays/defaults that loan (the bug this pass fixed), and the tutor chain's new `tutor_poor` tier
actually fires on a low tally.

**2026-09-08 update — the Bet Din takkanah mechanic has been redesigned, built, and live-tested,
superseding item 6 above.** Scoping conversation produced
[docs/spec/v5-bet-din-conference.md](docs/spec/v5-bet-din-conference.md); the same session built
and live-tested it: the 15-year single-ruling decision is now a travelled-to Conference activity
(this mod's first custom `activity_type`) convened every 3 years, drawing 3 hardcoded real-character
test cases, ruled on by the three community leaders via stat-tiered skill checks, with one test case
able to add a permanent tenet to the faith — **confirmed live**, a real `doctrine_polygamy` →
`doctrine_monogamy` change on rabbinism's faith. The live-test pass found and fixed a real bug
`ck3-tiger` cannot catch (an unguarded `global_var` read in a chained event block, spammed on every
tooltip-rebuild frame into a ~28MB/minute error-log storm), on top of two `ck3-tiger`-caught bugs
fixed pre-test. See spec sections 8-9 and
[docs/testing/2026-09-08-bet-din-conference-live-test-log.md](docs/testing/2026-09-08-bet-din-conference-live-test-log.md)
for the full record. **A same-day follow-up pass closed the one real gap that record initially
flagged**: the activity-hosting UI (F9, alongside Hunt/Pilgrimage/University Visit) was found, and
starting a real session confirmed the co-judges actually travel to Worms (~12 in-game days) before
the docket opens on its own — the full mechanic, not a console stand-in. See near-term TODO item 7.

**2026-09-11 update — v10 live-test fixes, the first REAL live-test session against the built mod
(everything above was console-driven verification or shorter test passes).** Seven issues, all
`ck3-tiger`-clean. See [docs/spec/v10-live-test-fixes.md](docs/spec/v10-live-test-fixes.md) for the
full spec, most of it already root-caused at triage time.
1. **Bet Din invited a Christian duke and unrelated courtiers.** `can_be_activity_guest`
   (common/activities/activity_types/kehillah_bet_din_conference.txt) had a purely-geographic OR
   branch (`kehillah_shares_minhag_region_trigger`, written for -- and only previously used on --
   a REGISTERED COMMUNITY's holder, not an arbitrary world character) with no religion/rulership
   check of its own. Fixed: `is_jewish_character_trigger` is now a top-level AND for every
   candidate, and the region-sharing branch additionally requires `is_ruler = yes` (confirmed real
   vanilla trigger). Confirmed the exact live symptom's mechanism too: `d_luxembourg` is tagged
   `western_ashkenaz` by `kehillah_tag_minhag_regions_effect`, so any Catholic Duke of Luxembourg
   passed the old check on geography alone.
2. **Speyer starts with zero Greatness.** Verified this was NOT an oversight as first triaged --
   history/characters/speyer_1066.txt and the effect's own header both deliberately chose zero,
   reflecting that Speyer's real Jewish community isn't documented until the 1070s/chartered 1084,
   after this scenario's 1066 start. The genuine gap was different: nobody connected "starts at
   literal 0" to Bet Din co-judge ranking (pure Greatness sort) once v7's minhag regions put Speyer
   in the same large western_ashkenaz pool as Mainz (180) and Troyes (140) -- making Speyer
   mathematically unable to ever win a co-judge seat at game start. Fixed with a starting Greatness
   of 150 (matching Worms, below Mainz's rabbinic-stature premium), not a full oversight-style
   backfill -- see `kehillah_setup_speyer_start_effect`'s own header for the corrected account.
   **A running save's already-set Speyer Greatness is NOT retroactively fixed by this** -- only new
   games get the new starting figure; a specific existing save would need its own one-time
   correction effect if wanted, not built here.
3. **Kehillah succession had no gender restriction at all**, only ranking. Verified the succession_
   appointment schema itself first (`_succession_appointment.info`): there is no candidate-
   disqualifying field, only `candidate_score` (ranks), `default_candidates` (categories),
   `allow_children`/`allow_same_tier_candidates` -- confirmed even vanilla's OWN strictest
   `male_only_law` (common/succession_appointment/admin_governor.txt) is a score-zeroing multiply,
   not a true pool exclusion, so the spec's hoped-for hard-exclusion field does not exist to find.
   Added the strongest real exclusion the schema supports -- a -100000 subtract, dwarfing every
   other term combined -- gated behind a new global variable, `kehillah_egalitarian_succession`
   (common/scripted_triggers/kehillah_scripted_triggers.txt's `kehillah_leadership_gender_eligible_
   trigger`), unset by default (male-only default), with nothing in this pass ever setting it --
   a documented hook for a future law/reform/decision, per explicit instruction not to build that
   unlock now.
4. **Rabbi trait/semicha had no gender gate either.** Found and gated all three real grant sites
   with the same flag: the Chief Rabbi court position's `valid_character` (common/court_positions/
   types/kehillah_officers.txt -- a REAL hard gate, unlike succession's score-only schema),
   `kehillah_bet_din_grant_rabbi_trait_effect`, and `kehillah_bet_din_semicha.0001`'s own trigger
   (events/kehillah_bet_din_semicha_events.txt) -- the semicha event no longer offers the choice to
   a female character under the default flag state, not just a silent no-op.
5. **Agunah's "missing" husband sat visibly in the player's own court.** The alive-branch (50%) of
   `kehillah_bet_din_pick_agunah_litigants_effect` (common/scripted_effects/kehillah_bet_din_
   scripted_effects.txt) really did nothing beyond `employer = root` at creation, exactly as its own
   old comment admitted. Fixed with a real relocation: `set_employer` (confirmed real, already used
   elsewhere in this mod) to a `random_independent_ruler` filtered on `NOT = { in_diplomatic_range =
   root }`, both confirmed real vanilla (game/common/scripted_effects/10_dlc_tgp_scripted_effects.txt's
   own homeless-families fallback-liege picker uses the identical any_/random_ + in_diplomatic_range
   shape), falling back to any other independent ruler if the game world is too small/early for a
   genuinely out-of-range one to exist. 50/50 dead/alive split unchanged.
6. **`scope:kbd_book_courtier` reportedly "can't resolve."** The SCRIPT side checked out completely
   correct: re-grepped every reference (all in events/kehillah_book_events.txt, nowhere else) and
   every one is already correctly guarded, and the two live theories about it (an optionally-set
   scope feeding a trigger-gated `right_portrait`, or the same feeding a trigger-gated option's own
   `name` text) both checked out safe against real, shipped vanilla code doing the identical thing
   (game/events/birth_events.txt's `scope:second_adult`, game/events/harm_events.txt's `scope:
   medic`). The REAL bug was in localization, and `ck3-tiger`'s own mandatory verification run
   caught it directly: `kehillah_l_english.yml` wrote `[scope:kbd_book_courtier.GetFirstName]` --
   invalid CK3 loc syntax (`scope:` is a script-side prefix; loc bracket links use the bare scope
   name, confirmed both against vanilla and against this mod's own correct usage everywhere else,
   e.g. `[kbd_litigant_a.GetFirstName]`). Fixed all 8 affected lines (4 on kehillah_book.0003, 4 more
   on kehillah_book.0007 with the identical mistake on `kehillah_book_author`) by removing the
   `scope:` prefix. A strong, mechanically-confirmed match for "can't resolve," though not live-
   verified against the original report -- still worth the user's own re-check, but now with an
   actual confirmed defect fixed rather than only a theory ruled out.
7. **Not a bug, just explained**: "why Rashi/Mainz, not Speyer" for co-judge slots was pure
   Greatness ranking meeting Speyer's structural zero (§2's root cause) -- no separate code change,
   §2's fix is the same fix.

A separate, deliberately unimplemented design pass for succession —
theocratic pool succession, an appoint-successor override, and a
resignation decision — is written up in
[docs/spec/v3-meritocratic-succession.md](docs/spec/v3-meritocratic-succession.md).
Its problem statement needs a correction pass (see the succession note
below) before anyone picks it back up: the holder_court_position fix
may have already closed some of the gap it was designed to solve.

Everything from Phase 2 onward remains unimplemented.

**CORRECTED 2026-09-07 — the paragraph below is wrong and kept only so
the correction is legible.** `holder_court_position` and
`holder_councilor` are real, shipped, working candidate categories —
vanilla's `common/succession_appointment/japanese_admin_governor.txt`
uses both. The original crash that produced the belief below came from
a typo (`invested_candidates` instead of `default_candidates`), not
from the category. `kehillah_leadership.txt` now includes both
categories for real, plus a `+25` score bonus for holding a community
office — see that file's own 2026-09-07 header note for the full
account. **This is not yet independently re-verified live**: the one
succession this session's live-testing actually watched (Isaac →
Mordechai, his son) is ambiguous evidence either way — Mordechai could
have won on family alone under the old broken pool, or won on genuine
merit under the fixed one, since family candidates are still eligible
and were never excluded, just no longer the *only* eligible ones. A
dedicated re-test (built a Shtadlan with a stronger score than the
likely heir, then trigger succession, confirm the Shtadlan wins) is on
the near-term TODO below before this gets marked resolved.
[docs/spec/v3-meritocratic-succession.md](docs/spec/v3-meritocratic-succession.md)'s
own §1 problem statement repeats the now-disproven claim and needs the
same correction.

~~**Meritocratic succession is still family-only**, unchanged by the
above. The plan had been for the three community officers to be
succession candidates via the `holder_court_position` category, but
that category is documented in the game files and not implemented.
Every other non-family candidate category is an administrative-
government construct that contributes nobody to a landless independent
community. So the headline promise below — "the player always continues
as the community's leader, regardless of bloodline" — is not yet true
in the way it reads. Three routes to fix it are laid out in section 2c
of the implementation doc; the cheapest is heir designation, which
vanilla already combines with appointment succession on
`acclamation_succession_law`.~~

**Review notes on the first iteration**, covering communal welfare,
personal versus communal wealth, player-directed succession and a
commentary activity, are captured in
[docs/iteration/v1-iteration-notes.md](docs/iteration/v1-iteration-notes.md)
(building flavour, its first section, was addressed by the 2026-09-06
rework above — see the note at the top of that section). Those are
unscheduled and deliberately not folded into the phases below until
they are chosen.

## Track A — Diaspora Communities

### Phase 1 — Kehillah Community Baseline (current focus; verified working live, content rework in progress)
The core non-landed government mechanic, with no historical/regional flavor
yet: currencies (Gold, the real vanilla Influence resource), meritocratic
**appointment** succession (the player always continues playing as the
community's leader, regardless of bloodline — see spec §5; **note the
current-state caveat above: this is family-only today**), a
Synagogue-quarter estate-building system (visible community growth, gates
the Chief Rabbi and Treasurer officer roles and four minor communal
positions; the Shtadlan is a person-driven role, not building-gated — see
spec §3c), a minimal internal decision set, one generic playable start.
Goal: prove the government type is fun and functional end-to-end before
spending art/writing budget on regional variants.
See [spec/v1-kehillah-community.md](docs/spec/v1-kehillah-community.md). The
concrete playable start is the Kehillah of Worms, 1066 — see
[docs/scenarios/worms-1066.md](docs/scenarios/worms-1066.md), using
vanilla's own `judaism_religion` (faith: `rabbinism`) and `heritage_israelite`
culture family (culture: `ashkenazi`) — no custom faith/culture build-out
needed, corrected from an earlier draft that assumed otherwise.

### Phase 2 — First Regional Overlay
Reskin/extend the baseline with one historically-anchored variant. Babylonia
(Exilarch/Geonim) is the leading candidate — most self-contained, clearest
historical throughline — but not yet finalized. Vanilla already has a
matching culture ready to use: `bavlim` (Babylonian Jews, part of the
`heritage_israelite` family) — confirmed while researching the Worms
scenario, see docs/scenarios/worms-1066.md §5.

### Phase 3 — Additional Regional Overlays
Ashkenaz (Synodic Council — no central executive, players vote on regional
decrees) and Sepharad/Islamicate (Negidim — influence via host-court
placement) once Phase 2 validates the overlay pattern. Vanilla's `sephardi`
culture is the matching ready-made asset for the latter (same source as
the Phase 2 note above).

**2026-10-30 — revision for the Negidim (design agreed, not built):** the
[Nagid spec](docs/spec/2026-10-30-the-nagid.md) replaces the Sepharad-only overlay with one
host-realm office:
- it is seated at the capital's community;
- it is founded only by a realm that favours its Jews beyond its faith's teaching;
- it is named by region;
- its rules bias it toward Muslim courts.

The Exilarch is a special case of the same office.

### Phase 4 — Host Dynamics
The host-realm relationship layer: Christian-sphere loop (usury, charters,
expulsion threat) vs. Islamic-sphere loop (trade posts, Dhimma pact, purge
threat). Deliberately deferred past the baseline — it's the largest,
riskiest system in the original design doc and depends on the community
mechanic already working.

**Started 2026-09-23, out of phase order, by explicit request.** A four-pass research spike
([docs/spec/spike-host-charter-interaction.md](docs/spec/spike-host-charter-interaction.md)) de-risked
the Host Charter piece specifically — reusing CK3's own tributary subject-contract system and its
engine-owned negotiation window rather than building a bespoke UI — and it was then implemented the
same day ([docs/spec/v15-host-charter.md](docs/spec/v15-host-charter.md)): every Kehillah now has a
real, permanent (by design — see that doc §1) contract relationship with its host, with two charter
terms (moneylending rights, walled-quarter rights). **This is the charter mechanism only.** The
expulsion threat, the Islamic-sphere loop (trade posts/Dhimma pact/purge threat), and any resistance
mechanic are all still entirely unbuilt and unscoped — v15's §4 lists exactly what was deliberately
left out and why. **Live-tested, two passes, same day** (v15 §5): automatic establishment, correct
UI render, exit-suppression, stability, and idempotency all confirmed; one real bug found (a `root`
scope mistake under `kehillah_on_game_start`'s iteration wrapper) and fixed, fix itself confirmed.
**Succession now live-tested too, both directions (v15 §5)**: the community leader's own death
(charter carried by vanilla's `tributary_heir_succession`) and the host's own death (charter
re-pointed with zero lag by vanilla's `suzerain_heir_succession`, confirmed at the raw engine level
before any mod code ran) both pass clean. One separate, pre-existing, non-fatal bug resurfaced during
that test (`change_government` "illegal government" on appointment succession, third time this exact
error has appeared across two different unverified diagnoses) — not caused by Host Charter, not
fixed, see `BLOCKERS.md` and the implementation doc's 2026-09-23 addition. Still not independently
tested: a newly founded community actually getting a charter, and the host-changes-by-conquest
backstop path specifically.

**2026-09-23/24 — Jewish Settlement Policy and Charter redesign underway, at explicit request.**
[V16](docs/spec/v16-jewish-settlement-policy-and-charters.md) defines a realm-wide, default-Allowed
Jewish Settlement Policy (Encouraged / Allowed / Discouraged / Banned) as the entitlement envelope
for a local Host Charter, rather than a duplicate pillar modifier. The first implementation slice
is now source-validated: new Christian/Muslim charters select distinct regional row groups; each
policy bounds and supplies their ordinary default offer; founding is disabled under Banned; and
only the *actual* charter flags feed the pillar breakdown. County development now contributes a
small, visible local-opportunity band to Prosperity and Stability, while the first bounded
Goldilocks-network cache runs only at initial registry/foundation time, not on the quarterly pulse. Existing V15
moneylending/walled-quarter contracts are deliberately retained; other host traditions use that
legacy group until research supplies their own rows. A policy becoming more restrictive never
silently revokes an existing charter — the map-ledger tooltip instead marks grandfathered rights
for review. Construction is now mechanically bound to the actual construction term: free terms
permit new Quarter institutions, permission terms require a paid five-year Host Construction
Permission, and forbidden terms block new institutions while leaving recognized upgrades alone.
The live default-selection/contract-window spike, construction-gate UI, save/reload, distance calibration,
and armed-watch MaA tests remain open and are recorded in V16 §8 and
`docs/testing/2026-09-24-v16-settlement-wiring-live-test-log.md`. Policy-change AI, warning
events, expulsion, migration, Indian-specific terms, and a destination-picker are intentionally
not being silently built by this slice.

**2026-09-25 — policy-change AI is now specified, not built.**
[V17](docs/spec/v17-settlement-politics-and-charter-revision.md) records the
decision that host politics must be event-led, visible, one-rung-at-a-time,
and followed by a separately negotiated charter response. Faith is legal
context, personality a bounded modifier, and economic/local conditions named
pressures; none is a universal hidden hostility score. Its first work is a
pulse/AI-initiation spike, not a silent AI policy writer. Banned remains
warning-only until migration and crisis counterplay exist.

**2026-09-25 — Norman Conquest founding event, and four new Sepharad/Bavel
communities, built same session, by direct request.**
[V18](docs/spec/v18-norman-conquest-and-new-communities.md). Two pieces:

1. **Retcon + event chain.** London/York/Lincoln/Norwich no longer exist as
   pre-authored 1066 game-start communities (removed from landed_titles,
   history/titles, history/characters, and their old start-effects/registry
   calls) — a deliberate, user-confirmed departure from four communities'
   worth of prior (v6/v7) design, chosen when asked directly how to resolve
   the conflict between "these four already exist at game start" and the
   user's new ask to have a Norman Conquest event found them. They are now
   founded dynamically, mid-game, once a running playthrough's own Norman
   Conquest actually resolves (`on_title_gain` on `title:k_england`, since
   vanilla has no scripted mechanic for this at all — checked directly).
   Three weighted branches (William 80%, Harald Hardrada 45%, anyone else
   30% chance to fire at all), each founding all four communities via the
   same `create_adventurer_title` mechanism Wave 5's own founding decision
   uses, and setting the host realm's V16 Jewish Settlement Policy to
   Encouraged before the fresh Host Charter is created. New leaders share a
   dynasty with an existing community's own named leader when William wins
   (Rashi of Troyes's own `dynn_Yitzhaki`) — the user's own explicit
   "personal connections... especially French communities if William wins"
   ask, realized as a real, in-game-verifiable shared house rather than only
   a flavor sentence.
2. **Four new baseline communities**, same authoring pattern as the
   existing fifteen, not a new government/overlay mechanic: Toledo,
   Córdoba, Granada (Southern Sepharad — already-tagged minhag region, no
   new geography work needed) and Baghdad (Bavel). Granada's leader is
   named directly: Joseph ibn Naghrilla, a real, extraordinarily
   well-documented vizier of the Taifa of Granada at this exact bookmark
   date — with the real December 1066 Granada massacre that killed him
   flagged honestly as unbuilt future content (see V18 §2 and the backlog
   entry below), the same restraint this mod already applies to York's
   1190 and Lincoln's 1255. A new dynasty, `dynn_Naghrilla`, was added for
   him (common/dynasties/ha_levi.txt).

ck3-tiger clean (0 fatal, 0 error) on every file touched or created.
**Not yet live-tested** — a future live-test session should confirm: the
founding chain actually fires and produces real playable/AI-run communities
at the correct English counties; the settlement-policy-then-charter
ordering actually yields an Encouraged-tier charter, not a default one; and
the new leaders' shared dynasty actually renders as kinship in a real game.
See V18 §3 for the full test list.

**2026-09-25 — historical starting pillars now equal their dynamic
baselines; awaiting live regression.** [V20](docs/spec/v20-starting-pillars-equal-baseline.md)
supersedes V19's fixed-reserve pass before it was live-tested. All fifteen
pre-authored 1066 communities are initialized, once, from the exact same
building/office/leader/urban/network/actual-charter values their quarterly
convergence uses. The snapshot waits until day three because V16's network
and deferred charter caches are not truthful earlier. The old direct
Prosperity/Greatness grants are removed; starting balance now has one source
of truth, so live feedback can tune contributors instead of arbitrary opening
bonuses. New founders remain a separate difficulty model and do not receive
this historical snapshot.

**2026-10-12 — BUILT, not live-tested: host arrest and exile
([V32](docs/spec/v32-host-arrest-and-exile.md)).** Daniel approved implementing it the same day,
with refusal meaning exile (leader steps down into an adventurer; a courtier becomes a wanderer).
It uses the scripted-crime + gate-override route rather than the custom "Arrest" interaction
sketched below. Needs the live pass in V32's "Live test" section, since a refusal runs the
step-down succession handoff. The original candidate note follows, kept for the record.

**2026-10-12 — candidate, not approved: host arrest of Kehillah members.** Raised by Daniel
while reviewing forced conversion (V27 2026-10-12 addendum). Today the host cannot imprison a
Kehillah leader or courtier at all: `cannot_be_vassal_or_liege` keeps the leader independent, and
the V15 tributary charter makes the host a suzerain, not a liege, which vanilla's
`basic_allowed_to_imprison_character_trigger` does not recognise. War capture is the only route.
Proposed shape, to be specced before building: a host-side "Arrest" interaction that calls
`imprison` directly, gated on the charter relationship and real grounds (charter breach,
royal-loan default, proselytizing a Christian under an Encouraged rite). The community answers by
ransoming from its treasury, appealing upward, or refusing ransom, after Meir of Rothenburg,
imprisoned by Rudolf of Habsburg in 1286. **Risk:** an imprisoned leader touches succession, the
mod's crash-prone subsystem (implementation doc sections 6 and 8), so this needs a live test,
not just a source check.

### Phase 5 — Crypto-Jewish Survival Loop
The secret-practice/detection/forced-conversion system for communities that
lose the Phase 4 expulsion/purge struggle. Depends on Phase 4 existing.

## Track B — Landed Realms
Playable bookmarks for Jewish-majority landed polities, using vanilla
government/succession/title systems with Judaism/Israelite (or regional)
culture and religion content. Picked up once Track A Phase 1 ships.

- **Temple houses of study that count as full yeshivot (Daniel, 2026-12-22; not designed).** For
  landed rabbinic play, a temple holding may need to be a yeshiva in every sense, not only a
  library. How is still to be worked out.
  - **What exists** (Sefer redesign, 2026-11-08): *Found a Yeshiva* and *Invite a Great Teacher* let a
    landed Jewish ruler hold a yeshiva on his temple barony's library title
    (`var:kehillah_landed_yeshiva`, its own fame and `var:kehillah_landed_rosh`), with a simplified
    yearly tick (`kehillah_sefer_yeshiva_effects.txt`).
  - **What is missing:** `kehillah_has_yeshiva_trigger` looks only for a domicile's Beit Midrash, so a
    landed yeshiva runs no terms, enrols no students, cannot grant semicha and is never a term
    destination of the Yeshiva Visit. It can be visited for its books and, since 2026-12-22, its
    rosh teaches those visitors.
  - **To decide:** whether the yeshiva belongs to the title (so one trigger covers both kinds) or
    landed rulers get a parallel path; which temple building level counts; who appoints the rosh;
    what happens when the barony changes hands or its holder is not Jewish.

## Candidate future loops (backlog, unscheduled)

Ideas raised during design discussion, sorted by how cheaply they'd fit —
not yet assigned to a phase. Pull one into a phase's scope explicitly
before building it; nothing here is approved by default.

- **Refine the mod's Jewish tenets (Daniel, 2026-11-11):** they "feel very janky right now and
  stick out from vanilla". Revisit the twelve-tenet roster, its effects and its rivalries (the
  opposition table in
  [2026-11-11-reviews-and-cherem.md](docs/spec/2026-11-11-reviews-and-cherem.md) §2 is written
  against today's roster) before more systems lean on it.
- **Responsa, redesigned (Daniel, 2026-11-11):** cut from the Bet Din docket during its rework
  ([2026-11-11-rulings-sermons-and-gates.md](docs/spec/2026-11-11-rulings-sermons-and-gates.md)
  §2); come back with a design that works mechanically, possibly counting a responsum as a citation.

**Cheap, reinforces an existing v1 pillar (candidates to pull into Phase 1):**
- **Two Josephs in 1066: vanilla's ibn Naghrela family duplicates the mod's.** Noted 2026-11-01 at
  Daniel's request ("Make a note of the duplicate characters to come back to later").
  - **Roster cleanup built 2026-11-10; live check pending:** the 1066 game-start hook retires
    vanilla's living Yosef, wife and son when the mod's Yosef leads Granada. The mod's character
    is now named Yosef. Vanilla has no fixed DNA for him; Daniel's exported campaign DNA now
    supplies both the mod's character portrait and bookmark card. The generated vanilla Rashi's
    face also informs the mod's Rashi and card, retaining the mod's fuller beard; the 1066 start
    now registers the mod's Rashi to stop vanilla's annual duplicate spawn.
    See [the implementation note](docs/implementation/2026-11-10-granada-duplicate-roster.md).
  - Vanilla has Yosef 3221 (Badis's courtier and tax collector, dying 1066.12.30), Rahel
    (sephardi_0004), Azariah (sephardi_0005), Shmuel 3220, Nissim, Yaakov and the poet Qasmuna
    (sephardi_0001).
  - The mod has its own Joseph 9000216 and family in `history/characters/granada_1066.txt`.
  - The proposed fix ([court-flow addendum](docs/spec/2026-11-01-nagid-court-flow-and-tax-office.md)
    §4): silently retire vanilla's living copies at game start, and keep the mod's.
  - Open: what to do with Qasmuna, who exists only in vanilla.
  - First found in [V51](docs/spec/v51-bookmark-rosters.md).
- **The Granada massacre, December 1066.** Flagged 2026-09-25 (V18 spec) when
  Granada was added as a new community with Joseph ibn Naghrilla, the real
  historical vizier assassinated in the real massacre that followed barely
  three and a half months after this scenario's own 1066.9.15 start —
  an unusually strong, dated fit for a crisis chain, given how tightly it
  lines up with this mod's own bookmark date, the same way York's 1190 and
  Lincoln's 1255 are flagged without being built. Needs its own design pass
  on stakes, tone, and player agency (does the player-led case play
  differently from an AI-led one? what survives?) before anyone starts
  writing events — not a slot to fill in by default.
- **Yeshiva pipeline (Study).** Actively choosing tutors/mentors for
  promising children to raise their Learning — vanilla guardian/education
  assignment, reflavored. Makes meritocratic succession something you
  cultivate, not just a die roll at the death screen.
- **Tzedakah / charity meter (Steward).** A recurring decision spending
  Gold for Influence and family contentment. One decision, one modifier.
- **DONE, 2026-09-09 — Turn the Rabbi trait into a lifestyle trait.** Completed in two passes.
  **Pass 1** added three real, XP-driven tracks to `kehillah_rabbi_trait` — Parshanut (biblical
  exegesis), Talmudics (Talmudic argumentation), Halakha (legal ruling) — fed by Bet Din Conference
  case resolutions: Talmudics + Halakha on every case (any tier) a trait-holding judge sits on,
  Parshanut ("more rarely Tanakh") only on a GREAT-tier verdict specifically, reusing the existing
  tier check as the rarity gate rather than a second random roll. **Pass 2, same day, at further
  user request**, went further than pass 1's own text had assumed necessary:
  - **`category` changed from `fame` to `lifestyle`** after all — pass 1 kept it `fame` reasoning
    that changing it would cost the trait its exemption from the lifestyle-trait slot limit. Checked
    against vanilla before reversing that: `theologian` and `scholar` are both `category = lifestyle`
    and routinely coexist on the same character, so the category field alone does not enforce
    single-slot exclusivity — there was no real tradeoff being protected, so this is now a real
    lifestyle-category trait as originally asked.
  - **A third acquisition route**: sitting on a Bet Din Conference panel at all — host or either
    co-judge — now OFFERS the trait if not already held (`kehillah_bet_din_grant_rabbi_trait_effect`,
    called from `kehillah_bet_din_open_docket_effect`), on top of the original two (Chief Rabbi
    office, Isaac's history entry). "You become a rabbi when you go to a bet din as a judge," per
    the user's own framing — **not silently, per a same-day follow-up request**: it fires a real
    event, `kehillah_bet_din_semicha.0001` (events/kehillah_bet_din_semicha_events.txt), not an
    unprompted `add_trait`. One event, not two — its desc distinguishes the host's own version
    ("no one more senior in the room to grant it," self-recognition by the panel) from a
    co-judge's ("granted by the convening Av Beit Din," i.e. the host, by name) via a
    `triggered_desc` on whether root is the host. Accept becomes a rabbi; decline is not a dead
    end — the same NOT-already-holding-the-trait guard means it is offered again next session, not
    permanently refused.
  - **Each track extended from two thresholds to three (30/65/100 — 100 is the engine's own hard
    cap on trait XP, caught by ck3-tiger before this reached a live game)**, so the tally-based
    "Write a Book" chain below has masterwork/famed/illustrious to land on.
  Not done, and still a real gap from the original "perk-by-perk path" phrasing: no actual
  lifestyle-tree/perk-point *acquisition* path exists — a character still cannot spend lifestyle
  points to become a rabbi the way one commits to Diplomat or Scholar; the three routes above are
  still all script/event-granted, not a perk tree with an XP curve and lifestyle-selection UI.

  **PLANNED, 2026-09-25 — Rabbi ordination path.**
  [V21](docs/spec/v21-rabbi-ordination-paths.md) resolves the design question before code: a
  rabbinic-authority Jewish candidate studies through the existing Learn Torah scheme, records two
  distinct fields of study, then explicitly seeks semicha at a Beit Midrash. A four-year
  rabbinic-guardian apprenticeship can satisfy that curriculum at adulthood unless Learning is very
  low or the mentor-pupil relationship seriously fails. Learning 8 is the entry floor; Piety
  supports ceremony rather than becoming an opaque hard gate. It preserves history, Chief Rabbi
  appointment, and Bet Din recognition as institutional routes, reuses the current gender-law hook,
  and explicitly defers broad AI evaluation until a live spike. **No V21 code is built yet.**

- **DONE (fleshed out), 2026-09-09 — Write a Book.** The three flat, single-effect book decisions
  above were rebuilt, same day, into one real event chain at user request: `kehillah_write_book_
  decision` (common/decisions/kehillah_rabbi_book_decisions.txt) now just opens `kehillah_book.0001`
  (events/kehillah_book_events.txt), a 7-event chain —
  1. **choose a genre**: Halakha/responsa, Torah commentary (Parshanut), Talmud commentary
     (Talmudics) — each gated on the matching `kehillah_rabbi_trait` track at 30+, setting the
     tally's baseline from whichever threshold (30/65/100) is actually met — or **Hebrew poetry**,
     a fourth genre gated on vanilla's own `lifestyle_poet` trait instead, not tied to the rabbi
     trait at all;
  2. **choose an inspiration** (study alone / seek a colleague / draw on real experience) — two
     stat-gated, one flat/safe;
  3. **discuss it with a courtier** (`random_courtier`, weighted toward Learning) — a stat-gated
     debate option that also carries the chain's one genuine `random_list` roll (a real *chance*
     for a better tier, not just a deterministic stat check, per the user's own phrasing), a safer
     "just listen," or working alone;
  4. **revise or publish** — a Stress-for-quality tradeoff;
  5. **completion** (`kehillah_book_complete_effect`, common/scripted_effects/kehillah_book_
     effects.txt) — reads the final tally against two thresholds for the tier, then creates the
     artifact genre-specifically: two name variants per genre (random-picked; one built from
     `[owner.GetTitledFirstNamePossessiveNoTooltip]`, vanilla's own confirmed artifact-name
     scope-link syntax, one a real historical-style title — Novellae for Talmudics, Diwan for
     poetry, etc.) and two possible ownership modifiers per genre (common/modifiers/kehillah_book_
     modifiers.txt, random-picked, independent of tier — "an interesting range of possible
     boosts"), plus a flat-and-tier-scaling Greatness/Piety/Prestige reward bigger than any single
     Bet Din case's own — "a big contribution," per request;
  6. **sending copies**, which reads a NEW `kehillah_registered_communities` global_variable_list
     (populated at game start in common/on_action/kehillah_on_actions.txt with Worms/Speyer/Mainz)
     instead of naming the three communities directly — "register communities as a scope," per the
     user's own suggestion, deliberately built as general-purpose infrastructure, not a one-off for
     this feature;
  7. **arrival**, fired on every other registered community's own leader, naming the author by
     scope (saved before the scope switch into each recipient) and giving that leader a small
     Piety/Learning payoff for the gift.

  **Two honest, stated scope cuts, not silent ones**: (a) "nearest" communities are not actually
  distance-ranked — every other registered community gets notified, which is indistinguishable from
  "the nearest ones" while the registry only holds three communities, but will need real
  `ordered_in_global_list` distance-ranking once it grows past a handful; (b) the registry itself
  only ever gets populated at game start — nothing yet calls `add_to_global_variable_list` when a
  new Kehillah is founded, because nothing in this mod can found one yet (Wave 5, unbuilt). Whoever
  builds Wave 5 must remember to register there too. ck3-tiger-clean (one new, already-familiar
  false-positive `strict-scopes` warning on `create_artifact_book_effect` through an extra
  wrapper-effect layer, same class already accepted for `kehillah_compose_commentary_decision`);
  not live-tested.

**Blocked on a content draft, not engineering — pull in once the draft exists:**
- **Bet Din Conference, Part 2 (the case pool) — IN PROGRESS, 2026-09-09: case 4 of an eventual
  dozens/hundreds shipped.** This expands the halachic-case pool so a playthrough doesn't see
  repeats. **Case 4, "The Recalcitrant Husband,"** is built and ck3-tiger-clean (not yet
  live-tested): a wife petitions for a get, her husband (created with `callous`/`arbitrary`
  traits) refuses outright, and the panel picks one of three real institutional responses —
  cherem (the `excommunicated` trait, no forced divorce), coercion (`maimed` plus a forced
  `divorce` plus a huge `reverse_add_opinion` from him toward all three judges), or upholding his
  refusal (a Piety cost, still scored on the normal great/good/poor tally like every other case).
  Independent of case 2 ("The Agunah's Plea") — no shared state, can be drawn in the same session
  or neither. See kehillah_bet_din_recalcitrant_husband_resolution_effect (common/scripted_effects/
  kehillah_bet_din_scripted_effects.txt) for the full account.

  **2026-10-12 update:** Cases 10–13, covering a schoolroom, a slaughterer's knife,
  a Shabbat alley entrance, and a marked purse, are scripted after user approval.
  The pool is now thirteen; each conference still hears three. The new cases have
  case-specific sefer, trait, rabbinic-experience, co-judge and named-responsum
  choices, with visible direction and quality outcomes. Source checks and ck3-tiger
  have run; live rendering and letter-flow checks remain. See
  `docs/implementation/kehillah-bet-din-case-expansion.md` for the case matrix and
  the deliberate off-map inventory limit.

  **2026-10-18 update:** Case 14, **“The Goose on the Driftwood,”** adds the
  medieval barnacle-goose kashrut controversy at user request. A merchant seeks
  certification for unfamiliar northern geese that sailors claim grow from shells
  on timber; the court may permit them as fowl requiring shechita, forbid them, or
  keep them alive while examining witnesses and the birds. The source choice uses
  Mishnah Chullin 3:6 and Bavli Kodashim mastery. It deliberately names no later
  rabbi or responsum, so it can run in both 876 and 1066. The fiction preserves the
  legal puzzle without establishing spontaneous generation as game fact. The pool is now fourteen;
  source checks, ck3-tiger and a fresh CK3 1.20.1.1 load check pass. Live rendering and
  letter-flow verification remain pending; see the
  [load report](docs/testing/2026-10-18-barnacle-goose-case-load-check.md).

  **2026-10-12 balance addendum:** Cases 11 and 13 now draw a visible evidence fact
  before any letter is sent. It changes which argument is easier to defend and the
  direction's costs; case 12's continued alley use has a trade benefit. Cases 1 and
  8–13 now give litigants reactions based on the order and the quality of the
  reasoning. Source and ck3-tiger checks passed; live fact, tooltip and letter
  round-trip checks remain. See `docs/implementation/kehillah-bet-din-balance-pass.md`.

  **Drafted, not built: "The Returning Husband."** Raised by the user in the same conversation as
  case 4 — a genuine follow-on to case 2 this time, not independent: a husband case 2's DEAD
  branch declared gone returns after his widow has already remarried on the Bet Din's own
  approval. The user's own assessment stands: "that's a really hard one" — it needs case 2's
  outcome (which litigant, which branch, who she remarried) to persist across sessions, which
  nothing in the docket does yet (case 2's own scratch global_vars are cleared at session close).
  Whoever picks this up next needs a real design pass on what persists and for how long before
  writing events, not just a fourth case slot.

  Case 1-3 (dowry, agunah, second wife) were the Part 1 proof-of-concept; case 4 is the first case
  built without a "prove the mechanic" mandate attached, so it's also the first real test of
  whether the case-authoring pattern (litigant creation/picking effect + host/co-judge/resolution
  events + tally-tier Stability/Greatness + docket_draw_effect entry + activity-log loc) scales
  cleanly to new content. It did, on this one data point.

  **2026-09-15 update — cases 5 and 6 added, ck3-tiger-clean, not yet live-tested**, at explicit
  user request (case prompts supplied verbatim, not drafted here). Pool is now six cases; a session
  still hears three of them (`kehillah_bet_din_docket_case_count` is unchanged, per its own
  "documentation value, not a mechanical one" header).
  - **Case 5, "A Cursed Amulet."** A customer accuses a scribe (sofer) of selling him a curse
    disguised as a blessing — nonsense-Hebrew letters in a rhythmic repeating pattern the scribe
    himself can't fully explain, insisting only that he was "channeling the divine names." Three
    genuinely different methods, not three facings of one ruling: studying the text directly
    (Learning 16, the hard route), dismissing amulets' power outright (no check at all, an
    ALWAYS-fail tally penalty for sidestepping the actual question, plus `minor_stress_gain` for a
    ruling judge who personally holds `zealous`/`paranoid` and a real opinion hit — new modifier
    `kehillah_bet_din_dismissed_mysticism_opinion` — from every courtier holding either trait), or
    judging the scribe's own character (Learning 8, a much lower bar, verdict driven entirely by
    `num_sinful_traits`/`num_virtuous_traits`, real vanilla triggers checked against the character's
    own faith). THE KEY MECHANIC: a hidden ground truth is rolled once, at case start, and never
    shown to the player in any tooltip — "the true meaning can be either way" made literal. Only
    the text-study option ever reads it (success reveals it correctly; failure is a fresh, honest
    50/50 guess, not a disguised free answer). Guilty: Cherem (`add_trait = excommunicated`, same
    real mechanic case 4's own cherem branch uses) plus the amulet destroyed (flavor-only, a
    deliberate scope cut mirroring this mod's own established "no create_artifact precedent inside
    a task_contract_reward block" finding — see common/task_contracts/kehillah_task_contracts.txt).
    Innocent: the accuser is reprimanded (`minor_stress_gain`, deliberately much lighter than
    Cherem). Either way, every sitting judge gets a real memory of the case (this mod's first use
    of `create_character_memory` and its first entry in `common/character_memory_types/` —
    `kehillah_bet_din_amulet_case_memory_guilty`/`_innocent`, two fixed-text types picked at
    creation time rather than one type with a triggered description, since a memory's own
    description can be re-read by the UI long after `involved_activity` stops resolving to
    anything). Full account: `kehillah_bet_din_amulet_resolution_effect` (common/scripted_effects/
    kehillah_bet_din_scripted_effects.txt).
  - **Case 6, "The Silversmiths' Quarrel."** One Jewish silversmith's shop is smashed by a gentile
    mob; a rival silversmith is accused of putting them up to it. Three real, distinct Talmudic
    frameworks, not three emotional stances on one question: **Mesirah** (informing on/inciting
    gentiles against a fellow Jew — historically the community's gravest betrayal; Intrigue 14,
    proving actual intent is the hard part), **Gerama** (Bava Kamma's own direct-vs-indirect
    damage distinction — liable for damage caused through an intermediate agent, a real but lesser
    liability than direct damage; Learning 12), or **dismissal** (kin'at sofrim — ordinary trade
    rivalry alone isn't proof of incitement; Diplomacy 10, the skill here is holding the community
    together around an unresolved grievance). UNLIKE every case before it, the tally check's stat
    is NOT uniform across the three options — a deliberate departure from case 4's own uniform-
    Diplomacy precedent, documented as such in the event file's own header, because these three
    really do call on three different kinds of legal reasoning. Mesirah and Gerama both order
    restitution (a real character-to-character `add_gold` transfer, `medium_gold_value`, no
    dedicated "transfer gold" effect exists in the installed game so this is two calls, not one);
    Mesirah additionally adds Cherem on top. Dismissal leaves the accused untouched but costs the
    panel: the uncompensated accuser's opinion of the host (`kehillah_dispute_ruling_disfavor_
    opinion`, reused rather than a new modifier) plus `medium_piety_loss`, the same "ruling away
    from the injured party costs the panel's own standing" shape case 4's own direction 3 already
    established. Full account: `kehillah_bet_din_silversmiths_resolution_effect` (common/
    scripted_effects/kehillah_bet_din_scripted_effects.txt).

  **2026-09-15 follow-up — memories for cases 1-4/6, and a real Bet-Din-to-book payoff,
  ck3-tiger-clean (warning count actually DROPPED, 79 → 65, since the same pass retired
  `kehillah_compose_commentary_decision` below and took its own false-positive `strict-scopes`
  warning with it), not yet live-tested.** Five more memory types (`common/character_memory_types/
  kehillah_memory_types.txt`: `kehillah_bet_din_case1/2/3/4/6_memory` — case 3 declares no
  participants, having none) join case 5's existing guilty/innocent pair, all seven now gated the
  same way: created ONLY on a great- or good-tier verdict, never poor (retrofitted onto case 5's own
  resolution effect too), specifically so "holds one of these memories" reliably means "ruled well."
  That fact is what `kehillah_has_good_bet_din_memory_trigger` (common/scripted_triggers/
  kehillah_scripted_triggers.txt) reads, gating a genuinely new fourth option in `kehillah_book.0002`
  ("Write a Book"'s own inspiration step) — per explicit user request, "draw on a bet din memory of a
  good ruling to improve the quality of your book, particularly for Talmudics and Halakha works."
  Visible only for those two genres, no stat gate and cannot fail (unlike the two existing stat-gated
  options), and pays more than either's own pass value (`kehillah_book_bet_din_memory_gain = 16` vs.
  `kehillah_book_inspiration_gain = 12`) — recalling something that actually happened outranks a
  favorable roll on generic inspiration.

  **`kehillah_compose_commentary_decision` is RETIRED**, same pass, same explicit request ("remove
  the compose commentary skeleton decision while we're at it") — the older, flatter one-click
  "compose a scholarly work" mechanic, superseded now that "Write a Book" is the fully fleshed-out
  version of the same idea (see that decision's own retirement note, `common/decisions/
  kehillah_decisions.txt`, for the full account and the loc/script-value cleanup that came with it).
  `kehillah_write_book_decision` is now this mod's only such decision.

  **2026-09-15, open panel — WHO CAN CONVENE and THE PANEL both loosened,
  ck3-tiger-clean (0 fatal, 0 error), not yet live-tested.** Two separate
  passes, same day, same underlying goal ("frontier communities can still
  call batei din"):
  - **WHO CAN CONVENE**: the Greatness-leadership gate (only the region's
    currently-greatest community could host) is REMOVED — any member of a
    known minhag region may now convene (`activity_kehillah_bet_din_
    conference`'s own `is_shown`, common/activities/activity_types/
    kehillah_bet_din_conference.txt).
  - **THE PANEL**, at explicit user request ("the two co-judges don't need
    to be other community leaders -- they could also be courtiers or
    adventurers, but nearby community leaders are favored"): the co-judge
    `select_character` blocks now rank a merged pool of THREE candidate
    sources — other same-region community leaders (favored, scored
    1,000,000 + Greatness so they always win when available), the host's
    own high-Learning Jewish courtiers, and qualifying independent Jewish
    rulers (landless adventurers or high Learning, the same population
    `kehillah_bet_din_invite_rule_jewish_scholars/_adventurers` already
    draws the open-invite pool from) — instead of requiring three total
    region member communities. `kehillah_region_can_field_bet_din_panel_
    trigger` (common/scripted_triggers/kehillah_scripted_triggers.txt) was
    rewritten to sum these same three pools via a new script value,
    `kehillah_bet_din_available_co_judges_value` (common/script_values/
    kehillah_script_values.txt), so a lone or paired frontier outpost with
    a learned court can now field a panel that a bare regional headcount
    used to refuse outright. Also fixed in the same pass: two broken
    `[GetPlayer.GetPrimaryTitle.GetDeJureLiege...]` loc chains (`activity_
    kehillah_bet_din_conference_host_desc`/`_guest_help_text`) left over
    from the v6-era de jure duchy design and resolving to a blank/"None"
    name ever since the v7 pass flattened every Kehillah county title —
    reported live by the user ("resolving to 'Bet Din of None of'").

  **2026-09-15, both co-judge slots resolving to the same character —
  THREE attempts, first two both disproven live, before landing on the
  actual fix.** First reported playing Prague (Eastern Ashkenaz, exactly
  two member communities — the frontier case THE PANEL above exists for).
  1. First fix attempt: judge_2's own pool build excluded judge_1's pick
     via `scope:kehillah_bet_din_co_judge_1`, which the vanilla schema doc
     claims should be visible across special_guests slots. **Reported
     STILL broken on a second playtest, as Worms** (Western Ashkenaz, SIX
     member communities — ruling out "pool too small" as the cause).
  2. Second fix attempt: replaced the scope reference with a self-
     expiring character variable (`kehillah_bet_din_co_judge_reserved`)
     judge_1 set on its own pick, checked via `has_variable` instead.
     **Also reported broken**, same Worms retest.
  3. **Actual fix**: both exclusion mechanisms most likely failed for the
     same underlying reason — `select_character`'s own effects are almost
     certainly run by the activity-planning UI as repeated live preview
     computation, not committed once, so nothing written by judge_1's own
     evaluation (a scope OR a variable) can be trusted to still be there
     when judge_2's separate evaluation runs. Removed exclusion logic
     entirely: both slots now build the identical three-pool list with NO
     side effects and no cross-slot reads, differing only in `position = 0`
     vs `position = 1` of that same deterministic ranking — the exact
     mechanism this file's original 2026-09-08 single-pool build already
     proved live ("position = 0 for judge_1, position = 1 for judge_2...
     not a second independent search that could collide with judge_1's
     own pick"), now just ranking a 3-pool merge instead of 1 pool.
     ck3-tiger-clean (0 fatal, 0 error), not yet re-tested live -- if this
     one is ALSO wrong, the deterministic-tie-order assumption the
     original build rested on is the next thing to question, not a fourth
     exclusion mechanism.

  **2026-09-15, AI hosting frequency raised, at user request ("increase
  the likelihood of AI deciding to host a Bet Din").** `ai_will_do` was
  already at its ceiling (100, "given selected, always follows through"),
  so the only remaining script-side lever was `ai_check_interval` -- how
  often an eligible character even re-evaluates hosting at all -- lowered
  24 -> 6 months, matching Coronation's own vanilla value (game/common/
  activities/activity_types/coronation.txt) for a comparably significant,
  occasional-not-routine activity. Also removed a stale comment claiming
  eligibility was still "the current Greatness leader among the three
  Sh'um communities... a narrow, infrequent window" -- long superseded by
  both the v6/v7 generalization to all regions and the same day's own
  Greatness-leadership-gate removal above, so real competing-activity
  pressure is now higher than that comment assumed, not lower.
  Separately: confirmed against the installed game (grepped common/ and
  events/ for start_activity/create_activity and any activity-cooldown
  effect, found neither) that CK3 has NO scripted way to force-start an
  activity for a character at all -- hosting can only come from the
  player's own planner UI or the AI's autonomous decision loop, so there
  is no debug event this mod could add to literally force an AI to host
  one. To inspect the co-judge/guest experience directly, host as the
  player (now broadly eligible after THE PANEL above) and use the
  console's `play <id>` to switch into a picked guest once the activity
  starts, rather than waiting on or forcing AI. ck3-tiger-clean.

  **2026-09-17, co-judges are now real declinable invites, not a
  compelled pick -- THE PANEL rebuilt a fourth time, replacing
  special_guests outright.** Follow-up to the two live-tested duplicate-
  pick failures above: asked "is there a way to not force the co-judges
  to come? Should it be an invite? Would that require a total
  restructure?" -- answered with an audit (~84 direct `judge2`/`judge3`
  references across the case-resolution content, many gating which
  narrative branch is even available, not just decoration) showing a
  declinable *special_guest* would need auditing most of that by hand.
  Then asked "how about the two people who accept with the highest score
  become the co-judges? ... cap the number of people who can accept" --
  which sidesteps that audit entirely, and is what got built:
  - **special_guests kehillah_bet_din_co_judge_1/2 removed outright.**
    Every population that used to feed their select_character pools (same-
    region community leaders, the host's own high-Learning courtiers,
    qualifying independent Jewish rulers/adventurers) is now open-invite
    instead, via two NEW guest_invite_rules (`kehillah_bet_din_invite_
    rule_jewish_regional_leaders`/`_courtiers`, common/activities/
    guest_invite_rules/kehillah_bet_din_invite_rules.txt) alongside the
    existing `_scholars`/`_adventurers`. `can_be_activity_guest` and the
    old select_character pools' hand-duplicated eligibility logic are
    both replaced by one shared trigger, `kehillah_bet_din_eligible_
    judge_trigger` (common/scripted_triggers/kehillah_scripted_
    triggers.txt) -- three formerly-independent copies of "who could be a
    co-judge" collapsed into one.
  - **`kehillah_bet_din_open_docket_effect`** (common/scripted_effects/
    kehillah_bet_din_scripted_effects.txt) now decides judge2/judge3 by
    ranking real `ordered_attending_character` (confirmed real vanilla
    iterator, coronation.txt's own precedent) via `kehillah_bet_din_
    judge_score_value` (common/script_values/kehillah_script_values.txt)
    -- region-sharing leaders scored far above courtiers/adventurers, so
    the FAVORED property survives, computed from settled attendance
    instead of a pre-committed pick. This is also what makes it immune to
    the class of bug that broke special_guests twice: nothing here reads
    another slot's still-pending decision.
  - **QUORUM**: if fewer than two eligible people actually show up,
    `invalidate_activity` cancels the whole session rather than let the
    docket run short-handed -- the one guard that lets the ~84 case-
    content references stay completely untouched, keeping the promise
    "the docket only ever runs with a full panel" true by construction
    instead of by audit. Halachically apt besides: a court that can't
    muster three is not a valid Beit Din.
  - **`max_guests` 5 -> 6**, `reserved_guest_slots` removed (nothing left
    to reserve room for) -- the literal answer to "cap the number of
    people who can accept."
  - Discovered along the way: script VALUES do not support
    `save_scope_as` (ck3-tiger: "unknown token") -- unlike TRIGGERS,
    which do support $PARAM$ substitution (this mod's own established,
    confirmed-safe pattern) and do NOT need scope-saving at all when the
    parameter is just `root`, since root is fixed to a script's original
    invocation scope and is unaffected by nested scope-shift blocks.
    kehillah_bet_din_eligible_judge_trigger takes a real
    $HOST$ parameter for this reason; kehillah_bet_din_judge_score_value
    (a value, not a trigger) reads scope:host directly instead, since its
    one real caller already provides it natively.
  ck3-tiger-clean (0 fatal, 0 error, same 63-warning baseline), not yet
  live-tested.

**Needs more than one Kehillah on the map, or a regional anchor to travel
to — natural Phase 2/3 content, not v1:**
- **Inter-communal correspondence/responsa network.** Sister communities
  in other cities exchange letters, aid, and rulings (historically this is
  what the Cairo Geniza actually preserves). Arguably the truest expression
  of "diaspora as differentiator," but only means something once multiple
  Kehillot exist to talk to.
- **Craft/guild specialization per family.** Different notable families
  specialize (goldsmith, physician, textile trade) — variety pass on top
  of the Prosper pillar's baseline economy.
- **A second starting scenario: Kehillah of Troyes, c. 1070+, led by
  Rashi.** Checked and ruled out for the Worms 1066 scenario specifically
  — he'd returned to Troyes by 1065 and hadn't founded his own yeshiva
  yet (1067–1070) — but he's a strong real candidate for his own scenario
  once this mod supports more than one starting Kehillah. See
  docs/scenarios/worms-1066.md's backlog note for the sourcing.
- **Pilgrimage**, reusing the vanilla Pilgrimage activity — travel to
  Jerusalem or a great yeshiva for Learning/Influence/artifacts. Lands
  better once Phase 2's academies exist as real destinations.

  **2026-09-15 — "Learn Torah" v1 SHIPPED, ck3-tiger-clean, not yet live-tested.** Raised as a
  design sketch, spiked ([docs/spec/spike-book-inventory.md](docs/spec/spike-book-inventory.md)),
  confirmed by the user as the general umbrella all three rabbi tracks study through, then built
  the same day — the "first version" of the spike's own recommended lighter path, per explicit
  user request.

  **The track split this depends on shipped in the same pass**: `kehillah_rabbi_trait` (common/
  traits/kehillah_traits.txt) is now parshanut/talmudics/hashkafa, not parshanut/talmudics/halakha
  — Halakha is RETIRED as a separate track and merged into Talmudics (every place that granted both
  at once, chiefly the Bet Din docket's own per-case XP grant, now grants talmudics alone, at the
  SUM of the two old amounts, so total payout is unchanged), and Hashkafa takes its vacated slot,
  with its own distinct track bonus (`opinion_of_different_faith`, a real vanilla field, not
  invented) reflecting worldview broadened by engaging outside wisdom rather than more of either
  surviving track's own flavor. "Write a Book" (`events/kehillah_book_events.txt`) follows the same
  rename — its old Halakha genre is now Hashkafa, re-flavored (philosophy/mysticism artifact
  descriptions and modifiers, not legal-authority ones) rather than just relabeled. Also deleted in
  this pass: `common/scripted_effects/kehillah_rabbi_book_effects.txt`, found to be dead code from
  before "Write a Book" was unified into one chain — defined, never called anywhere.

  **The community library is real, per the spike's own recommended shape**: a `variable_list`,
  `kehillah_library_works`, on each community's primary title (not a character, not a real
  artifact) — six new triggers (`kehillah_owns_/missing_<track>_work_trigger`, common/scripted_
  triggers/kehillah_scripted_triggers.txt) read it. Twelve real works, four per track (Targum
  Onkelos/Mekhilta/Genesis Rabbah/Pirkei De-Rabbi Eliezer for Parshanut; the Mishnah/Jerusalem
  Talmud/Babylonian Talmud/Halakhot Gedolot for Talmudics; Sefer Yetzirah/Saadia Gaon's Emunot
  ve-Deot/Bahya ibn Paquda's Chovot HaLevavot/Yehuda Halevi's Kuzari for Hashkafa) — the same
  curated-real-corpus idiom the Translation Contract already established. Every community starts
  owning exactly two (Targum Onkelos, the Mishnah — `kehillah_seed_starting_library_effect`, common/
  scripted_effects/kehillah_library_effects.txt, called once per registered community from
  `kehillah_on_game_start`); Hashkafa starts with nothing at all, and everything else across all
  three tracks must be studied for or acquired, per the user's own "gated on actually having books"
  request.

  **Two flat decisions** (`common/decisions/kehillah_learn_torah_decisions.txt`, events in
  `events/kehillah_learn_torah_events.txt`) — deliberately ONE decision opening ONE event each,
  not a multi-step chain, the same shape "Write a Book" itself started as before it grew into one:
  - `kehillah_learn_torah_decision` — study a track the community's library already owns a work
    for (gated on `has_trait = kehillah_rabbi_trait`, matching "Write a Book"'s own gate exactly,
    not a looser learning-only alternative); a Learning check picks pass/fail XP into that track,
    naming which of the track's owned works was actually studied.
  - `kehillah_acquire_torah_work_decision` — commission a copy of a work not yet owned, for gold,
    gated on the Sofer's Workshop's own `kehillah_has_scriptorium` parameter (tier 2) — exactly the
    building the spike found already carrying the right pre-existing flavor comment ("texts copied
    here circulate to other communities") for this, unused until now.

  **Deliberately NOT in v1, per the spike's own tiering and explicit scope discipline**: no
  per-work choice in the Acquire decision (it picks a random missing work within whichever track you
  choose, not the exact title); no Sefer Torah requirement (a separate, easy, low-risk piece the
  spike explicitly scoped itself away from); no real spawned book artifacts (the spike's own
  "cheaper than expected" full-artifact path, `artifact_succession_title`, remains a real upgrade
  option, not built here). Destination-travel (below) and already-studied tracking (below) were
  both v1 gaps too, and both shipped the same day at user follow-up request.

  **2026-09-15 follow-up — travel to study elsewhere, and already-studied tracking, both SHIPPED,
  ck3-tiger-clean, not yet live-tested.**
  - **`kehillah_visit_library_interaction`** (common/character_interactions/kehillah_character_
    interactions.txt) is the destination-travel half the spike flagged as separately provable —
    proved the SAME way, but lighter than expected: not the Bet Din Conference's own full
    activity_type machinery (host, guest list, phases), but `start_travel_plan` directly, the real
    vanilla effect `common/scripted_effects/00_task_contract_scripted_effects.txt`'s own
    `governor_contract_travel_or_progress_effect` already demonstrates ("if not already there,
    travel with `on_arrival_event`; else fire it directly"), reused verbatim. Reuses `kehillah_view_
    communities_interaction`'s own already-verified target-search mechanism (same file) to pick a
    destination community, filtered to ones whose library actually holds something. Which community
    is stored as a character variable holding a TITLE, not a saved scope — travel can take real
    in-game time, well past this mod's own proven same-session scope-persistence guarantees — and
    the CURRENT holder is read at arrival, so a succession at the destination mid-journey doesn't
    break anything. The return trip is a second, explicit `start_travel_plan` issued once study
    resolves (`events/kehillah_learn_torah_journey_events.txt`), not a `return_trip` field — that
    field's real semantics could not be confirmed from any installed file (every citation found only
    ever used `return_trip = no`), so this mod does not lean on an unconfirmed default.
  - **The three `kehillah_study_<track>_effect` (common/scripted_effects/kehillah_library_
    effects.txt) are now SHARED** between local study (`kehillah_learn_torah.0001`) and travelled
    study (`kehillah_learn_torah_journey.0001`), parameterized on `$LIBRARY$` (which title's
    collection to read from) — the same parameterized-scripted-effect/trigger idiom this mod's own
    `kehillah_pillar_at_least_trigger` already established, now also applied to the six `kehillah_
    owns_/missing_<track>_work_trigger` entries so both contexts share one trigger family too.
  - **Already-studied tracking**, per explicit user request ("keep track of which books you've
    already studied... a much smaller boost"): `kehillah_studied_works`, a character (not
    community) `variable_list` — what a scholar has personally read doesn't reset when they travel
    or when their own community's shelves change. A repeat pays `kehillah_learn_torah_xp_repeat_
    pass/_fail` (5/2) instead of `kehillah_learn_torah_xp_pass/_fail` (15/5) — roughly a third,
    "a much smaller boost," never zero. Detected per-work inside each track effect's own random_list
    (a literal `is_target_in_variable_list` check per entry, not `target = var:X` with a variable —
    that specific form was checked against the installed game and not found anywhere, so it was not
    risked), signalled to the shared pass/fail block via a plain number variable, not a second flag
    comparison.

  **2026-09-15 follow-up #2 — candidate scoring by unstudied books, SHIPPED that day, then SUPERSEDED
  the SAME day by follow-up #3 below** when the interaction it scored was itself retired. Kept here,
  struck through in spirit rather than deleted, for the record: it scored `kehillah_visit_library_
  interaction`'s own target-search list on unstudied-work counts per track via three transient
  character variables read by both `ai_accept`'s modifiers and their own `.MakeScope.Var(...)` display
  text. The interaction this scoring lived on no longer exists; see follow-up #3 for what replaced
  both the interaction and this scoring mechanism together.

  **2026-09-17 library book levels** what if we gave books in Kehillah libraries levels. Before studying a level 3 book of parshanut, you need to study a level 2 book of parshanut, and so on. This would represent complexity of a text. We should also have inventory management. I think the level of your bet midrash should affect how many books you can have. And how many books you have, modified by their level, affects your greatness and the attractiveness of your kehillah to other scholars who want to study in a yeshiva to level up their rabbinics skills. Studying higher level books should give more xp, and maybe once you max out a track it gives you another benefit--like a temporary skill boost.

  **2026-09-15 follow-up #3 — the journey rebuilt as a real activity_type, ck3-tiger-clean, not yet
  live-tested**, at explicit user request: "the interaction is awkward. Maybe we should make it
  another activity like bet din? But with more targets than just your home community" — and
  separately, "studying should happen when you reach the target court, not when you return home"
  (which, per `kehillah_visit_library_interaction`'s own retirement note, was already true of the
  interaction's own `on_arrival_event` — not a bug this rebuild fixed so much as a property the
  activity delivers more directly, `on_phase_active` only ever firing once the host has arrived).
  - **`activity_kehillah_learn_torah_journey`** (common/activities/activity_types/kehillah_learn_
    torah_journey.txt) replaces the interaction outright — retired the same pattern this mod already
    uses for a retired decision (full account in the interaction's own retirement note, common/
    character_interactions/kehillah_character_interactions.txt). HOST = the traveller, solo
    (`open_invite = no`), unlike Bet Din Conference where the host stays home and guests travel to
    them — the one structural way this activity could not reuse Bet Din's own shape, and the reason
    HOST travel specifically (not just guest travel) needs to work, this build's one real, explicitly
    flagged unverified assumption (this mod's own confirmed-live travel evidence to date is for
    guests travelling to a host, not a host travelling to a self-picked destination — the general
    mechanism is standard CK3 activity behavior, not invented for this file, but not independently
    live-tested here for this specific direction).
  - **`province_filter = all`**, deliberately, despite the schema's own warning against it — none of
    `_activity_type.info`'s other named filters (capital/domain/realm/holy_sites*/domicile*/
    landed_title/geographical_region) can express "wherever any of sixteen scattered, independently-
    ruled communities happens to be," which is this mod's own actual map shape now that the old
    `d_kehillah_<region>` duchies are gone. `is_location_valid` narrows the real candidate set back
    to the registry immediately, bounding the practical cost the same way `kehillah_bet_din_invite_
    rule_jewish_scholars/_adventurers` already accepted for iterating `every_independent_ruler`. The
    AI never pays this cost at all: `ai_province_filter = capital` plus `ai_will_do = 0`, two
    independent reasons the AI can never host this, not one.
  - **`province_score`** now does what the retired interaction's own `ai_accept` modifiers used to —
    ranks candidates by unstudied-work count — but CANNOT reproduce their literal per-track
    breakdown tooltip: confirmed, from a real shipped vanilla example (`hunt.txt`'s own
    `province_score`), to be a plain script value with no `modifier`/`desc` fields anywhere in that
    system, unlike `ai_accept`. A second candidate route (stacking informational `custom_tooltip`
    lines onto `is_location_valid`) was considered and deliberately not taken either — confirmed
    real usage of that pattern is specifically for explaining validity FAILURES
    (`can_start_showing_failures_only`'s own naming), not a general always-on breakdown surface, and
    this file does not guess that it also does the latter. Real, flagged gap, not solved on a guess:
    the exact per-track count now only shows once you have already arrived (each of kehillah_learn_
    torah_journey.0001's own three options still names the specific work found there).
  - **`kehillah_learn_torah_journey.0001`** (events/kehillah_learn_torah_journey_events.txt) no
    longer needs ANY persisted destination variable — the interaction's old `kehillah_journey_
    destination_title` character variable existed only because travel could cross this mod's own
    proven same-session scope-persistence window; firing from `on_phase_active` instead means root
    is already physically at the destination (`root.location`) by the time this event's own
    `immediate` runs, so the destination is looked up fresh, in the same effect chain, every time —
    which registered community's own domicile occupies `root.location`, right now. The "after" block
    is now just `progress_activity_phase_after` (matching `kehillah_bet_din_advance_docket_effect`'s
    own precedent) — the engine's own activity-completion machinery is trusted for the actual trip
    home, not a second hand-built `start_travel_plan` the way the retired interaction needed.

**2026-09-19 — Learn Torah rebuilt as a continuous scheme, `kehillah_study_torah`, ck3-tiger-clean,
not yet live-tested.** At user request, following a discussion of whether Learn Torah (until now a
flat, one-shot decision) should instead work the way base-game "continuous background activity"
mechanics do — the user specifically flagged vanilla's own `learn_language` scheme, and the "By God
Alone" expansion's forthcoming (announced, not yet released) Study Scripture scheme for ecclesiastic
Christian characters, as the closest parallels.

**Self-targeted schemes are real, confirmed vanilla precedent, not a guess** — `study_confucian_
classics` (`common/schemes/scheme_types/tgp_study_scheme.txt`, Tours & Tournaments) is a
`target_type = character` scheme whose own `valid = { scope:target = scope:owner }` makes it a
character's scheme against themselves, and its `on_phase_completed`/`on_monthly`/`on_invalidated`
hook set (progress loops via `reset_scheme_progress = yes` rather than ending) is what `kehillah_
study_torah` (`common/schemes/scheme_types/kehillah_study_torah_scheme.txt`) copies. `kehillah_
learn_torah_decision` now only starts it (`start_scheme` + picking the first work), instead of
resolving a study session itself; `kehillah_acquire_torah_work_decision` and the whole travel-journey
activity (`kehillah_learn_torah_journey`) are UNCHANGED — commissioning a copy has no "continuous"
framing to convert to, and the journey was explicitly out of scope.

**The actual pass/fail and reward logic was deliberately NOT rebuilt** — `kehillah_study_specific_
work_effect` (common/scripted_effects/kehillah_library_effects.txt, unchanged since 2026-09-17 and
still shared with the travel journey) still owns it (a plain `learning >= 10` gate, repeat-vs-first
tiering via `kehillah_studied_works`). Routing the scheme's own probabilistic `scheme_success_chance`
into that gate instead was considered and rejected specifically because the effect is SHARED with
the untouched journey — changing it would have silently changed journey behavior too, not just the
scheme's. `base_success_chance` exists on the scheme purely because every scheme type requires one
(it feeds the UI's own odds display); nothing branches on it.

**Continuing indefinitely once out of unstudied books, with a clearly smaller reward** — explicit user
request ("you should be able to continue the scheme even when out of books, but it should be very
clear that the rewards are now much less"). Needed no new mechanism at all: the pick-next-work step
now draws from every work the library owns, not just unstudied ones, and `kehillah_study_specific_
work_effect`'s own repeat-vs-first tiering (built 2026-09-15, "a much smaller boost, not zero") was
already exactly this. The only real change is surfacing it clearly — the same `kehillah_study_torah.
<track>.<work>_tt` "You take up X" line used since 2026-09-15 now fires at PICK time (naming what's
about to be reread), where before it only fired as an after-the-fact reveal.

**The numeric-ID bridge, and why it's twelve if/elif branches, not a generic lookup** — a scheme
phase and its own `on_phase_completed` are two different script moments, months apart, with no
"phase started" hook to pair with it, so "which work is currently being read" has to be decided once
(at pick time) and read back later (at resolve time). Storing an arbitrary flag reference in a
variable and comparing against it later was already investigated and explicitly rejected once
before, in `kehillah_study_specific_work_effect`'s own 2026-09-17 header ("checked against the
installed game and NOT found anywhere as real precedent"). Rather than re-risking that, `kehillah_
study_current_work_id` is a plain NUMBER (1-12, one literal work per number by fixed convention),
read back via if/elif-per-literal (an effect: `kehillah_study_torah_resolve_current_work_effect`) or
OR-of-AND-per-literal (a trigger: `kehillah_study_torah_current_work_still_owned_trigger`) — more
lines than a generic lookup, but the confirmed-safe shape already used everywhere else in this file
family, not an invented one.

**No cached list, by design — the library query is live, at every pick.** `kehillah_study_torah_
pick_next_work_effect` queries the community's CURRENT `kehillah_library_works` every time it runs
(scheme start, every phase completion, and whenever `on_monthly` detects the current book is gone) —
never a snapshot taken once and reused. This means "detect new books" needs no extra code at all
(the very next pick already sees them); "detect a book donated away mid-read" (relevant now that the
library panel's own donate-for-piety action exists) is the one case that genuinely needed an active
check, so `kehillah_study_torah_monthly_effect` runs `kehillah_study_torah_current_work_still_owned_
trigger` every month and, on a miss, toasts the player and re-picks immediately — `scheme_progress`
itself is left untouched, since it represents time spent at the Beit Midrash, not attachment to one
specific volume.

**Flavor events, not mechanical ones, for the "insight mid-study" ask.** `kehillah_study_torah.0002`
(events/kehillah_study_torah_events.txt) fires from `on_monthly` at a flat 12%/month chance while the
current work is still owned, with a twelve-way `triggered_desc` naming which work the insight is
about — pure flavor, no reward, specifically so it never double-pays what `kehillah_study_torah.0001`
(the real phase-completion resolve+pick event) already pays.

**2026-09-19, same-day follow-up — Learn Torah opened up beyond Kehillah leaders, ck3-tiger-clean,
not yet live-tested.** At user request: "make this available to non-Kehilla ruler Jews too... Jewish
unlanded adventurers can use the books of the kehilla where their domicile is based... Jewish rulers
can use the library of the kehilla in their capital." Three populations now covered, via a new
`kehillah_study_torah_has_accessible_library_trigger` (common/scripted_triggers/kehillah_scripted_
triggers.txt) and matching `kehillah_study_torah_resolve_library_effect` (common/scripted_effects/
kehillah_library_effects.txt): a Kehillah leader's own community (unchanged); a landed Jewish ruler
who is not a Kehillah, via the registered community whose domicile sits in their own capital county;
a landless Jewish adventurer, via the registered community whose domicile sits at their own CURRENT
location instead of a domicile.

**Landless adventurers do not have a domicile at all in vanilla** — checked directly against the
installed game before building on the premise: `estate`/`yurt` (common/domiciles/types/00_domicile_
types.txt) and this mod's own Kehillah domicile type are all gated on holding a noble-family or
landed title, never on `landless_adventurer_government`. Using their current location instead
(the same anchor `kehillah_learn_torah_journey.0001` already uses for an arriving traveller) reads
better anyway for a wandering adventurer, at the cost of the library re-resolving if they wander away
mid-scheme rather than staying fixed for the whole run — which, per the point below, it already does
for everyone, not just adventurers.

**A real scope bug, caught by ck3-tiger, not by inspection.** The first draft of both new
triggers/effects used bare `root` for "the studying character" inside `holder = { domicile.
domicile_location = root.capital_province }`-style checks. That is exactly the confirmed-safe idiom
`kehillah_bet_din_available_co_judges_value` already established elsewhere in this file — EXCEPT that
idiom is only safe when root, at the point of the call, already equals the right character, and here
it sometimes did not: `kehillah_study_torah_monthly_effect` runs inside the scheme's own `on_monthly`
hook, where root is the SCHEME itself, not the owner. Fixed by giving both a `$CHARACTER$` parameter
(this mod's own established $PARAM$-substitution idiom) instead of guessing root vs. `this` per call
site — every caller now passes whichever reference is actually stable there: `root` from the
decision's own effect or the phase-completion event's option (both genuinely stable), `scope:owner`
from the scheme's own `valid` block and from `kehillah_study_torah_monthly_effect` (both natively
provided/already saved, and — unlike root or `this` — correct no matter how deeply the parameter is
later referenced inside the callee).

**No persisted "which library" variable, deliberately.** `kehillah_study_torah_resolve_library_effect`
is re-run fresh every time a library is needed (the decision's own effect, every phase completion,
every monthly tick) rather than resolved once and remembered — the same "live query, not snapshot"
choice `kehillah_study_torah_pick_next_work_effect` already made for "which work," now extended to
"which library" too. This is what lets a moved capital or a relocated adventurer be handled by simply
re-running the same search next time, with no separate move-detection code of its own; a title-valued
character variable (the retired `kehillah_visit_library_interaction`'s own approach) was considered
and rejected specifically because that mod's own reason for persisting one — surviving a real-time gap
between two different effect chains — does not apply here.

**2026-09-19 — Starting library seed randomized, ck3-tiger-clean, not yet live-tested.** At user
request ("mix it up... each community gets random books from the initial list... expand the initial
list") — every community used to get the literal same two works (Targum Onkelos + the Mishnah,
2026-09-15's own seed). `kehillah_seed_starting_library_effect` (common/scripted_effects/kehillah_
library_effects.txt) now rolls a count of 1-3 (equal odds) and draws that many DISTINCT works from
the 8-work Parshanut+Talmudics pool via a new `kehillah_seed_one_random_torah_work_effect` (called
1-3 times per community), using the same trigger-filtered `random_list` idiom `kehillah_study_torah_
pick_next_work_effect` already established, so a work already drawn can never be drawn again in the
same seed. Asked the user explicitly rather than deciding silently: **Hashkafa stays OUT of the
random pool**, preserving 2026-09-15's own deliberate "Hashkafa starts at zero" scarcity design
(kehillah_scripted_triggers.txt's own header, just above the six `kehillah_owns_/missing_<track>_
work_trigger` entries) — the user chose to keep it rather than open Hashkafa to the starting draw
too. Corpus itself is unchanged (still the same 12 real works); "expand the initial list" meant
growing the pool a community's start can draw from (2 fixed → 8 eligible), not adding new works to
the corpus, which nothing in the request actually asked for.

**2026-09-19, SAME-DAY FOLLOW-UP — the Talmud corpus split into Sedarim, and three anachronistic
Hashkafa works date-gated, ck3-tiger-clean, not yet live-tested.** Two user requests handled together
since they both touch the same 12-work corpus the entry above just finished tuning: "can we split up
the Talmuds into different Seders or Mashectot?" and, separately, "exclude the Kuzari and anything
else written after 867 from the initial pool... have a creatable pool of books that can become
available later... replace them in the initial pool though." Corpus grew from 12 real works to 23 —
every file that enumerated the twelve by literal flag (the owns/missing triggers, the acquire event,
the travel journey's tooltip/is_location_valid/province_score, the study scheme's numeric-ID bridge,
the unstudied-count script values, the map-view GUI's per-work donate/studied functions, the donate
confirmation event, and all their localization) needed the same mechanical expansion — done with a
small Python script (not by hand) specifically to keep 11 near-duplicate blocks consistent instead of
risking a typo'd flag name in one of them; ck3-tiger came back clean on the result.

**The split itself, per the user's own choice ("keep Mishnah together, split Bavli and Yerushalmi")**:
the Mishnah stays one work; the Babylonian Talmud splits into all six of its real Sedarim (Zeraim,
Moed, Nashim, Nezikin, Kodashim, Tahorot — the same six volumes a real Vilna Shas edition prints, even
though its own Gemara only substantially covers four of them, Zeraim/Tahorot being mostly Mishnah-only
outside Berakhot/Niddah respectively); the Jerusalem Talmud splits into only the four Sedarim it
actually has real Gemara for (Zeraim, Moed, Nashim, Nezikin — Kodashim/Tahorot were not invented for
it, since it has none). This is a documented assumption about seder-level granularity and which
Sedarim to include for Bavli, not independently confirmed with the user beyond the two questions
actually asked (Seder- vs. Masechet-level granularity, and which texts to split) — flagging it here in
case Masechet-level (individual tractate) granularity turns out to be wanted later, which would be
another full pass of the same shape, not a small follow-up.

**The date-gating, per the user's own choice of mechanism ("direct current_date gate")**: Emunot
ve-Deot (933), Chovot HaLevavot (~1080) and Kuzari (~1140) are genuinely anachronistic before their
own real composition year, not just before 867 — Chovot HaLevavot and Kuzari are even later than the
flagship Worms 1066 start, so this was a real latent anachronism the acquire decision could already
trigger, not only a hypothetical concern for an earlier bookmark. `kehillah_missing_hashkafa_work_
trigger` (common/scripted_triggers/kehillah_scripted_triggers.txt) and the acquire event's own Hashkafa
option (`kehillah_acquire_torah_work.0001.c`, events/kehillah_learn_torah_events.txt) both gate each of
the three behind `current_date >= <year>.1.1` directly, ANDed with the existing not-owned check — no
new state, unlike the alternative (a global unlock list plus an announcement toast) the user was also
offered and did not choose. **Replacements, to keep Hashkafa's own immediately-available roster at
four works instead of dropping to one**: Hekhalot Rabbati, Shi'ur Qomah (Merkabah/Hekhalot mysticism,
Talmudic-Geonic era) and Sefer HaRazim (an ancient Jewish magical-cosmological text, ~3rd-4th century)
— all three real, documented, pre-867 texts, proposed by the assistant and confirmed by the user before
writing any content. Hashkafa is still excluded from the community-seed random pool entirely (the
entry above), so this backfill matters for the acquire decision and the travel journey, not the
starting-library roll.

**2026-09-19 — "Found a Jewish Community" shipped for rabbinic landless adventurers, ck3-tiger-clean,
NOT YET LIVE-TESTED** (still true as of 2026-09-20 evening — see the correction below), at user request ("create a 'found a jewish community' decision for Rabbinic
adventurers"). This resolves v2 spec section 5.1's own "open technical question, not solved here" —
what actually places a new landless title at a chosen location — which had sat unanswered since that
spec was written, flagged as "residual risk, not a blocker." Checked directly against the installed
1.19 files before building anything: vanilla's own `create_adventurer_title` (the engine effect behind
"Abandon Realm to Become an Adventurer" and every other laamp-creation path, `common/scripted_effects/
07_dlc_ep3_scripted_effects.txt`) is genuine, general-purpose runtime title creation — no landed_titles
entry backs the title it produces, unlike this mod's own sixteen pre-authored `c_kehillah_*` titles
(`common/landed_titles/kehillah_landed_titles.txt`), so a Kehillah can now be founded literally
anywhere a landless adventurer is standing, not just at one of the sixteen.

**Scope shipped**: `kehillah_found_community_decision` (`common/decisions/kehillah_found_community_
decisions.txt`) and `kehillah_found_community_effect` (`common/scripted_effects/kehillah_found_
community_effects.txt`) — this is specifically v2 spec section 5.1's "landless character founds a
title" primitive in its simplest form (founding from nothing), NOT the "Found a Sister Community"
variant still listed below in the backlog (an existing Legendary-Prosperity/Greatness Kehillah sending
a courtier elsewhere) — that variant is unbuilt and can reuse the same effect once it exists. **The
gate**: `is_rabbinic_authority_jewish_trigger` (rabbinism/kabarism/merkabah specifically — the faith
half of "rabbinic") AND `kehillah_leader_is_rabbinic_trigger` (this mod's existing personal bar for
"reads as a rabbi": the trait, `theologian`, top-two Learning education, or `learning >= 12` as
fallback — reused rather than re-invented, so a founder and a credible Chief Rabbi candidate are held
to literally the same definition) AND `has_government = landless_adventurer_government` AND ten Jewish
camp followers. It also requires the camp's current location not already to host a registered
Kehillah, preventing duplicate communities in one place. The founding
effect mirrors `kehillah_on_title_gain`'s own body (`common/on_action/kehillah_on_actions.txt`) almost
exactly — `change_government`, `kehillah_restore_quarter_effect` (a safe no-op with no prior building
record), `kehillah_init_pillars_effect`, leader-flavor — plus the three follow-up calls that on_action's
own comments already flagged as required "if Wave 5 ever adds founding" (registering into
`kehillah_registered_communities`, seeding the starting library, refreshing the map-view mirror). Also
extended `is_kehillah_title_trigger` (`common/scripted_triggers/kehillah_scripted_triggers.txt`) with an
additive `is_target_in_variable_list` branch alongside its sixteen hardcoded names, so a founded
community is recognized everywhere that trigger is checked (domicile naming, the two on_title_gain
hooks) exactly as the original sixteen are — the original name-based check's own documented reason
(answerable during history execution, before the registry exists) is untouched for those sixteen.

**A real bug caught before it ever reached a running game**: the first pass called
`kehillah_restore_quarter_effect` without first setting `scope:kq_title`, the scope name that effect's
own restore-track calls read — `ck3-tiger` flagged it immediately as a `strict-scopes` warning (0
fatal/0 error throughout, but this one warning was real, not a false positive per this repo's own
"verify before patching" norm). Fixed by saving the newly created title as `scope:kq_title` before the
restore call, matching exactly what `kehillah_on_title_gain` already does. Exactly the kind of mistake
CLAUDE.md's testing section exists to catch standing still, without ever booting the game.

**Deliberately NOT built**: AI eligibility (`ai_potential = { always = no }`) — this is a genuinely new,
unverified primitive (`create_adventurer_title` has never been called from this mod before), and
CLAUDE.md's own guidance treats succession/government-law code as this codebase's highest-risk area,
needing a live playtest before it's trusted at all, let alone handed to every AI-played rabbinic
landless adventurer on the map at once. Also not built as of 09-19: a dynamic, location-based title name.
**AI ENABLED 2026-09-23**, per Daniel's decision, once the 09-23 live-test pass met this
paragraph's own stated bar. `ai_potential` mirrors `is_shown`'s core eligibility (adventurer
government + rabbinic leader); `is_valid`'s gates (ten Jewish followers, no existing community at
the location) apply to the AI exactly as to the player. `ck3-tiger` 0 fatal/0 error. Not yet
live-verified for AI use specifically (single-run player verification only) — Daniel's own call
was to ship it and watch `error.log` for anything a many-AI-characters-at-once scenario surfaces,
rather than gate on another live pass first.

**2026-09-20 — a Codex session claimed a live PASS on this path, renamed `c_kehillah_worms` to a duchy-tier
`d_kehillah_worms`, and both claims were wrong; reverted and re-fixed the same day.** Daniel re-ran the
decision himself: still Game Over, and no county-based name. Full account in
`docs/testing/2026-09-20-found-community-live-test-log.md` ("Correction"). Short version: (1) county-tier
landless titles are fine — Worms has been one since 09-07 through three live playtests, vanilla's
`c_nf_yamato` is one — and the Isaac Game Over was caused by that session re-adding `title_tier = duchy`
to `kehillah_government.can_get_government`; everything Worms-related is back to the 09-07 shape.
(2) The real founding bug was title ordering: the founder already holds a `d_laamp_*` title, the new
community title was never made primary and the old one was never destroyed, so `add_realm_law` hit
the wrong title and both titles ended up with invalid succession. `kehillah_found_community_effect`
now mirrors vanilla's own adventurer-becomes-landed teardown: create → `set_primary_title_to` →
destroy the old adventurer title → `change_government` → `add_realm_law`, with `debug_log`
breadcrumbs. (3) The title name is now `Kehillah of [kehillah_founding_county.GetNameNoTierNoTooltip]`
(county, captured before creation, vanilla's `adventurer_name_010` mechanism) — a fresh later re-test
confirmed it renders as intended. The same re-test confirmed the old title is destroyed, the founder
does not Game Over, and the standard Kehillah decisions appear; the Worms bookmark also remained stable
past 1066-10-01. A dedicated test start `bm_1066_kehillah_founder_test` (rabbinic adventurer
"Yitzhak", fixture title `d_kehillah_founder_test`, placeholder portrait) exists for exactly this
check; whether it should ship to players or be console-only is an open call (BLOCKERS.md). ck3-tiger
0/0.

**2026-09-20 evening — ROOT CAUSE of the founding Game Over, and the fix.** The 12:49 re-test above
was already running on the fixed build; here is why it passed. The ordering fix was necessary but not
sufficient: the real decision still Game-Overed 15-25 days later. Eleven scripted live probes
(subagent-driven, `run <file>.txt` + `debug_log`; full sequence in the test log's "Root cause and
fix") found the second bug: the founder ended up in `kehillah_government` with **no domicile** —
`change_government` never creates one, it only destroys the adventurer's camp — and the engine
silently resets a domicile-government with no domicile to feudal, which for a landless title is the
"lost all titles" Game Over. Nothing in script can create a domicile after the fact (no such effect
exists; confirmed against the engine's own `script_docs` output). The fix is a parameter no vanilla
script uses: `create_adventurer_title = { government = kehillah_government }` creates title +
government + Jewish Quarter in one engine operation. Verified on a fresh launch via the real UI
decision: "Rav Yitzhak of the Kehillah of Worms", Communal Realm, Jewish Quarter Level 1, Kehillah
decisions live, ran to Oct 1067 with no Game Over; Worms control unaffected. Same commit:
flavorization no longer tier-gated (runtime titles are duchy-tier, so the founder read as "Duke"),
title name via `GetNameNoTierNoTooltip` ("Kehillah of Worms", not "Kehillah of County of Worms").

**2026-09-20 later — title tier unified at duchy, per Daniel's decision.** All fifteen
pre-authored communities now use `d_kehillah_*` IDs, matching the runtime duchy created by
`create_adventurer_title` in Found a Jewish Community. The earlier county-tier Worms
regression above was caused by a government eligibility gate, not by duchy rank; that gate
remains tier-agnostic. The flat, landless title layout and each real host county's ownership
are unchanged. CK3's alternate `create_dynamic_title` rejected `tier = county` in both
ck3-tiger and a live console probe; the briefly prototyped finite county-slot approach was
discarded after Daniel chose duchy parity. See
[docs/spec/v14-kehillah-title-tier.md](docs/spec/v14-kehillah-title-tier.md).
  **Source-verified and ck3-tiger-clean (0 fatal/0 error); Daniel will run the
  fresh live regression manually.** Kehillah leaders now receive plain
  commoner portrait clothing instead of ducal attire, and Isaac's bookmark
  placeholder no longer wears royal clothing. The portrait appearance also
  awaits Daniel's visual check.
The title-ID change requires a new campaign rather than an old `c_kehillah_*` save.

**2026-09-20, that live regression — two real bugs found and fixed, unrelated to duchy
tier.** Daniel reported every Jewish Quarter building reading as locked despite a Level 1
Synagogue. Subagent-driven live diagnosis (both a freshly founded Frankfurt community and a
brand-new Worms 1066 start) found:
1. **The external-slot lock is real and was present on Worms too, not just founded
   communities** — so this was never a duchy-tier regression at all. `base_external_slots = 6`
   (`common/domiciles/types/kehillah_domicile_types.txt`), added 2026-09-17 on the assumption it
   alone sets a domicile's starting unlocked-slot count, left every external slot — all six,
   including the first — stuck on vanilla's generic "Locked Slot" state; hovering showed the
   engine's own "New Slots can be unlocked by upgrading the central Domicile Building" tooltip.
   Every vanilla domicile type actually pairs a small `base_external_slots` (2) with a
   `domicile_external_slots_capacity_add` character modifier on its tier-1 main building — this
   mod had removed that modifier on 2026-09-17 and never replaced it. Fixed by adding
   `domicile_external_slots_capacity_add = 6` to `kehillah_synagogue_01`
   (`common/domiciles/buildings/kehillah_domicile_buildings.txt`), which inherits automatically
   to every later Synagogue tier per `_domicile_buildings.info`'s own inheritance rule for
   `character_modifier`. Not yet re-verified live.
2. **Founded communities were never actually recognized as Kehillah titles.** The 2026-09-19
   addition to `is_kehillah_title_trigger` (`common/scripted_triggers/kehillah_scripted_
   triggers.txt`) checked `is_target_in_variable_list`, the plain/character-scope checker, against
   `kehillah_registered_communities` — a list populated with `add_to_global_variable_list`. CK3
   has three separate, non-interchangeable variable-list namespaces (confirmed against the
   installed 1.19 files' own generated `logs/triggers.log`: `is_target_in_variable_list`,
   `is_target_in_local_variable_list`, `is_target_in_global_variable_list` are three distinct
   entries), and checking the wrong one doesn't error, it just always returns false. Live:
   `kehillah_debug.61` reported "primary title is NOT registered" for a freshly founded
   community, and `error.log` filled with 22,000+ lines of `kehillah_domicile_name_vanilla_
   fallback` loc errors from `KehillahDomicileName` falling through every single frame the
   domicile panel was open. Fixed by changing the check to
   `is_target_in_global_variable_list`, matching the `add_to_global_variable_list` call it reads
   back. This bug is independent of bug 1 (Worms hit bug 1 without ever touching this code path)
   and was masking bug 1's own symptom on the founded-community repro case with a second, louder
   one. Not yet re-verified live.

**Remaining founder-path work: LIVE-TESTED PASS, 2026-09-23** — all six items below are now
confirmed, via a subagent-driven pass on `bm_1066_kehillah_founder_test`. Full account:
[docs/testing/2026-09-23-founder-path-cleanup-live-test-log.md](docs/testing/2026-09-23-founder-path-cleanup-live-test-log.md).
The `kehillah_restore_quarter_effect` removal and the tooltip-hover fix both held up as designed
(0/0 error growth on hover, 0 restore errors and all six breadcrumbs on taking the decision). The
new gates (ten Jewish camp followers, no registered Kehillah already at the location) gate
correctly in both directions. The two 2026-09-20-later fixes ("Ungating domicile buildings":
external-slot unlock, community-registration namespace) both hold live too. A month-plus run (15
Sep 1066 → 7 Oct 1067) produced no Game Over, with normal downstream community flavor events
firing.

**Two real bugs found and fixed in the course of this pass, both re-verified live:**
1. `d_kehillah_founder_test`'s `capital` was `c_worms` — the founder always spawned standing on
   top of Isaac's already-registered Kehillah of Worms, so the new empty-location gate
   permanently (and correctly) refused him. Fixed: `capital = c_frankfurt`
   (`common/landed_titles/kehillah_landed_titles.txt`).
2. The 2026-09-20 tooltip fix was incomplete: `hidden_effect` alone suppresses only the block's
   own tooltip *summary line*, not per-frame evaluation of everything nested inside it — opening
   the decision's confirmation dialog (distinct from hovering the list row, which is all the
   09-20 pass checked) produced 127k+ new `error.log` lines from one ~10-second view, worse than
   the original bug. Fixed by gating the whole block on `exists = scope:kehillah_new_community_
   title` (`common/scripted_effects/kehillah_found_community_effects.txt`), this mod's own
   established idiom for a possibly-not-yet-existing scope. `ck3-tiger` 0 fatal/0 error
   throughout (56 warnings post-fix, down from 57).

**Still genuinely open, unaffected by this pass:** no founded-community *succession* has ever
been live-tested (this pass ran past the founding, not past a leadership handoff). The fixture
bookmark remains player-visible (Daniel's call, 2026-09-23 — see BLOCKERS.md). AI eligibility,
open as of this pass, was enabled separately the same day — see the "AI ENABLED 2026-09-23" note
earlier in this section.

**Partly resolved, and reopened by the first playtest:** open,
community-wide leadership succession (any notable family can be
appointed, not just the outgoing leader's own).

The part that *is* resolved is the one that worried us: it needs no
separate "rival family head" playable mode. Appointment-based succession
(`succession_appointment`, the same framework vanilla uses for
administrative governors) has no "losing candidate who keeps playing a
demotion" case to design for. There is one outcome per vacancy and the
player becomes it. That still holds.

**UPDATED 2026-09-07 — the premise below turned out to be wrong; see the
current-state note at the top of this file for the full correction.**
`holder_court_position` does work, and `kehillah_leadership.txt` now
uses it — the community's officers are genuinely in the candidate pool,
not just family. What's actually still open is verifying this live with
a test built to distinguish "the Shtadlan won because merit really
outscored inheritance" from "family happened to outscore the Shtadlan
this one time too" — see the near-term TODO. Section 2c of the
implementation doc still documents the (now moot) three-routes analysis
for historical reference, not as a live task list.

~~**What is not resolved is getting the notable families into the
candidate pool in the first place.** The Phase 1 implementation assumed
the community's officers would qualify through the
`holder_court_position` category; that category is documented but not
implemented, and using it crashed the game. Succession is family-only
today. This is back on the critical path for Phase 1 rather than being
backlog — see the current-state note at the top of this file and section
2c of the implementation doc for the three candidate fixes.~~

**Track to revisit once released, not buildable yet:** CK3's upcoming "By
God Alone" expansion (dev diary, unreleased as of this writing) introduces
Ecclesiastical Titles (`clerical_region_titles`), a Clerical Appointment
score picking the next officeholder from a broad clergy pool, and a
Cathedral Complex Domicile that persists and grows independent of any one
office-holder — i.e. Paradox's own native version of almost exactly what
Phase 1 approximates today with a forked succession_appointment entry plus
a manual domicile-copy effect. The dev diary explicitly calls out
`clerical_region_titles` as intended for mod reuse. Once this ships,
revisit whether it offers a cleaner substrate than our custom Kehillah
title/domicile plumbing — but nothing in Phase 1 should wait on it.

That last point is worth restating now that the first playtest has
found the family-only succession problem, because the temptation to wait
is real. The Clerical Appointment score — picking an officeholder from a
broad clergy pool, with no dynastic component — is Paradox solving
exactly the problem Phase 1 just ran into, and it would likely solve it
better than any of our three workarounds. It is also unreleased, with no
date. **Build the workaround anyway.** Heir designation is small, it is
independently worth having as a player-facing feature, and if By God
Alone eventually makes it redundant, a small forked interaction is a
cheap thing to have thrown away. The alternative is a mod whose central
promise stays broken for an unbounded period.

**Bigger, and overlaps a system already scheduled later — don't build twice:**
- **Takkanot/Synod as a Bet Din Conference activity variant, 2026-09-23 (Daniel's idea) —
  DEFERRED pending the "By God Alone" DLC (expected ~1 week out as of this writing).** Instead of
  a separate regional-council mechanic, a special Bet Din activity type callable by the
  highest-Standing community leader in a region, producing binding takkanot the same way the
  existing Sh'um Bet Din does (v4 spec) but without needing a pre-authored `d_kehillah_shum`-style
  duchy grouping. Open question, and the reason to wait: what defines "a region" for who can call
  it and who it binds — Ashkenaz-wide is one option, but Daniel's own instinct is this might map
  more naturally onto a **rite** once one exists (Ashkenazi rite, Sephardi rite, Bavli rite,
  possibly player-formable), which is a cleaner, more mechanically real scoping unit than a
  hardcoded region list. If the DLC restructures faiths/tenets/rites as expected, this could
  resolve for free; building region-scoping logic now risks throwing it away regardless. Unlike
  the Clerical Appointment/`clerical_region_titles` precedent elsewhere in this file (where
  "build the workaround anyway" was the right call because the mod's central promise was broken
  without it), nothing here is currently broken by waiting — Sh'um's existing per-title symmetric
  takkanot mechanism still works fine in the meantime.
- **Legends system integration** (martyrs, great sages memorialized for
  lasting bonuses) — pair with Phase 4/5, where persecution and memory are
  the actual theme.
- **Voluntary "found a sister community" expansion.** A lighter, non-crisis
  version of Phase 4's Unlanded Migration Journey. Fold into Phase 4 rather
  than building two migration systems. **The underlying "place a new Kehillah
  title" primitive this depends on now exists** — see the 2026-09-19 "Found a
  Jewish Community" entry above (`kehillah_found_community_effect`, common/
  scripted_effects/kehillah_found_community_effects.txt) — so this item is now
  "send a courtier + endowment, gated on Legendary Prosperity/Greatness, then
  call the existing effect," not "solve title placement from scratch."

## Explicitly not scheduled yet

- **Loading screen tips, and a pass over the learning tooltips (Daniel, 2026-12-22): wait until
  the features are more stable.** Tips: about 12 to 15, reusing short game concepts (Mutual Aid,
  Parshanut, Talmudics, the Four Captives) plus new ones for the Kehillah, the three pillars, the
  Bet Din, semicha, the Quarter and succession. No odds or percentages. Vanilla numbers its tips
  LOADING_TIP_0 to LOADING_TIP_150 in localization/english/load_tips/load_tips_l_english.yml.
  Check in game whether the engine picks up numbers that do not directly follow 150.

Anything not listed above (additional overlays beyond the three named,
further survival-loop depth, multiplayer considerations, etc.) is out of
scope until the phases above are further along.
