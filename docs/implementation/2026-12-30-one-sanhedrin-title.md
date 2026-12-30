# One Sanhedrin title, from Hillel to the restored court

**Status:** built 2026-12-30, **not played**. Needs a new game for the ancient history; a restart for the rest.
Daniel: "give the patriarchs the historical Sanhedrin title and link the restored Sanhedrin to the same historical title",
then "a single Sanhedrin head of faith title along with a kehilla of X instead of 'academy at Sepphoris'".
**Supersedes** his decision of 2026-10-19 that the Nasi's community is renamed ("Sanhedrin of Jerusalem") and heads the
faith ([V47](../spec/v47-gaon-and-the-seat-of-the-sanhedrin.md)), and the academy titles in
[the rabbinic history](2026-12-07-community-and-rabbinic-history.md). Uses the men of [the documented pedigrees](2026-12-30-documented-pedigrees.md).

## The history

`d_kehillah_historical_sanhedrin_tiberias` (the key stays) is the **Great Sanhedrin**; it was the "Sanhedrin of Tiberias".
Its holders are Hillel, Shimon, Gamliel the Elder, Shimon, Gamaliel II (with Elazar ben Azarya in between), Shimon ben
Gamaliel II, Judah ha-Nasi, Gamaliel III, Judah II, Gamaliel IV, Judah III, Hillel II, Gamaliel V, Judah IV, Gamaliel VI.
It is vacant in 70-80, 118-140 and from 425.

Beside it they lead a community: the **Kehillah of** Yavneh, Usha, Beit She'arim and Sepphoris (each was an "Academy of"),
and from 240 the Kehillah of Tiberias, which is the playable one. Two things stay as they were:

- The four before 70 lead no community. Jerusalem with the Temple standing was not a Kehillah in the mod's sense.
- The **Rabbinic Academy of Tiberias** keeps its name. Yohanan, Elazar and Ammi headed it while the Patriarchs led the town.

Dates before 170 are modeled. That Hillel and his house headed the Sanhedrin is the tradition of the Mishnah and Talmud;
historians doubt it for the time of the Temple.

## In play

- The Great Sanhedrin is the head-of-faith title of every restored court. Its holder's community or realm stays his first
  title and keeps its own name. A mere count has the Sanhedrin first, as it outranks his county.
- `kehillah_sanhedrin_take_office_effect` gives it at the restoration, to each new Nasi, the day after and yearly. It is
  elected with the seat and the community.
- When the court lapses, the faith's head is cleared first and the title is vacant after; it can be restored later.
- The Nasi must still hold land: the engine puts a landless head of faith on the church government.
- **Older saves:** at the yearly check the headship moves to the Great Sanhedrin and the community gets its own name back.
  While a ruling of the court stands, which the old title carries, nothing moves until it is replaced.

## How to test it

Never tried before: a community leader whose faith is headed by a title other than his community. A king's court always had
a title of its own; a community's was the community, renamed.

Start the game again first, in debug mode. Use a new game and a save you can throw away. Each command goes in the console;
close it and unpause. The report is a window, one line for each check, "Right" or "Wrong". The same lines are in `debug.log` as
`GREAT_SANHEDRIN: PASS` or `FAIL`.

**A. A community leader** (Worms 1066, or any adult Rabbinic leader). The one that matters most.

1. `event kehillah_great_sanhedrin_debug.1`, then unpause for ten days. It gives him what the restoration needs, with
   Jerusalem and Tiberias, and restores the Sanhedrin. A message that the Great Sanhedrin can sit comes first.
2. In the report every line should be Right, above all "keeps his Quarter". Look at the Quarter yourself, and at the
   community's name. Save here.
3. `event kehillah_great_sanhedrin_debug.3`: he dies. Go on as his heir, unpause for five days, then
   `event kehillah_great_sanhedrin_debug.2`. No child of his should have the title unless the members chose him.
4. Load the save. `event kehillah_great_sanhedrin_debug.4`: a ruler of another faith takes the seat. After three days nobody
   holds the title, the faith is not tied to it, and he still leads his community and has his Quarter.
5. Load the save. `event kehillah_great_sanhedrin_debug.5`: the Sanhedrin is put back as in an older save. After three days
   the report should be as in step 2, and the community should have its own name again.

**B. A king.** In a new game with a Jewish leader: `event kehillah_endgame_debug.50` makes him king of Jerusalem. Unpause for
three days, then `event kehillah_great_sanhedrin_debug.1`. His kingdom should be his first title.

**C. The history.** Open the Great Sanhedrin's title from the report's Nasi and look at its past holders: Hillel to
Gamaliel VI, each called Nasi. Judah ha-Nasi should also have the Kehillah of Sepphoris.

`event kehillah_great_sanhedrin_debug.2` shows the report at any time.
