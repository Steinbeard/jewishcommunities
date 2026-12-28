**Status: BUILT BY READING ONLY, 2026-12-28. Not linted, not played.** Approved by Daniel. Twenty-two new communities and five older ones at new dates: 12 more in 867, 16 more in 1066, 17 more in 1178. Nineteen invented leaders renamed. The table with leaders and sources: [the scenario note](../scenarios/2026-12-28-more-communities.md).

# More communities at the three starts

## How it is built

- The new towns are rows in `scripts/kehillah_generate_spike_communities.py`; their arms are in `scripts/kehillah_community_arms.py`. Rerun both after a change, then `scripts/kehillah_generate_history_character_trigger.py`.
- Ramla and Attaleia keep their old titles (`..._karaites`) and have a Rabbanite leader at the earlier start. `scripts/kehillah_generate_karaite_communities.py` can now seat such men. It also writes al-Gharbiya's 1066 Nasi, which before was a hand edit that a rerun would have lost.
- Lucca's 1178 seat is in the hand-written `history/titles/kehillah_v51_bookmark_titles.txt`.
- New characters are 9001350 to 9001395 (9001378 is unused).
- A community ends as the older ones do: its title falls vacant and has no holder at the later start. Gabès also has a recorded loss, the Almohad conquest of 1159.

## Choices

- **Size.** In 1066 the small ones are Nisibis, Nishapur, Merv, Tiflis, Derbent, Taranto, Benevento, Chios and Attaleia. In 1178 they are Wasit, Tiflis, Derbent, Lucca, Trani, Messina, Benevento, Chalcis and Seleucia. The rest are middling. None is major.
- **Rite.** The Apulian towns (Venosa, Trani, Taranto) follow Minhag Yerushalmi at every start, as Bari and Otranto do. Salerno and Ramla do so in 867 only.
- **Tiflis, 867.** Musa's sect was neither Rabbanite nor Karaite. He has the Karaite rite, the nearest there is. That he led the community is an assumption.
- **Siraf** has the thinnest evidence of all. Drop it first if 867 feels too full.
- **867** gains Iraq, Persia, the Caucasus and Apulia. Khazaria stays without communities, because its lords are Jews.

## Names

No two leaders of one community now share a first name at different starts. These were renamed; all were invented men:

| Community | Start | Was | Now |
|---|---|---|---|
| Alexandria | 867 | Avraham | Elazar |
| Balkh | 1178 | Binyamin | Natan |
| Bari | 1066 | Amittai | Shlomo |
| Bari | 1178 | Amittai | Yosef |
| Constantinople | 1066 | Moshe | Yehuda |
| Constantinople | 1178 | Moshe | Elyakim (the warden in Benjamin of Tudela) |
| Djerba | 1066 | Natan | Shimon |
| Djerba | 1178 | Natan | Yosef |
| Gerona | 1178 | Avraham | Yosef |
| Hamadan | 867 | Mordechai | Ezra |
| Isfahan | 1178 | Daniel | Sar Shalom (head of the community in Benjamin) |
| Orléans | 1178 | Yitzhak | Moshe |
| Otranto | 1066 | Menachem | Yehuda |
| Palermo | 1178 | Natan | Avraham |
| Rome | 1178 | Yitzhak | Daniel (chief rabbi in Benjamin) |
| Sana'a | 1178 | Yehuda | Shlomo |
| Sijilmasa | 1066 | Shlomo | Yaakov |
| Tyre | 867 | Efraim | Shmuel |
| Tyre | 1066 | Efraim | Yaakov |

Left alone: Lucena, where Yitzhak ibn Ghiyyat and Yitzhak Alfasi are both historical, and the historical lines of the Gaonate, the academies and the Exilarchate.

## What to look at

Start a new game for each; an old save does not get the new towns.

1. **867.** Look for Wasit, Nisibis, Nishapur, Merv, Siraf, Tiflis, Gabès, Venosa, Taranto, Salerno, Ramla and Nicaea. Venosa's Quarter stands in Trani's county.
2. **867, Tiflis.** Moshe should be a Karaite scholar with no Rabbi trait. His courtiers should be Karaites too.
3. **1066.** Look for Wasit, Nisibis, Nishapur, Merv, Tiflis, Derbent, Gabès, Trani, Taranto, Salerno, Capua, Naples, Benevento, Salonica, Chios and Attaleia. Attaleia's leader should be a Rabbanite and Ramla's a Karaite.
4. **1178.** Look for Wasit, Nisibis, Tiflis, Derbent, Trani, Taranto, Capua, Naples, Benevento, Messina, Lucca, Corinth, Chalcis, Halmyros, Chios, Rhodes and Seleucia. Gabès should show as a lost community.
5. **Titles.** Open the title history of Bari, Tyre and Constantinople in 1178. No leader should carry a number.
6. **Arms and text.** Each new title has its own arms, a name and a description.
7. **Families.** The invented leaders have no written wives or children, as before; the game may give them some.
8. **Speed and memory.** The 1178 start grows from 73 communities to 90. Compare the time to load and the first months with an older build.
9. **`error.log`** on a fresh start: nothing about the new titles or characters.
