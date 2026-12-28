**Status:** applied on 2026-12-28, with Daniel's three changes. All 30 entries, all 80 sentence changes, the optional links and the Bet Din links (19 with the variant texts) are in; not yet seen in the game. Where the tables below differ from this note, the note is right.

**Daniel's three changes**

1. **One spelling for each word** in player-facing text: cherem, Shammash, Bet Din (so also Av Bet Din), Semicha, Genizah, parnasim, Sh'um, Passover, and neighbor, traveler, honor. Keys and ids keep their old forms.
2. **Nine Men keeps "with the straps already wound on our arms".** "Straps" is the link, through the alias `kehillah_tefillin_straps`. The tefillin entry now opens with the word tefillin, because the link that leads to it does not say it.
3. **The Mourner's Kaddish is named**, in the Kaddish entry, in `kehillah_days.0033.desc` and in the minyan entry. The alias is `kehillah_mourners_kaddish`, not `kehillah_mourners_prayer`.

**Also different from the tables:** the ribbit entry is more careful. It says that a partnership "may be" allowed, and of loans to non-Jews only that they "are judged differently, and the sages debated them". The two old `KEHILLAH_GLOSS_` texts for minhag and Shabbat are gone, since nothing used them any more.

**Not applied, and why**

- **The washing of the slain** (`kehillah_aftermath.0001.desc`) and the existing wording on interest to non-Jews: Daniel will check both.
- **Shabbat and Sabbath** both stay: one entry under two words, as proposed below.
- **ch and h** (Hakham and Haver beside Chazzan and Chavruta): each word already has one spelling, so none was changed.
- **Pesach** stays in the breakthrough text about the verse (`kehillah_torah_breakthrough_peshat_1` and its notes), where the Hebrew word is the point. Names of people and families are untouched.
- **favour, colour and labour** are still mixed with the American forms; the review did not list them.

The review as it was written, before any change, follows. Read from the text files only; no game or validator was run.

# Glossary links for players who do not know Judaism

30 new entries and 80 sentence changes, in 77 texts. Most changes only wrap a word that is already there. Links follow the Nine Men pattern: one traditional word in the sentence, with the explanation on hover.

Three choices run through the whole list:

- **No links in options or titles.** An option is a button. None of the base game's 16,221 event options carries one. The link goes in the description above.
- **One link per word per text**, at its first use.
- **Aliases.** One entry can be shown under two words (Shabbat and Sabbath, shochet and slaughterer), so the prose keeps its own word.

## Existing entries

- **People and offices:** rabbi, rebbe, sofer, av_beit_din, moshe_rabbenu, chavruta
- **Places and study:** yeshiva, beit_midrash, torah, parshanut, talmudics, machshavah, semikha, sheelah (sheelot), scholarly_scheme(s), mastery_tier_1 to 5
- **Reading:** reading(s), reading_family (families), reading_recognition (recognized), reading_pioneer(s), book_standing(s); the methods, reading_ midrash, pshat, esoteric, iyyun, pesak, aggadah, philosophy, tradition, devotion, mysticism, remez; the ways, way_ plain, derash, philosophy, hidden, law, devotion
- **Community:** minyan, tzedakah, mutual_aid (appeal, appeals), four_captives, work_income, income_modifiers

All start with `kehillah_`. An older system, `[Glossary('word', 'KEHILLAH_GLOSS_X')]`, already has texts for minhag, Shabbat, siyum, parsha, mitzvah, sugya, sheelah, korbanot and others, and one for the Shema. Two of its links, in `kehillah_study_course.0006.desc` (minhag) and `.0009.desc` (Shabbat), should move to the new entries so that the same word never has two explanations.

The base game also has linkable entries: rite, faith, divorce, excommunication, funeral, usury, loan, prison. I would not use divorce, excommunication or usury for the Jewish matters. They describe the general game rule, which is not the rule in these scenes.

## Top 15

1. **Shabbat**: the most common term (182), and it is the hidden reason in several scenes: the guest who cannot walk on, the cold houses, the cord across the street.
2. **cherem**: the harshest thing that can happen to a character. "In herem" explains nothing, and in English it looks like "harem".
3. **Bet Din**: 139 uses. It is the court behind most legal scenes, and it has no entry.
4. **Kohen**: decides who may serve in the rebuilt Temple, and is a trait whose text says only "priestly line".
5. **agunah**: three scenes ask whether a wife may remarry and never say why she could not.
6. **tefillin**: "the straps already wound on our arms" in Nine Men, then two whole events about a pair.
7. **kosher, with shochet**: the notched knife event never says that a notch forbids the meat.
8. **Torah scroll**: why one wrong letter puts a scroll out of use, and why losing one is a disaster.
9. **teshuvah**: the only way out of the ban, and unexplained in the decision that offers it.
10. **minhag**: the quarrel over "one custom" seems petty until you know that custom binds.
11. **Kaddish and shiva**: the mourner who needs ten men, and "the seven days".
12. **eruv**: a fallen cord becomes an emergency.
13. **ransom**: explains both the duty to pay and the rule against paying too much.
14. **Exilarch and Gaon**: 237 uses between them, two offices a player can hold.
15. **matzah**: why damp wheat matters weeks before Passover.

## New entries

Keys start with `kehillah_`. Icons are those already used: faith = `event_types/type_faith.dds`, learning = `icon_skill_learning.dds`, gold = `icon_gold.dds`. "Uses" counts the word in all the mod's texts, generated ones included. The order is roughly by how much confusion each removes.

| Key | Name and aliases | Description | Icon | Uses |
|---|---|---|---|---|
| `kehillah_shabbat` | Shabbat; `kehillah_sabbath` "Sabbath" | The day of rest, from sunset on Friday until dark on Saturday. No work is done on it: no fire is lit, nothing is bought, sold or written, nothing is carried in the open street, and no journey is made. A traveler caught on the road stops where he is. Only danger to life sets it aside. | faith | 182 |
| `kehillah_cherem` | cherem; `kehillah_cherem_cap` "Cherem" | The ban, the heaviest weapon a community has. Other Jews may not eat, trade or pray with the one who is under it, and he is not counted in a [kehillah_minyan\|E]. Where a Jew depends on his community for everything, few can bear it for long. It is lifted when he makes amends. A book can be banned too: then nobody may read it or keep it. | faith | 53 |
| `kehillah_bet_din` | Bet Din | A court of Jewish law, usually of three judges. It hears quarrels over money, marriage and inheritance, and says what the law allows and forbids. Rulers often let the Jews judge themselves, but a Bet Din has few means of force. Its strongest is the [kehillah_cherem\|E]. | learning | 139 |
| `kehillah_kosher` | kosher; `kehillah_kosher_cap` "Kosher" | Fit under Jewish law. Meat is kosher only from certain animals, slaughtered in the prescribed way and drained of blood, and it is never eaten with milk. The word is also used of a scroll or another holy thing that was correctly made. A Jew cannot simply eat at a lord's table, and every community needs its own butcher. | faith | 49 |
| `kehillah_shochet` | shochet; `kehillah_slaughterer` "slaughterer" | The slaughterer, trained and examined in the law. He cuts the throat with a blade that must have no notch, and he feels its edge before and after. If he finds a notch, the meat may be forbidden. A town without a shochet has no meat. | faith | about 45, most as "slaughterer" |
| `kehillah_kohen` | Kohen; `kehillah_kohanim` "Kohanim"; `kehillah_kohen_lower` "kohen" | A priest: a man descended from Aaron, the brother of Moses, from father to son. The Kohanim served in the Temple. Since its destruction they still bless the people and are called first to the Torah. A Kohen may not marry a divorced woman, and may not come near the dead except for his closest kin. | faith | 91 |
| `kehillah_sefer_torah` | Torah scroll | The Five Books of Moses, written by hand on parchment and read aloud in the synagogue. If one letter is missing, broken or wrong, the scroll may not be used until it is mended. It takes a scribe a year or more to write one, and many communities own only a few. | faith | 23, and most of 122 for "scroll" |
| `kehillah_agunah` | agunah | A "chained" wife. Her husband has vanished and nobody can prove that he is dead, or he will not divorce her, and so she may not remarry. If she does and he proves to be alive, she must leave both men, and her children by the second may marry almost no one. Rabbis search hard for grounds to free such a woman. | faith | 9, and 3 scenes without the word |
| `kehillah_get` | get; `kehillah_gittin` "gittin" | A bill of divorce, written by a scribe for one husband and one wife. The husband must give it of his own will. Until she has it she is still his wife, whatever any other court says. When he refuses, a [kehillah_bet_din\|E] can press him, but only within limits. | faith | 3 real uses |
| `kehillah_tefillin` | tefillin | Two small black leather boxes that hold four passages of the Torah, written by hand. Men bind them with straps on the arm and the head for weekday morning prayer. A pair costs a good deal, and a mistake in the writing makes it unfit. Scholars disagreed about the order of the four passages. | faith | 12 |
| `kehillah_minhag` | minhag; `kehillah_minhag_cap` "Minhag" | Custom. The practice of a town or a country in prayer, food or mourning binds the people who live there almost as law does. Someone who settles in a new town is generally expected to take up its minhag. Two customs in one synagogue soon become a quarrel. | faith | 32 |
| `kehillah_kaddish` | Kaddish; `kehillah_mourners_prayer` "mourner's prayer" | A prayer in Aramaic that praises God. It may be said only with a [kehillah_minyan\|E], when a passage of learning is finished and at points in the service. Mourners say it for a dead parent. Without ten men it goes unsaid. | faith | 2, and 2 scenes without the word |
| `kehillah_shiva` | shiva | The seven days of mourning after a burial, for a parent, a child, a brother or sister, a husband or a wife. The mourners stay at home, sit low and do no work, and the neighbors bring them food and pray with them there. | faith | 3 ("the seven days") |
| `kehillah_teshuvah` | teshuvah; `kehillah_teshuvah_cap` "Teshuvah" | "Return": repentance. A person stops the wrong, regrets it, confesses it to God and resolves not to do it again. A wrong done to another person must also be made good, and his pardon asked. The door is never closed to it. (A rabbi's written answer to a [kehillah_sheelah\|E] is also called a teshuvah.) | faith | 25 |
| `kehillah_ransom` | ransom; `kehillah_pidyon_shvuyim` "pidyon shvuyim" | To redeem captives is one of the greatest duties of charity, and a community may turn to it money that was collected for something else. The sages also set a limit: captives are not to be redeemed for more than their worth, or the captors will take more of them. | gold | 102 |
| `kehillah_eruv` | eruv | On [kehillah_shabbat\|E] nothing may be carried from a house into the street. Posts and a cord, set up like a doorway, can enclose an alley or a courtyard, and with food held in common by the households it then counts as one home. Inside it people may carry. If the cord falls, they may not. | faith | 10 |
| `kehillah_mikvah` | mikvah; `kehillah_mikvah_cap` "Mikvah" | A pool of rain or spring water, of at least a fixed measure. Immersion in it restores ritual purity. A married woman goes every month before she and her husband may lie together again, and a convert immerses to become a Jew. No community can live by the law for long without one. | faith | 47 |
| `kehillah_ribbit` | ribbit; `kehillah_ribbit_interest` "interest" | Interest on a loan between Jews. The Torah forbids it, and the borrower who pays it sins as well as the lender who takes it. A partnership in which both share the risk is allowed, and the line between the two keeps the courts busy. A loan to a non-Jew is not under this ban, though many sages were uneasy about it. | gold | 56 (as "interest", "usury") |
| `kehillah_matzah` | matzah | Unleavened bread, made of flour and water and baked before the dough can rise. In the week of Passover no leavened food may be eaten, or even kept in the house. Grain that has got wet may already have begun to rise, so the flour is watched. | faith | 28 |
| `kehillah_gaon` | Gaon; `kehillah_geonim` "Geonim" | The head of one of the great academies, above all Sura and Pumbedita in Babylonia. Communities from Spain to Persia sent the Geonim their questions of law, with gifts, and lived by the answers. | learning | 136 |
| `kehillah_exilarch` | Exilarch; `kehillah_resh_galuta` "Resh Galuta" | The Head of the Exile, in Aramaic Resh Galuta: a prince of a family that traces itself to King David, recognized by the ruler in Baghdad as head of the Jews of his lands. He shares his authority with the [kehillah_geonim\|E], and not always in peace. | faith | 101 |
| `kehillah_sanhedrin` | Sanhedrin; `kehillah_nasi` "Nasi" | The high court of seventy-one sages that once settled the law for all Israel, with the Nasi at its head. It ceased many centuries ago, along with the old ordination that its judges needed. To seat it again would be a wonder, and many would dispute it. | learning | 144 with Nasi |
| `kehillah_kiddush_hashem` | kiddush ha-Shem; `kehillah_sanctification_of_the_name` "sanctification of the Name" | To honor God's Name before the world, and above all to die rather than be forced to abandon the faith. When a mob or a ruler offers baptism or death, some choose death. Their names are written down and read aloud in the synagogue. | faith | 9 |
| `kehillah_anusim` | anusim | "The forced": Jews made to take another faith under threat. Jewish law still counts them as Jews. The Church, and often Muslim rulers too, held that a conversion could not be undone, so to return openly was dangerous. | faith | 0; the scene and the trait exist |
| `kehillah_karaite` | Karaite; `kehillah_karaites` "Karaites" | A Jew who holds by Scripture and does not accept the authority of the [kehillah_talmud\|E]. Those who do accept it are called Rabbanites. The two can keep the festivals on different days and disagree about food, marriage and the Sabbath lamp. | faith | 63 |
| `kehillah_talmud` | Talmud | The Mishnah, the oldest code of the rabbis' law, with generations of argument about it. There are two: the Babylonian, which most communities follow, and the Talmud of the Land of Israel. Jewish law rests on it, and a boy who studies further studies this. | learning | 468 |
| `kehillah_dayyan` | Dayyan | A judge of a [kehillah_bet_din\|E]. In this game he is also the community's rabbi, who answers its questions of law. | learning | 54 |
| `kehillah_takkanah` | takkanah | An ordinance made by rabbis or by a community to meet a need of the time. It binds those for whom it was made, often on pain of [kehillah_cherem\|E]. | learning | 2 |
| `kehillah_genizah` | genizah | A store for worn-out scrolls, books and papers that bear God's Name. They may not be destroyed or thrown away, so they are laid here, and often buried later. | faith | 36 |
| `kehillah_shofar` | shofar | A ram's horn. It is blown on Rosh Hashanah, the New Year, when every Jew should hear it, and at grave moments such as the reading of a ban. | faith | 23 |

Also add one alias to the existing `kehillah_semikha`: `kehillah_semicha`, shown as "semicha", the spelling used in the prose.

If you want fewer, drop takkanah, genizah, dayyan and shofar first.

## Sentence changes

"New" means the entry is in the table above. A row that changes only a link is marked "link only".


### kehillah_cherem_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_cherem.0010.desc` | [ROOT.Char.GetFirstName] is in herem. | [ROOT.Char.GetFirstName] is in [kehillah_cherem\|E]. | new |  |
| `kehillah_cherem.0010.desc.other` | [ROOT.Char.GetFirstName] is in herem. | [ROOT.Char.GetFirstName] is in [kehillah_cherem\|E]. | new |  |
| `kehillah_cherem.0010.desc` | I can spend a year in teshuvah, fasting and asking pardon, and lead them while my penance is judged. | I can spend a year in [kehillah_teshuvah\|E], fasting and asking pardon, and lead them while my penance is judged. | new | link only |
| `kehillah_cherem.0021.desc` | “Great is teshuvah,” the sages say, “for it reaches the Throne of Glory.” | “Great is [kehillah_teshuvah\|E],” the sages say, “for it reaches the Throne of Glory.” | new | link only |
| `trait_kehillah_cherem_trait_desc` | a warning, then rebuke, then shunning, then the full herem. | a warning, then rebuke, then shunning, then the full [kehillah_cherem\|E]. | new |  |
| `kehillah_niddui_modifier_desc` | One step more is the full Cherem. | One step more is the full [kehillah_cherem\|E]. | new | link only |
| `kehillah_teshuvah_decision_desc` | The way back is teshuvah: to renounce what I did, to give up the forbidden books I keep, to do a year of penance, and to ask those who can ease the ban to accept it. | The way back is [kehillah_teshuvah\|E]: to renounce what I did, to give up the forbidden books I keep, to do a year of penance, and to ask those who can ease the ban to accept it. | new | link only |

### kehillah_review_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_review.0002.desc` | If I pronounce a cherem, our people will be forbidden to open it. | If I pronounce a [kehillah_cherem\|E], our people will be forbidden to open it. | new | link only |
| `kehillah_review.0030.desc` | [kehillah_reviewer.GetTitledFirstName] has pronounced a cherem on my book, #italic [Concatenate( Localize( Select_CString( EqualTo_string( ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).GetFlagName, '-' ), 'KEHILLAH_LIB_NOTHING', Concatenate( 'kehillah_lib_name_', ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).GetFlagName ) ) ), ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).Title.GetNameNoTierNoTooltip )]#!. | [kehillah_reviewer.GetTitledFirstName] has pronounced a [kehillah_cherem\|E] on my book, #italic [Concatenate( Localize( Select_CString( EqualTo_string( ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).GetFlagName, '-' ), 'KEHILLAH_LIB_NOTHING', Concatenate( 'kehillah_lib_name_', ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).GetFlagName ) ) ), ROOT.Char.MakeScope.Var( 'kehillah_review_banned_work' ).Title.GetNameNoTierNoTooltip )]#!. | new | link only |

### kehillah_visit_community_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_visit.0001.greet_ban` | \"A ban has been read out against you,\" [kehillah_visit_leader.GetSheHe] says, and stands well back from me. | \"A [kehillah_cherem\|E] has been read out against you,\" [kehillah_visit_leader.GetSheHe] says, and stands well back from me. | new |  |
| `kehillah_visit.0001.greet_banned` | \"A ban has been read out against you,\" [kehillah_visit_leader.GetSheHe] says, and stands well back from me. | \"A [kehillah_cherem\|E] has been read out against you,\" [kehillah_visit_leader.GetSheHe] says, and stands well back from me. | new |  |
| `kehillah_visit.0001.greet_karaite` | \"So you are a Karaite,\" [kehillah_visit_leader.GetSheHe] says. | \"So you are a [kehillah_karaite\|E],\" [kehillah_visit_leader.GetSheHe] says. | new | link only |
| `kehillah_visit.0001.greet_rabbanite` | \"We are Karaites here,\" [kehillah_visit_leader.GetSheHe] says. | \"We are [kehillah_karaites\|E] here,\" [kehillah_visit_leader.GetSheHe] says. | new | link only |
| `kehillah_visit.0007.desc_tenth` | \"A man has come to pray for his dead father. We need ten, and we are nine.\" | \"A man has come to say [kehillah_kaddish\|E] for his dead father. We need a [kehillah_minyan\|E], and we are nine.\" | new | Minyan exists. See doubt 1 on the date of the mourner's Kaddish; "to pray for his dead father" can stay and only minyan be linked |
| `kehillah_visit.0007.desc_scroll` | One letter has cracked down the middle, and the men around it can't agree whether the scroll may still be read from. | One letter has cracked down the middle, and the men around it can't agree whether the scroll is still [kehillah_kosher\|E]. | new |  |

### kehillah_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_dissolution.0002.desc` | There are no longer enough men for a minyan, and the synagogue has closed. | There are no longer enough men for a [kehillah_minyan\|E], and the synagogue has closed. | exists | link only |
| `kehillah_dissolution.0002.desc_landed` | There are no longer enough men for a minyan, and the synagogue has closed. | There are no longer enough men for a [kehillah_minyan\|E], and the synagogue has closed. | exists | link only |
| `kehillah_shum_takkanah_decision_desc` | Together they may issue a takkanah: an ordinance binding on the communities of Sh'um. | Together they may issue a [kehillah_takkanah\|E] for the communities of Sh'um. | new | Over-explained now |
| `kehillah_shum.0001.desc` | Which takkanah does the Bet Din take up? | Which [kehillah_takkanah\|E] does the Bet Din take up? | new | link only |
| `kehillah_rabbi_search.0001.desc` | I wrote to other communities to find a Dayyan, and three names have come back: a scholar of wide renown, a rabbi who has led a congregation for years, and a student seeking a first post. | I wrote to other communities to find a [kehillah_dayyan\|E], and three names have come back: a scholar of wide renown, a rabbi who has led a congregation for years, and a student seeking a first post. | new | link only |
| `kehillah_seek_rabbi_decision_desc` | The community needs a rabbi to judge in its Bet Din and answer questions of religious law. | The community needs a rabbi to judge in its [kehillah_bet_din\|E] and answer questions of religious law. | new | link only |
| `sofer_kehillah_position_desc` | Writes and repairs the Torah scrolls, the mezuzot on the doorposts, and the tefillin worn at prayer, and drafts the ketubot and gittin the community's marriages and divorces require. | Writes and repairs the Torah scrolls, the mezuzot on the doorposts, and the [kehillah_tefillin\|E] worn at prayer, and drafts the ketubot and gittin the community's marriages and divorces require. | new | link only |
| `sofer_kehillah_position_desc` | Writes and repairs the Torah scrolls, the mezuzot on the doorposts, and the tefillin worn at prayer, and drafts the ketubot and gittin the community's marriages and divorces require. | Writes and repairs the Torah scrolls, the mezuzot on the doorposts, and the tefillin worn at prayer, and drafts the ketubot and [kehillah_gittin\|E] the community's marriages and divorces require. | new | link only |
| `shochet_kehillah_position_desc` | The ritual slaughterer prepares kosher meat for the community. | The ritual slaughterer prepares [kehillah_kosher\|E] meat for the community. | new | link only |
| `kehillah_mikvah_01_domicile_building_desc` | A ritual bath reached by stone steps cut down to the groundwater. | A [kehillah_mikvah\|E] reached by stone steps cut down to the groundwater. | new | Outsider voice now |
| `trait_kohen_desc` | A descendant of the priestly line of Aaron. | A [kehillah_kohen\|E], of the priestly line of Aaron. | new |  |

### kehillah_days_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_days.0001.desc` | They have been ground on the same stone year after year, and the long blade is now so narrow that [kh_days_shochet.GetSheHe] fears a notch [kh_days_shochet.GetSheHe] will not feel when [kh_days_shochet.GetSheHe] runs a nail along it. | They have been ground on the same stone year after year, and the long blade is now so narrow that [kh_days_shochet.GetSheHe] fears a notch [kh_days_shochet.GetSheHe] will not feel when [kh_days_shochet.GetSheHe] runs a nail along it. Meat cut with a notched blade is not [kehillah_kosher\|E]. | new | Adds a short sentence. Nothing else in the scene says why a notch matters |
| `kehillah_days.0002.desc` | A man named [kh_days_guest.GetFirstName] came through the gate of our street an hour before the Sabbath, with a staff, a sack of books and mud to the knee. | A man named [kh_days_guest.GetFirstName] came through the gate of our street an hour before the [kehillah_sabbath\|E], with a staff, a sack of books and mud to the knee. | new | link only |
| `kehillah_days.0005.desc` | A scroll with such a letter may not be read from before the congregation until it is mended. | A [kehillah_sefer_torah\|E] with such a letter may not be read from before the congregation until it is mended. | new |  |
| `kehillah_days.0011.desc` | While the cord hangs, the street counts as one courtyard and we may carry in it on the Sabbath: a pot to a neighbour, a child to the synagogue. | While the [kehillah_eruv\|E] stands, the street counts as one courtyard and we may carry in it on the Sabbath: a pot to a neighbour, a child to the synagogue. | new |  |
| `kehillah_days.0011.desc_again` | While the cord hangs, the street counts as one courtyard and we may carry in it on the Sabbath. | While the [kehillah_eruv\|E] stands, the street counts as one courtyard and we may carry in it on the Sabbath. | new |  |
| `kehillah_days.0013.desc` | [kh_days_attendant.GetTitledFirstName] took me down the steps of the mikvah with a lamp. | [kh_days_attendant.GetTitledFirstName] took me down the steps of the [kehillah_mikvah\|E] with a lamp. | new | link only |
| `kehillah_days.0013.desc_again` | [kh_days_attendant.GetTitledFirstName] met me at the head of the mikvah steps with the lamp already lit. | [kh_days_attendant.GetTitledFirstName] met me at the head of the [kehillah_mikvah\|E] steps with the lamp already lit. | new | link only |
| `kehillah_days.0018.desc` | Passover is weeks off, and the wheat for the unleavened bread must go to the mill. | Passover is weeks off, and the wheat for the [kehillah_matzah\|E] must go to the mill. | new |  |
| `kehillah_days.0021.desc` | One captive to ransom or one bad year, [kh_days_gabbai.GetSheHe] says, and the chest is empty again. | One captive to [kehillah_ransom\|E] or one bad year, [kh_days_gabbai.GetSheHe] says, and the chest is empty again. | new | link only |
| `kehillah_days.0022.desc` | [kh_days_dayyan.GetTitledFirstName] says a town has one custom, and wants it said from the reader's desk. | [kh_days_dayyan.GetTitledFirstName] says a town has one [kehillah_minhag\|E], and wants it said from the reader's desk. | new |  |
| `kehillah_days.0033.desc` | Someone must say the mourner's prayer for him through the year. | Someone must say the [kehillah_mourners_prayer\|E] for him through the year. | new | link only |
| `kehillah_days.0034.desc` | Nine of us stand in the synagogue with the straps already wound on our arms, and we have waited for a tenth since first light. | Nine of us stand in the synagogue with our [kehillah_tefillin\|E] already on, and we have waited for a tenth since first light. | new | The Nine Men event. "The straps" is unreadable to an outsider |
| `kehillah_days.0035.desc` | [kh_days_father.GetTitledFirstName] and his son [kh_days_son.GetFirstName] own one pair of tefillin. | [kh_days_father.GetTitledFirstName] and his son [kh_days_son.GetFirstName] own one pair of [kehillah_tefillin\|E]. | new | link only |
| `kehillah_days.0036.desc` | [kh_days_scholar.GetTitledFirstName] had his tefillin opened to see whether the ink had held. | [kh_days_scholar.GetTitledFirstName] had his [kehillah_tefillin\|E] opened to see whether the ink had held. | new | link only |

### kehillah_aftermath_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_aftermath.0001.desc` | The sexton has asked who will sit the seven days for those who have no one left to mourn them. | The sexton has asked who will sit [kehillah_shiva\|E] for those who have no one left to mourn them. | new |  |
| `kehillah_aftermath.0004.desc` | Afterwards they say the prayer for those who gave their lives for the Name. | Afterwards they say the prayer for those who died for the [kehillah_sanctification_of_the_name\|E]. | new | Same words as the memorial book decision |

### kehillah_accusation_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_accusation.0002.martyr` | We will sit the seven days for [kehillah_accusation_martyr.GetHerHim]. | We will sit [kehillah_shiva\|E] for [kehillah_accusation_martyr.GetHerHim]. | new |  |

### kehillah_mob_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_mob.0010.desc_martyrs` | [ROOT.Char.Custom('KehillahLossList_martyr')] chose death rather than conversion, sanctifying the Name in #italic kiddush ha-Shem#!. | [ROOT.Char.Custom('KehillahLossList_martyr')] chose death rather than conversion, sanctifying the Name in [kehillah_kiddush_hashem\|E]. | new |  |
| `kehillah_memorbuch_decision_desc` | Have the names of those who died for the sanctification of the Name written in a book of remembrance, to be read aloud in the synagogue on the Sabbath before Shavuot. | Have the names of those who died for the [kehillah_sanctification_of_the_name\|E] written in a book of remembrance, to be read aloud in the synagogue on the Sabbath before Shavuot. | new | link only |
| `kehillah_mob.0010.desc_hostages` | The [kehillah_mob_leader.Custom('KehillahPreacher')] holds captives of ours, and asks a ransom for them. | The [kehillah_mob_leader.Custom('KehillahPreacher')] holds captives of ours, and asks a [kehillah_ransom\|E] for them. | new | link only |
| `kehillah_mob.0010.desc_hostages_named` | The [kehillah_mob_leader.Custom('KehillahPreacher')] holds [ROOT.Char.Custom('KehillahLossList_captive')] captive, and asks a ransom for their release. | The [kehillah_mob_leader.Custom('KehillahPreacher')] holds [ROOT.Char.Custom('KehillahLossList_captive')] captive, and asks a [kehillah_ransom\|E] for their release. | new | link only |

### kehillah_appeal_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_appeal.0001.desc_ransom` | [kehillah_ap_captor.GetTitledFirstName] is holding [kehillah_aid_need.GetTitledFirstName] in prison, and the ransom is more than they can raise alone. | [kehillah_ap_captor.GetTitledFirstName] is holding [kehillah_aid_need.GetTitledFirstName] in prison, and the [kehillah_ransom\|E] is more than they can raise alone. | new | link only |

### kehillah_anusim_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_anusim.0002.desc` | The judges of the Bet Din sit to rule on the returning converts. | The judges of the Bet Din sit to rule on the returning [kehillah_anusim\|E]. | new |  |

### kehillah_sheelah_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_sheelah_matter_2` | No body was found, and the man's wife asks to marry again. | No body was found. His wife is an [kehillah_agunah\|E], and asks to marry again. | new |  |
| `kehillah_sheelah_matter_4` | A husband will not give his wife a get, the bill of divorce she needs to marry again. | A husband will not give his wife a [kehillah_get\|E]. | new | Over-explained now |
| `kehillah_sheelah_matter_11` | Our slaughterer's knife has a notch in it. | Our [kehillah_shochet\|E]'s knife has a notch in it. | new | link only |
| `kehillah_sheelah_matter_12` | Builders have widened the entrance to an alley, and families do not know whether they may still carry through it on Shabbat. | Builders have widened the entrance to an alley, and families do not know whether they may still carry through it on [kehillah_shabbat\|E]. | new | link only |

### kehillah_favour_contract_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_favour.0001.desc` | From his own description, it was a loan at interest, which is forbidden. | From his own description, it was a loan, and the profit is [kehillah_ribbit\|E]. | new | Over-explained now. Answer A still says "a loan at interest", so nothing is lost |
| `kehillah_favour.0001.desc` | Nobody saw him die. May she marry again? | Nobody saw him die, and she is an [kehillah_agunah\|E]. May she marry again? | new |  |

### kehillah_sanhedrin_founding_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_sanhedrin_founding.0001.desc` | There has been no Sanhedrin since the time of our ancestors, and when ordination stopped, nobody was left who could begin it again. | There has been no [kehillah_sanhedrin\|E] since the time of our ancestors, and when ordination stopped, nobody was left who could begin it again. | new | link only |
| `kehillah_sanhedrin_founding.0002.desc.willing` | The Nasi ordains, and if he ordains a fool we all know whom to blame.\" | The [kehillah_nasi\|E] ordains, and if he ordains a fool we all know whom to blame.\" | new | link only |
| `kehillah_sanhedrin_founding.0005.desc.wife` | \"There is a woman in my town whose husband went to sea eleven years ago,\" [kehillah_fd_speaker.GetSheHe] says. | \"There is an [kehillah_agunah\|E] in my town. Her husband went to sea eleven years ago,\" [kehillah_fd_speaker.GetSheHe] says. | new |  |

### jewish_holiday_scene_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `jewish_holiday_scene.0105.desc_1` | The shofar has been blown for [ROOT.Char.Custom('JewishHolidayNewYear')], and people should be going home to eat. | The [kehillah_shofar\|E] has been blown for [ROOT.Char.Custom('JewishHolidayNewYear')], and people should be going home to eat. | new | link only |
| `jewish_holiday_scene.0605.desc_1` | Every household must have unleavened bread for the week, and this year many cannot buy the flour. | Every household must have [kehillah_matzah\|E] for the week, and this year many cannot buy the flour. | new | Then cut the end of the last sentence, ", since the common bread is forbidden to them and there is no other": the link now says it |
| `jewish_holiday_scene.0608.desc_2` | [hs_prisoner.GetSheHe\|U] is a Jew, and has asked the guard for unleavened bread. | [hs_prisoner.GetSheHe\|U] is a Jew, and has asked the guard for [kehillah_matzah\|E]. | new |  |

### jewish_holiday_feast_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `jewish_holiday_feast.0010.desc` | With everyone seated I read the last passage aloud and explain it, and we say the Kaddish over the learning. | With everyone seated I read the last passage aloud and explain it, and we say the [kehillah_kaddish\|E] over the learning. | new | link only |

### kehillah_temple_rebuilt_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_temple_rebuilt.0001.desc.nobody` | Only a Kohen may serve inside. | Only a [kehillah_kohen\|E] may serve inside. | new | link only |
| `kehillah_temple_rebuilt.0001.desc.failed` | I have to look for another Kohen. | I have to look for another [kehillah_kohen\|E]. | new | link only |

### kehillah_revival_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_revival.0045.self` | The people waiting there know that I am a Kohen. | The people waiting there know that I am a [kehillah_kohen\|E]. | new | link only |

### kehillah_exilarch_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_exilarch.0001.desc_son` | His father [kehillah_exilarch_late.GetFirstName] was Resh Galuta before him. | His father [kehillah_exilarch_late.GetFirstName] was [kehillah_resh_galuta\|E] before him. | new | link only |
| `kehillah_exilarch.0020.desc` | [kehillah_new_gaon.GetTitledFirstName] is now its Gaon. | [kehillah_new_gaon.GetTitledFirstName] is now its [kehillah_gaon\|E]. | new | link only |
| `kehillah_exilarch.0040.desc_succession` | The House of David has chosen me, and I hold the seat and the title of Resh Galuta. | The House of David has chosen me, and I hold the seat and the title of [kehillah_resh_galuta\|E]. | new | link only |

### kehillah_david_story_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_david_story.0001.desc` | Our father was Exilarch, and head of the academy as well. | Our father was [kehillah_exilarch\|E], and head of the academy as well. | new | link only |

### kehillah_incident_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_incident.0001.desc` | Now he has come back with a list of passages from the Talmud, and he has read them aloud before [kehillah_incident_host.GetTitledFirstName]. | Now he has come back with a list of passages from the [kehillah_talmud\|E], and he has read them aloud before [kehillah_incident_host.GetTitledFirstName]. | new | link only |
| `kehillah_incident.0040.desc` | On our street that means the women who come in from the villages to cook and to nurse our infants, and the girls who tend the fires on the Sabbath. | On our street that means the women who come in from the villages to cook and to nurse our infants, and the girls who tend the fires on the [kehillah_sabbath\|E]. | new | link only |

### kehillah_talmud_trial_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_talmud_trial.0001.articles` | Now he has come back with a list of passages from the Talmud, and he has read them aloud before [kehillah_incident_host.GetTitledFirstName]. | Now he has come back with a list of passages from the [kehillah_talmud\|E], and he has read them aloud before [kehillah_incident_host.GetTitledFirstName]. | new | link only |

### kehillah_decree_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_decree.0070.desc_servants` | On the Sabbath we may not light a fire or tend one. | On the [kehillah_sabbath\|E] we may not light a fire or tend one. | new | link only |

### kehillah_court_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_court.0001.desc` | [kc_appellant.GetName] lost [kc_appellant.GetHerHis] case before our Bet Din and has taken it to the court of [kc_host.GetName]. | [kc_appellant.GetName] lost [kc_appellant.GetHerHis] case before our [kehillah_bet_din\|E] and has taken it to the court of [kc_host.GetName]. | new | link only |
| `kehillah_court.0001.desc.qadi` | [kc_appellant.GetName] lost [kc_appellant.GetHerHis] case before our Bet Din and has taken it to the qadi. | [kc_appellant.GetName] lost [kc_appellant.GetHerHis] case before our [kehillah_bet_din\|E] and has taken it to the qadi. | new | link only |

### kehillah_crisis_race_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_crisis.0022.desc` | Our elders want it heard before the bet din, our own court. | Our elders want it heard before our [kehillah_bet_din\|E]. | new | Over-explained now |

### kehillah_council_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_council_dayyan_tooltip` | A judge of the community's bet din. | A judge of the community's [kehillah_bet_din\|E]. | new | link only |

### kehillah_yeshiva_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_yeshiva.0306.desc` | Another season, my teachers say, perhaps less, and they will examine me for semicha. | Another season, my teachers say, perhaps less, and they will examine me for [kehillah_semicha\|E]. | exists | New alias on the existing kehillah_semikha |

### kehillah_library_condition_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_lib_genizah_room_d` | A page that bears the Name may not be thrown away, so its leaves are gathered and laid in the community's genizah, beside the worn scrolls and letters of earlier generations. | A page that bears the Name may not be thrown away, so its leaves are gathered and laid in the community's [kehillah_genizah\|E], beside the worn scrolls and letters of earlier generations. | new | link only |

### kehillah_job_l_english.yml

| Key | Now | Proposed | Entry | Note |
|---|---|---|---|---|
| `kehillah_job.0024.desc_well_3` | We cannot eat it, because it is not kosher, but [kehillah_ct_sent.GetSheHe] is proud of it, and shows it to everyone who comes in. | We cannot eat it, because it is not [kehillah_kosher\|E], but [kehillah_ct_sent.GetSheHe] is proud of it, and shows it to everyone who comes in. | new | link only |

Optional, in `kehillah_days.0036.desc` and in `kehillah_study_torah.0002.mishnah_desc` and `.bavli_zeraim_desc`: link "Shema" with the existing Shema text. In `jewish_holiday_feast.0010.desc`, link "siyum" with the existing `KEHILLAH_GLOSS_SIYUM`.

## Bet Din texts: links only, no word changed

| Key | Word | Link |
|---|---|---|
| `kehillah_bet_din.0061.desc` (kehillah_din_ruling_cases) | ransom | `[kehillah_ransom\|E]` |
| `kehillah_bet_din.0111.desc` (kehillah_din_ruling_cases) | slaughterer | `[kehillah_slaughterer\|E]` |
| `kehillah_bet_din.0151.desc` (kehillah_din_ruling_cases) | mikvah | `[kehillah_mikvah\|E]` |
| `kehillah_bet_din.0271.desc` (kehillah_din_ruling_cases) | interest | `[kehillah_ribbit_interest\|E]` |
| `kehillah_bet_din.0671.desc` (kehillah_din_ruling_cases) | shofar | `[kehillah_shofar\|E]` |
| `kehillah_bet_din.0721.desc` (kehillah_din_ruling_cases) | matzah | `[kehillah_matzah\|E]` |
| `kehillah_bet_din.0741.desc` (kehillah_din_ruling_cases) | Torah scroll | `[kehillah_sefer_torah\|E]` |
| `kehillah_bet_din.01151.desc` (kehillah_din_ruling_cases) | kohen | `[kehillah_kohen_lower\|E]` |
| `kehillah_bet_din.01151.desc` (kehillah_din_ruling_cases) | shochet | `[kehillah_shochet\|E]` |
| `kehillah_bet_din.01161.desc` (kehillah_din_ruling_cases) | kohen | `[kehillah_kohen_lower\|E]` |
| `kehillah_bet_din.01171.desc` (kehillah_din_ruling_cases) | kohen | `[kehillah_kohen_lower\|E]` |
| `kehillah_bet_din.0053.outcome_1` (kehillah) | cherem | `[kehillah_cherem\|E]` |

Some of these cases have variant texts ending in `_1` to `_3`; the same word can be linked there. The eruv case (0641) already links the word to its source, so leave it. The ketubah case (0161), the mezuzot case (0621) and the sukkah case (0751) explain themselves.

## Spelling inconsistencies

- **cherem / herem:** 38 to 17, and both occur in the same system: the trait is "Cherem", its level is "In Herem", and a text says "the full herem". I suggest cherem everywhere, and have written it so above.
- **semicha / Semikha:** 43 to 1. The one is the glossary entry's own name.
- **Bet Din / bet din / Beit Din:** 134, 5 and 8. "Beit Din" is mostly in "Av Beit Din", while the study house is always "Beit Midrash".
- **Shabbat / Sabbath:** 64 to 120. Both are fine with the alias, but some files use both.
- **Passover / Pesach:** 33 to 9.
- **Shammash / Shamash:** 9 to 18.
- **Genizah / Geniza:** "Cairo Geniza" and "Cairo's Genizah" both occur.
- **Parnasim / parnassim:** 5 to 1.
- **Sh'um / ShUM:** 7 to 1.
- **ch and h:** Hakham, Haver and hekdesh, but Chazzan, Chavruta and Chevra Kadisha.
- **neighbor / neighbour** (31 to 22), **traveler / traveller** (33 to 6), **honor / honour** (12 to 4).
- **teshuvah** means both repentance and a rabbi's written answer. Both are correct; the new entry says so.

## Left alone

- **Offices** (Nagid, Shtadlan, Gabbai, Rosh ha-Shmirah, Resh Kallah): their own tooltips or the text beside them explain them.
- **Hekdesh, the charity fund, the soup kitchen, the burial society:** the building descriptions explain them.
- **Festival scenes** (New Year, Yom Kippur, Sukkot, Hanukkah, Purim, the seder): each shows its own custom.
- **Kallah, the second Adar, the reading of the bans on the Mount of Olives:** the activity explains itself.
- **`kehillah_days.0037`**, a visitor who sees tefillin for the first time: the not-knowing is the scene.
- **`kehillah_appeal.0010.desc_talker`**, "The sages forbade it": it already gives the rule and its reason, in a character's voice.
- **`kehillah_job.2323`**, the chaplain on lending at interest: it is about Christian law and is clear.
- **Ark, bimah, cantor, seder, Kiddush, choir, tractate:** the scene carries them.
- **Ketubah, mezuzah, sukkah, Ninth of Av, piyyut, mamzer:** too rare, or explained on the spot.
- I did not find yahrzeit, Havdalah, treif or pidyon in the texts.

## Doubts for you to settle

1. **Kaddish.** The mourner's Kaddish is well attested only from about the 12th and 13th centuries, in Ashkenaz. For 1066, or the East, it is early. The alias "mourner's prayer" keeps your present wording in `kehillah_days.0033`; in `kehillah_visit.0007.desc_tenth` you may prefer to link only minyan.
2. **The burial after the attack.** `kehillah_aftermath.0001.desc` says that the dead were washed and wrapped. By later custom, those killed with their blood on them are buried unwashed, in their clothes. Please check it. I propose no change.
3. **Shochet.** After a notch is found, whether the meat is forbidden depends on when the notch was made, so the entry says "may be". The sentence proposed for `kehillah_days.0001` is about a blade already notched.
4. **Ribbit.** The sentence on loans to non-Jews is my short form of a long debate. Cut it if you prefer.
5. **Kohen in `trait_kohen_desc`:** the trait may be held by women. The entry speaks of men, because the duties are theirs.
6. **Older entries** for rabbi and semikha say "In Jewish Communities" and "In this mod", and rabbi, yeshiva and sofer read like an encyclopedia. They would gain from the minyan tone. My Dayyan entry says "In this game" once, because the office here is wider than the word.
7. **Anusim, shiva and ribbit** are words the mod does not use yet; its texts say "converts", "the seven days" and "interest". The anusim scene now says "converts", which an observant reader would find wrong for people who were forced.
8. **Not read in full:** the library and study files, generated texts, and part of the crisis files.
