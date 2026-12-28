# Hebrew forms of names

**Status:** built 2026-12-28 by reading only: not linted, not played.

Daniel decided on 2026-12-28 that the mod's historical Jewish characters carry the Hebrew forms of their first names, in the spellings the name lists use, and that the bookmarks show the same. Before this the name lists were Hebrew and the history files were mixed (11 Isaac beside 20 Yitzhak), and the game passed the English forms on, because it names children after ancestors.

## What changed

- 160 characters in `history/characters/` have a new `name`. A further 206 are named by a text of their own (`kehillah_gaon_name_…`, `kehillah_bib_name_…` and so on); 189 of those texts changed, and their keys did not.
- **Joseph ibn Naghrillah of Granada is Yehosef**, at Daniel's instruction. His father is Shmuel, his son Azarya, his wife Chana.
- The table is applied to one spelling per name, so a second Latin spelling of the same Hebrew name went too (Menahem, Hananel, Zemah).

| Before | Now |
| --- | --- |
| Aaron | Aharon |
| Abigail | Avigayil |
| Abijah | Aviya |
| Abraham | Avraham |
| Azariah | Azarya |
| Bathsheba | Batsheva |
| Dinah | Dina |
| Eleazar | Elazar |
| Elhanan | Elchanan |
| Elijah | Eliyahu |
| Enoch | Chanoch |
| Esther | Ester |
| Hananel | Chananel |
| Hananiah | Chananya |
| Hananya | Chananya |
| Hanina | Chanina |
| Hannah | Chana |
| Hanukkah | Chanukah |
| Hezekiah | Chizkiyahu |
| Hiyya | Chiya |
| Isaac | Yitzhak |
| Isaiah | Yeshayahu |
| Israel | Yisrael |
| Jacob | Yaakov |
| Jehiel | Yechiel |
| Jesse | Yishai |
| Joab | Yoav |
| Jonah | Yonah |
| Joseph | Yosef |
| Judah | Yehuda |
| Makhir | Machir |
| Manasseh | Menashe |
| Mattithiah | Matityahu |
| Mazliah | Matzliach |
| Menahem | Menachem |
| Moses | Moshe |
| Nahshon | Nachshon |
| Nathan | Natan |
| Nehemiah | Nechemya |
| Obadiah | Ovadya |
| Ovadyah | Ovadya |
| Reuben | Reuven |
| Ruth | Rut |
| Saadya | Saadia |
| Samuel | Shmuel |
| Saul | Shaul |
| Shabbethai | Shabbetai |
| Shefatiah | Shefatya |
| Shemaiah | Shemaya |
| Shemariah | Shemarya |
| Simeon | Shimon |
| Solomon | Shlomo |
| Tobiah | Toviya |
| Yaqqar | Yakar |
| Yaqub | Yaakov |
| Yohanan | Yochanan |
| Yusuf | Yosef |
| Zadok | Tzadok |
| Zemah | Tzemach |
| Zerahiah | Zerachya |
| Zipporah | Tzipora |

Only in printed name texts: Abdon → Avdon, Abiathar → Evyatar, Abishua → Avishua, Ahaz → Achaz, Ahaziah → Achazyahu, Ahitub → Achituv, Akkub → Akuv, Amariah → Amarya, Amaziah → Amatzyahu, Ammihud → Amihud, Amminadab → Aminadav, Assir → Asir, Athaliah → Atalya, Berechiah → Berechya, Beriah → Beria, Bilhah → Bilha, Bukki → Buki, Chaggai → Chagai, Ebiasaph → Evyasaf, Elkanah → Elkana, Ephraim → Efraim, Gideon → Gidon, Hacaliah → Chachalya, Hanan → Chanan, Hanoch → Chanoch, Hasadiah → Chasadya, Hezron → Chetzron, Hilkiah → Chilkiya, Hisdai → Chisdai, Hushim → Chushim, Ibzan → Ivtzan, Imnah → Yimna, Issachar → Yissachar, Izhar → Yitzhar, Jahzeel → Yachtzeel, Jair → Yair, Jehoahaz → Yehoachaz, Jehoiachin → Yehoyachin, Jehoiakim → Yehoyakim, Jehoram → Yehoram, Jehoshaphat → Yehoshafat, Jekuthiel → Yekutiel, Jemuel → Yemuel, Jephthah → Yiftach, Jeremiah → Yirmiyahu, Jeroham → Yerocham, Jesaiah → Yeshaya, Jeshua → Yeshua, Joash → Yoash, Jochebed → Yocheved, Joel → Yoel, Jonathan → Yonatan, Joshua → Yehoshua, Josiah → Yoshiyahu, Jotham → Yotam, Kohath → Kehat, Korah → Korach, Mahath → Machat, Masliah → Matzliach, Melchizedek → Malkitzedek, Meraioth → Merayot, Nahman → Nachman, Nahum → Nachum, Naphtali → Naftali, Nehunya → Nechunya, Nethanel → Netaniel, Obed → Oved, Othniel → Otniel, Pedaiah → Pedaya, Perez → Peretz, Phinehas → Pinchas, Rehoboam → Rechavam, Rephah → Refach, Resheph → Reshef, Rivkah → Rivka, Samson → Shimshon, Seraiah → Seraya, Shaphat → Shafat, Shecaniah → Shechanya, Simhah → Simcha, Tahan → Tachan, Tahath → Tachat, Tanhuma → Tanchuma, Telah → Telach, Toah → Toach, Tzemah → Tzemach, Uzzi → Uzi, Uzziah → Uziyahu, Uzziel → Uziel, Yehoshaphat → Yehoshafat, Yitzchak → Yitzhak, Yohai → Yochai, Zechariah → Zecharya, Zedekiah → Tzidkiyahu, Zephaniah → Tzefanya, Zerubbabel → Zerubavel, Zilpah → Zilpa, Ziphion → Tzifyon, Zuph → Tzuf, Petahiah → Petachya.

## Name lists

- The lists themselves still had Aaron, Tobiah and Zerahiah. They are now Aharon, Toviya and Zerachya.
- The Khazar list was English (Obadiah, Hezekiah, Manasseh…). It is Hebrew now, so the Khagan of the 867 bookmark is Menashe.
- Names a historical character carries and his culture's list lacked were added: Chanukah (Ashkenazi); Machir, Menachem, Yehosef, Yoav (Sephardi); Chiya, Menachem, Tzadok, Yisrael (Bavlim); Elchanan, Matzliach, Shabbetai, Shefatya, Shemarya (Italki).
- **Reserved names.** A name reserved by one faith is closed to every faith that does not list it. With the Khazar list in Hebrew, Menachem, Menashe, Chizkiyahu, Ovadya and Zevulun would have been closed to Rabbinic Jews. All the Jewish faiths therefore list them, with Chanukah and Elazar.

## Name equivalents

The base game keeps them in `common/culture/name_equivalency/00_names.txt`. It ties Yaakov, Yosef, Binyamin, Natan and Shimon to their other forms, but not Yitzhak, Shmuel, Moshe, Shlomo, Avraham, Eliyahu, Aharon, Miriam, Rivka or Chana. The new `kehillah_names.txt` repeats those vanilla entries by key with the Hebrew form added, and adds pairs the base game lacks (Judah and Yehuda, Hezekiah and Chizkiyahu, Menahem and Menachem, and others). A convert or a child named after an ancestor of another culture should then get the right form. **Not confirmed:** that a second file may replace an entry of this folder by its key, as it can for name lists. If it cannot, `error.log` will report names listed twice at start.

## Texts

- Bookmarks: Yitzhak ben Eliezer ha-Levi, Yehosef ibn Naghrilla, David ben Chizkiyahu, Shefatya ben Amittai, Chananel of Kairouan, Menashe, Petachya of Regensburg. The other twelve were already Hebrew or stay.
- The Granada story, community descriptions, community history lines, the four captives, the Davidic ancestry tooltip, library and book texts, the camp name House of Chizkiyahu, the dynasty ben Shmuel.
- Generated files. The data of `kehillah_library_catalog.json`, `kehillah_record_build.py`, `kehillah_generate_spike_communities.py` and `kehillah_generate_sefer_haqabbalah_roster.py` has the new names. `kehillah_library_catalog.py` and `kehillah_writing_landmarks.py` were run before and after the change, and only the difference was applied, to four localization files. A plain rerun changes about 69 other files, because the committed output has drifted from the generator. The output of the other three was edited to match their data.
- The wiki's reference pages, README and the Worms scenario. The recorded campaigns keep the names in their pictures, with a note on each page. Rebuild with `python scripts/kehillah_build_wiki.py --output <folder>`.

## Left on purpose

- **Not a form of a Hebrew name, or the name the person is known by:** Hasdai, Sahl, Yahya, Faraj, Abu'l-Hasan, Dunash, Labrat, Bahya, Qalonimus, Donnolo, Bodo, Flavius Josephus, Philo, the Herodians and the Greek names of the Hasmoneans, and Aramaic names (Huna, Haninai, Natronai, Hilai).
- **Christian saints** in `saints.txt`, and the Edomite and Ishmaelite lines.
- **Titles of works:** "Diwan of Samuel ha-Nagid", "Commentary of Rabbenu Hananel", "Commentary of Isaac of Siponto on Zeraim".
- **Biblical figures and sages in prose and quotations**, and all Bet Din case text.
- **People who are not characters:** Judah ben Barzillai, Judah ibn Ezra, Joseph Rabban, Judah ben Bava.
- **Vanilla's own history files.** About 43 Jewish characters there still have English forms (the base game's Khazars and merchants among them). Changing them means overriding vanilla files.
- **Old name keys** such as Jehiel and Hananel keep their texts, because saves use them.

## Judgment calls

- Hezekiah the Exilarch is Chizkiyahu, the list's form. Scholarship writes Hizqiyah or Hizkiyahu.
- Ya'qub al-Qirqisani and Yusuf al-Basir are Yaakov and Yosef by the rule for Arabic forms, though both are usually cited by the Arabic.
- Biblical ancestors are characters, so King Solomon is Shlomo and Rehoboam is Rechavam in the family tree.

Found on the way, not changed: the study insight on Nathan and David (`tanakh_neviim_pshat_2`) names the character `kehillah_sefer_author_nathan`, who is the Mishnaic Rabbi Natan, not the prophet.

## What to look at in the game

1. The 1066 bookmark: Worms, Troyes, Granada, Fez and David. Then the 867 and 1178 screens.
2. Worms: the leader is Rav Yitzhak.
3. Granada: Yehosef, his wife Chana, his son Azarya, and the text of the first events.
4. Troyes: Shlomo and his family.
5. Baghdad: the Exilarchs' line of holders and the Davidic family tree.
6. A few births after some years: no new Isaac or Samuel in a Jewish family.
7. `error.log` at start, for `name_equivalency` and missing name texts.
