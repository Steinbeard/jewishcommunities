# Documented pedigrees

**Status:** built 2026-12-30 (Daniel: "look for other missing pedigrees", then "build those out"). Tests pass, no new
xTiger reports from it, **not played**. Needs a new game. Follows [the pedigree of Samuel of Mosul](2026-12-30-samuel-of-mosul-pedigree.md).

Forebears whom a source names are added; nobody is invented here. All dates of the new men are estimates. They are in the
table `FOREBEARS` of `scripts/kehillah_fathers.py`, which writes `history/characters/kehillah_fathers.txt` and the
`father =` lines, so running the other history generators and then that script puts them back.

## The families

| Family | Line now | Source |
|---|---|---|
| The Rambam | Maimon, Yosef, Yitzhak, Yosef, Ovadya, Shlomo, Ovadya | His own list at the end of the Mishnah commentary ([Encyclopedia.com](https://encyclopedia.com/humanities/culture-magazines/maimonides-moses)) |
| The Patriarchs | Gamaliel VI back to Hillel the Elder, without a gap | [Hillel II](https://en.wikipedia.org/wiki/Hillel_II) and [Gamaliel V](https://en.wikipedia.org/wiki/Gamaliel_V) as sons of the man before; [Simeon ben Hillel](https://en.wikipedia.org/wiki/Simeon_ben_Hillel) |
| Hai and Sherira | Hananiah, Judah | [Sherira](https://en.wikipedia.org/wiki/Sherira_ben_Hanina) |
| Israel and Samuel ben Hofni | Hofni, Kohen Tzedek of Pumbedita | [Nehemiah bar Kohen Zedek](https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/nehemiah-bar-kohen-zedek) |
| Natronai ben Hilai of Sura | Hilai, Mari | [Natronai ben Hilai](https://en.wikipedia.org/wiki/Natronai_ben_Hilai) |
| Sar Shalom ha-Levi of Fustat | Moshe, Netanel | [Princeton Geniza Project](https://geniza.princeton.edu/people/moshe-b-netanel-ha-levi-gaon/) |

The other Geonim have the fathers whom the lists of [Sura](https://en.wikipedia.org/wiki/Sura_Academy) and
[Pumbedita](https://en.wikipedia.org/wiki/Pumbedita_Academy) give them. Yehudai of Sura and Dodai of Pumbedita are brothers.

Moses ha-Darshan's line (Jacob ben Moses ben Abun) is from [Wikipedia](https://en.wikipedia.org/wiki/Moshe_ha-Darshan). The
fathers of these men rest on the usual form of their names, and were **not looked up one by one**: Akiva, Moses ben Hanoch,
Jacob ibn Shahin, Hushiel, Samuel ha-Nagid, Dunash, Hayyuj, Ibn Abitur, Rabbenu Gershom, Jacob ben Yakar, Joseph ibn Migash
(and the elder Joseph), Judah ha-Levi, Donnolo, Abraham ibn Ezra, Joseph Kimhi, Judah Hadassi, Simcha of Vitry, Benjamin of
Tudela, Rabbenu Tam (son of Meir of Ramerupt, who was here already), Saadia Gaon, Abraham ben Mazhir of Damascus.

## Changed to make room

- Births, all estimates before too: Natronai of Sura 805 to 795, Abimai 774 to 758, Judah ben Samuel 870 to 868, Hananiah 875 to 887.
- Samuel ben Hofni, Kohen Tzedek of Pumbedita and Nehemiah are kohanim, as Samuel's son Israel already was.
- Full names show the father, so two first names lost theirs: "Moshe ha-Levi" and "Simcha of Vitry".
- Four of the new men are children at a start (Saadia's father in 867; a forebear of the Rambam and the fathers of Judah
  ha-Levi and Joseph ibn Migash in 1066). Each is at the court of a leader near by.

## Left out

- **The Patriarchs' descent from David, and Sherira's from the house of the Exilarchs.** Both are claims with generations missing.
- **Natronai and Mar Ukba, Exilarchs in 867.** Their fathers are not known, and a link to David's line would be invented.
- Men whose shown name has the father in it already (Shlomo ben Yehuda and others of the Land of Israel, most authors).
- Fathers who would be grown men at a start, among them Judah ibn Tibbon, who was alive in 1178: he should come as a
  character of his own. Also the fathers of Kohen Tzedek of Pumbedita and Yom Tov of Sura.
- The leaders known only from Benjamin of Tudela, and Geonim whose fathers the lists do not give.

## To see in the game

1. 1178: the Rambam's father Maimon has a father, and the line goes back to Ovadya.
2. 1178: the holders of the Palestinian academy: Sar Shalom ha-Levi, his father Moshe, his grandfather Netanel.
3. 1178: Binyamin's full name reads well with "ben Yonah" after "of Tudela".
4. 867: Hilai of Sura's line goes back to Mari.
5. The history of the Great Sanhedrin: Gamaliel VI back to Hillel.

## The Ri and Rashi (2026-12-30)

**Status: built at Daniel's request; needs a new game. Not played.** Daniel saw that the Ri of 1178 had no tie to Rashi.
Only fathers had been filled in, and his descent runs through women.

- **Yitzhak of Dampierre, the Ri,** has a mother, Hannah (`kehillah_hannah_bat_meir`), daughter of Meir ben Shmuel and
  Rashi's daughter Yocheved. So he is Rashi's great-grandson and Rabbenu Tam's nephew. The descent is attested. Her name
  is the one the encyclopedias give; I found no older source for it. Her dates (1090-1150), traits and wedding (1108) are estimated.
- **Rabbenu Tam** is now Yocheved's son; he had only his father. Meir and Yocheved are married, in 1078 (estimated).
- **He is called the Ri** from the start, by the nickname the [names of initials](2026-12-28-names-of-initials.md) already
  have. He keeps it when a book of his is Celebrated, and new books of his may be called by it.
- **Rashbam and Rivam**, Rabbenu Tam's elder brothers, are added (`kehillah_rashbam`, 1085-1158; `kehillah_rivam`, 1092-1130), under
  those names. Both are dead by 1178, so they are seen in the family tree only. Dates are approximate: some give Rashbam's
  death as about 1174. Their traits are invented.
- **Meir** now dies in 1135, not 1120, since Rivam died before him.
- **Solomon the grammarian** is the fourth brother (`kehillah_shlomo_ben_meir`, 1096-1134, dates estimated). Wikipedia has him
  born after 1104, but Rabbenu Tam calls himself the youngest, so the Jewish Encyclopedia makes Solomon the third of the four.
  He died young. He has no name of initials, since his would be Rashbam as well.

Sources: [Isaac ben Samuel](https://en.wikipedia.org/wiki/Isaac_ben_Samuel),
[Rashi's daughters](https://en.wikipedia.org/wiki/Rashi%27s_daughters),
[Sefaria on the Ri](https://www.sefaria.org.il/topics/isaac-ben-samuel-of-dampierre),
[Rashbam](https://en.wikipedia.org/wiki/Rashbam), [Rivam](https://en.wikipedia.org/wiki/Rivam),
[Solomon ben Meir](https://www.jewishencyclopedia.com/articles/13876-solomon-ben-meir).
