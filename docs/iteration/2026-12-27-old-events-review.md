# Old events that could be improved

**Status:** review notes, 2026-12-27. Nothing here is approved or built, and no game file was changed. Read from script and text only; nothing was played.

**Covered:** 62 event files: the three holiday files, and 59 others whose script is mostly older than 10 December. They hold 269 visible events and 93 hidden ones.
**Left out:** Bet Din cases, debug files, our copies of vanilla events (kosher feasts, hunts, tours, adventurers), files mostly written since 10 December, and files with real work this week (accusation, candidacy, crisis openings and race, decrees, expulsion, mob, mutual aid, revival, writing and the new systems).

"Old" is about the script. The wording of nearly all these events was rewritten on 25 December ([the text review](../implementation/2026-12-25-event-text-review.md)), so this review is about people, choices, variety and frequency. 25 of the 269 events are already on Daniel's list of removals; they are marked "waiting" and not argued again.

## Verdict

The wording is now sound; the design under it is old. The holiday events are the weakest family. Thirteen scenes are drawn at random, with no memory of the last one and no knowledge of anything happening to the player, so the seder reads the same in a famine, after a massacre and in a palace. Ten of the thirteen offer the same six-month "warm memory", usually beside a little piety and a little less stress. The disputation, Holy Week, the stolen children, the exilarch and the charter letters are already near the new standard. The early crisis scenes have good choices but nameless people, the aftermath of an attack forgets who died, and about twenty windows have one button and could be messages.

## What was covered

| Family | Visible events | Fires? | How often | Grade |
|---|---|---|---|---|
| Holidays, rabbinic (`jewish_holiday_events`) | 13 | Live | 60% a year for a player, 75% with the celebrations tenet; one scene of 13 | Improve; four to messages |
| Holidays, other rites (`kehillah_holiday_variant_events`) | 11 | Live | The same draw | Improve with the above |
| Feast openings (`jewish_holiday_feast_events`) | 7 | Live | Once a feast | Keep |
| After an attack (`aftermath`) | 5 | Live | After each attack | Improve |
| Attack scenes (`pogrom_scene`) | 8 | 5 live, 3 dead (waiting) | During an attack | Keep; fix one name |
| Crisis scenes (`crisis_events`) | 29 | Live; .0034 probably never | Each once a crisis | Improve the people |
| Crisis menus (`crisis_act`, `phase_action`, `phase_measure`, `recommendation`, `recommendation_action`) | 25 | 23 live, 2 dead (waiting) | When the player opens them | Keep; three more waiting |
| Crisis, the rest (`chronicle`, `held`, `justice`, `network`, `recovery`) | 14 | Live | Once a crisis | Keep; one waiting |
| Converts and stolen children (`anusim`, `children`, `conversion`) | 9 | Live | Rare | Keep |
| Host and lord (`host_crisis`, `host_arrest`, `incident`, `mission`, `council`) | 14 | 11 live, 3 dead (waiting) | Cooldowns of years | Keep |
| Talmud trial | 10 | Live | Rare | Keep |
| Charters (`settlement_conditions`) | 4 | Live | New lord or charter | Keep .0004 and .0007; two to messages |
| Granada | 13 | 10 live, 3 dead (waiting) | Once a game | Keep; news to messages |
| Refugees, settlers, invitations, Norman conquest | 8 | Live | Rare | Improve the refugees; one waiting |
| Exilarch, reshut, nagid, Jewish pope | 13 | Live | Rare | Keep |
| Yeshiva | 24 | Live | Often while studying | Keep; a few to messages |
| Kallah | 5 | Live | Each Kallah | Keep |
| Letters and questions (`sheelah`) | 7 | Live | Often | Keep |
| Faith practice (`faith_practice`, `minds`, `reform`, `herald`) | 11 | 10 live, 1 dead (waiting) | Decisions; two on short cooldowns | Improve two |
| Old writing chain (`book`) | 7 | 1 live, 6 dead (two waiting) | Never, but for .0006 (waiting) | Remove |
| Sefarim (`sefer`) | 15 | 12 live, 3 dead | Mixed | Keep; two to messages; four waiting |
| Library and book trade (`library`, `library_condition`, `book_merchant`, `learn_torah`) | 7 | 6 live, 1 dead (waiting) | Mixed | Keep |
| Community fate (`dissolution`, `fallen_realm`, `revolt`, `cherem`, `rabbi_search`) | 10 | Live | Rare | Keep; improve the first warning |

Nine more files (business, crisis hosting, crusade, employment, exiles, historical, quarter district, responsa, succession) have only hidden events.

## What to do first

**1. Let the year choose the holiday scene. Medium.**
The draw knows only which festivals the rite keeps, so the same scene can come two years running. Remember the scenes seen and use the others first. Then weigh them by what is true: a crisis or expulsion under way, a death, wedding or birth in the house, a first year as leader, hunger, messianic Anticipation, a High Priest, being in the Land of Israel, being on the road with a camp. Each festival needs one opening line that changes with these.

**2. Before Yom Kippur, ask pardon of someone I have really wronged (`.0009`, `.0209`). Medium.**
The quarrel is invented each time: "Last month I corrected a mistake in an account in front of several other people." Choose a rival, or the person nearby with the lowest opinion of me, and take the reason from the game: a post I took from them, a ruling, a refused loan. The choice is to go to them, to send the rabbi, or to fast with it unsettled. Going can end a rivalry or be refused before witnesses. With no such person, no scene.

**3. The Hanukkah lamps and the street outside (`.0006`). Medium.**
"Not everyone who passes wishes us well" is said to a hated community, a favoured one, and a Jewish king in his own capital alike. Put the host lord or a known enemy in the portrait. Under a hostile lord, lamps in the window risk a broken shutter and win the community's respect. A Jewish ruler decides whether to light them at his gate for the whole town.

**4. The seder (`.0003`, `.0203`). Medium.**
"Everyone at the table is waiting for my answer" is right for one year, not for thirty. Show the child, old enough to talk, and let the question come from the house: an empty chair after a death, a convert or refugee at the table, a stolen brother, a host outside the gate. The answer is what I teach the child, and should leave something lasting: a step towards a childhood trait, or a memory they carry.

**5. Purim with real people (`.0007`, `.0008` and variants). Medium.**
"A neighbor fills my cup" is nobody. Join the two scenes. The basket goes to a rival, a friend or a poor household, each named and shown, wherever they live; the rival may send it back. At the feast a named guest gives the Purim play, and mocks me or the lord. To laugh or to stop it is a real choice when the lord's man is in the room.

**6. Put the dead into the aftermath (`kehillah_aftermath.0001`, `.0004`). Medium.**
"The names are read", but no name is. The crisis already records kin who died. Name one or two, show the widow, widower or orphan beside me, and let the first choice (sit the seven days, write the names, open the market) return in the anniversary text.

**7. Refugees who are still here (`kehillah_refugee.0002`). Small.**
Five years later it always reports that "Two of them keep stalls in the market" and pays a large sum, even if the quarter has burned since. Show one refugee from the band who still lives with us, with a second text and a smaller return for a community that has suffered. If none of them is left, send nothing.

**8. Martyrs who did not exist (`kehillah_faith_practice.0004`). Small.**
Anyone with the tenet can take the decision every three years, and is told of "those who died rather than give up our faith" and their hungry widows, though no attack has happened. Keep that text for a community that was attacked. Others read the names of older martyrs, and the second option becomes alms for the poor in their memory.

**9. Turn four holiday scenes into messages. Small.**
The search for leaven, the gap in the sukkah roof, the Hanukkah game and the worn pages have no one in them and nothing at stake ("Someone pushes a handful of nuts toward me"). Send one line to the feed with the small effect the rite or a trait would choose.

**10. Give the first crisis scenes their people (`kehillah_crisis.0010` to `.0013`, `.0021`, `.0041` to `.0044`). Medium.**
Nine good scenes show only me, with "one of our householders", "a merchant", "a town officer". The community has named householders and the town has courtiers. Pick the householder whose shutter is cut and keep them for the crisis, so the shop broken into later is theirs.

**11. One family in the attack (`kehillah_pogrom.0001`). Small.**
"They have broken into the house of Meir the dyer, by the river gate" is the best line in the set, but it is the same Meir and the same river in every town and every attack. Use a real householder and their trade, and let that person be among the hurt, the converts or the saved.

**12. The last hour of Yom Kippur (`.0010`, `.0210`). Small.**
"An old man has eased himself down onto a bench": make him the oldest householder, the rabbi or my own father. If he should not be fasting, the choice has weight: tell him to drink, ask the rabbi to rule, or leave him to it.

**13. Two Rosh Hashanah scenes into one (`.0001`, `.0002`). Medium.**
A flickering candle and a list of faults are both private moods. Use the real year instead: a broken promise, a refused request for aid, a cruel ruling, a ban. The options are to put that one thing right at a cost, to give charity, or to let it stand.

**14. One-button windows that should be messages. Small.**
`kehillah_yeshiva.0304` and `.0342`, `kehillah_settlement_conditions.0005` and `.0006`, `kehillah_sefer.0103` and `.0601`, `kehillah_library.0004`, `kehillah_kallah.0098`, `kehillah_granada.0010` and `.0012`. Keep the windows for ordination, a teacher's death, exile and the end of a community. `kehillah_dissolution.0001` should instead gain a choice: name the family that is leaving, and let me ask them to stay, pay their debts or let them go.

## Accuracy

- **Apple and honey** (`jewish_holidays.0001`) is shown to every rabbinic Jew. It is an Ashkenazi custom, and the honey is clearly attested only later than this period.
- **Hanukkah lamps:** the French Tosafists say that in their day people lit for the household indoors. "Indoors only" should be the ordinary choice in northern Europe, not the timid one.
- **Coins for the children at Hanukkah** (`.0005`) is, as far as I know, an early modern custom. Nuts are safer.
- **The Passion play** (`kehillah_crisis.0037`), with false beards and money-bags in the town square, belongs to the later Middle Ages. A Good Friday sermon or procession would suit the 11th and 12th centuries.

## Plain faults

- **Infants ask the Four Questions.** The child is only "not adult": `events/jewish_holiday_events.txt:419`, `events/kehillah_holiday_variant_events.txt:181`. Set a lowest age.
- **A meal that is not there.** `jewish_holidays.0203` takes place when "Passover is near", with nobody eating, but its third option says "The food is getting cold" (`jewish_holiday_variants_l_english.yml:25`).
- **My own spouse can be the guest or the offended neighbour.** The pick takes any adult Jewish courtier: `jewish_holiday_events.txt:959` and `:1188`, variants `:525` and `:735`.
- **The Purim rival and friend are sought only among my courtiers,** so most rivals never appear: `jewish_holiday_events.txt:856` and `:860`, variants `:428` and `:432`.
- **Options with no effect** unless I have one of a few traits: `jewish_holidays.0002.c`, `.0009.c` and their variants.
- **"Send our Shtadlan"** is offered when there is none: `kehillah_crisis_network_events.txt:65`.
- **A failed hymn says nothing.** `kehillah_faith_practice.0003` rolls a chance with no failure result and no notice.
- **Odds in prose:** "As above, with a lavish gift... He is far more likely to confirm you" (`kehillah_exilarch_l_english.yml:68`).
- **The whole old writing chain is dead,** not only the parts on the removal list. Its first event, `kehillah_book.0001`, has no caller, so `kehillah_book.0002` to `.0005` and `kehillah_sefer.0203` can't be reached either. Remove them together.
- **More than four options:** `kehillah_nagid.0001` can show six, `kehillah_nagid.0003` and `kehillah_host_crisis.0001` five.
