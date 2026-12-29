**Status:** built 2026-12-27 and mostly played the same night ([test record](../testing/2026-12-27-daniels-notes-live-test.md)). The faults it found are fixed; the fixes, the clothes, the Rambam of 1178 and the shorter course at home are not seen yet.

**One proposal waits for Daniel's yes:** [Making the case worth reading](../spec/2026-12-27-reading-the-case.md). The other, on contracts and loans, is
[built](2026-12-27-contracts-rebuilt.md).

# Daniel's notes of 26 and 27 December

## Quieter

| What | Before | Now |
|---|---|---|
| **A sitting near you** | Every ruling of a nearby court was news | Only landmark sittings are. A community that asked you to judge waits three years before it asks again |
| **A new book** | A window for every player of the faith who had mastered a work | A window only for a rabbi or religious scholar of the same faith, and only for a book that touches them; anyone else only for a book by a relative, friend, rival or courtier. Otherwise a line in the feed, and one notice instead of two |
| **How often books are written** | Anyone learned, several a year | Leaders with a yeshiva most, other rabbis less, everyone else rarely. The aim is two or three every five years. The live test saw one in the first five, so while there are fewer than three the next comes sooner |
| **A new householder** | A window, from the first day | A line in the feed, and nothing in the first year |
| **Calls for aid** | | After one letter, no community writes for four years, except those that once helped you. The yearly chances are halved |
| **Work you ignore** | Cost opinion | Costs nothing |

## Books and study

- **A course takes 160 days,** down from 240. What events, helpers, study benches and a visit add to it is cut by the same third.
- **The journey to a teacher:** arriving now offers to stay and learn a book with him. Going home at once is still possible.
- **Text for minor books and for books written in play:** each has its own line on what it is and what it gives. A test now covers all of them.
- **Rashi** gets the ideas for his two commentaries 75 days in ("What I Brought Home from Worms"; on the second day since 2026-12-29, [note](2026-12-27-how-stories-open.md)). As a player he needs four orders of the Babylonian Talmud
  before the Talmud commentary.
- **The Rambam:** see the dated note in [his spec](../spec/2026-12-26-the-rambams-story.md).
- **"In What Language?"** is a new choice when a player begins a book. Hebrew (or Aramaic, for the Talmud) gives more Prestige and is read everywhere. His own tongue is
  easier to write, gives Piety and sends copies to three communities that speak it, but only its readers can open it. Computer-led authors choose their own tongue
  15% of the time.
- **Historical names:** an author who takes up his own historical book writes it under its own name.

## People

- **No crosses:** `gfx/portraits/portrait_modifiers/kehillah_cross_free_clothing.txt`. See "After the second round of live tests".
- **Why the Rambam had a son "Matityahu Laredi":** the game invents children for a married couple with none in the history files. One recorded child, even one
  **Corrected the same day:** a recorded dead child did not stop it. See below.
  who died, stops it. His history now has a daughter who died as a baby, and Avraham is born in play in June 1186.

## Eighteen more communities in 867 (26 became 44)

- **New places:** Lyon, Tahert, Kollam, Khanfu.
- **Places that began later until now:** Saragossa, Barcelona, Marseille, Sijilmasa, Djerba, Salonica, Aleppo, Tyre, Mosul, Hamadan, Fustat, Narbonne, Lucena, Fez.
- **What they rest on:** Agobard and Amulo on the Jews of Lyon; Natronai's letter to Lucena (about 853); Bodo at Saragossa (839); Judah, "our faithful", at Barcelona
  (876 to 877); the Kollam plates (849); Abu Zayd on Khanfu (878 to 879); the quarter at Fez under Idris II; Yehuda ibn Quraysh of Tahert, who leads that
  community. The other new leaders are invented.
- **Left out:** the Khazar lands and Crimea (nomad hosts, or no holder), Toledo and Granada, and Otranto (it shares a county with Oria).
- **How:** `scripts/kehillah_generate_spike_communities.py` (run with `PYTHONPATH=scripts`, then `kehillah_community_arms.py`). The yeshivas that Narbonne, Lucena and Fustat have in 1066
  are not set up before the year 1000.

## A visit to a community

- **One page** instead of two, with a welcome that depends on the place: a community in danger, one with a yeshiva, one that knows you.
- **The meal is a scene.** Sit with the leader, with the scholars, or with the merchants, who have letters for another community. Deliver them within three years and you are paid.
- **The household that joins you** is seen, with a scene for each trade.

Eldad's story has its own [dated note](2026-12-16-eldad-traveller.md).

## The ruling, told to everyone

"The Court Has Ruled" was written for guest judges only. It now also comes to every player at the sitting, and to either side in the case wherever they are. Someone
who did not judge is told the ruling and how each judge argued, without a line about his own argument.

## How much the householders matter

They carry weight, but not through their event. 54 script files read them: each family adds 25 to one pillar by its trade (merchants Prosperity, scholars Greatness, advocates Stability),
up to 100 for a pillar, and they fill posts, workshops and council seats. A fifth family of the same trade adds nothing to its pillar. Crowding already comes from the
number of people: adults without work make families leave. So the families stay, and only the window is gone. **Merging them into a plain number of residents** would
mean rebuilding posts, workshops and migration, and isn't recommended.

## After the second round of live tests

[Test record](../testing/2026-12-27-remaining-features-live-test.md): 1178, Troyes and Worms 1066, Lucca 867. The fixes below are **not yet seen in the game**.

- **The coral cross was still there.** `kehillah_period_clothing` put the same gown back on women of a Kehillah's court. Women are now left out of its two
  outfits with a cross. The noble gowns of the first era (Tours and Tournaments) have a small gold cross too; Jewish women wear the next era's.
- **Cloth woven with gold crosses.** Any cloak, gown or veil can draw it, and a variation can't ask who wears it. So the cloth itself has flowers there, **for
  everybody**: three pictures under `gfx/portraits/accessory_variations/textures/patterns/ep2/`, made by `scripts/kehillah_cloth_without_crosses.py`. The list of
  vanilla overrides doesn't show pictures: run that script again if an update changes them. A Jewish queen's crown keeps its small cross.
- **The Rambam's invented son.** A dead child in history doesn't stop the game. Now he isn't married in history; `kehillah_rambam_start_effect` marries him to
  Ester at the start. The daughter invented the day before is gone.
- **"Joshua ben Nun ben Nun".** Seven people had their father in the first name, and the game adds him again. They have the first name alone now.
- **"Anonymous"** stood over 16 books with a known author. It is left only where nobody is known.
- **New books came too late** (Worms: the first after four years and three months). The pace is three times as fast until the first book, and new ideas follow
  the same pace.
- **A judge with a deadly contagious disease** is no longer picked from the household.

## After the third round of live tests

Pictures 76 to 85 of the same record. **Seen working:** no crosses on Jewish women of the West in 867, flowers in the cloth, the quarter's fixes, "The Post"
naming the far town, and the characters of the sefer authors. Two fixes had failed:

- **The Rambam had a whole invented family** (a wife "Massipa" and three children). The game gives landed men who are unmarried in history a wife and children too.
  In a 1066 game saved in 1070, 1,240 of 1,760 such men had a wife, and only 2 of the 34 who were celibate or devoted. So he is celibate in the history files, and
  `kehillah_rambam_start_effect` takes that away before the wedding. Any other leader who should start without a family can be done the same way.
- **"Joshua ben Nun ben Nun" in the Ledger's page and card.** The catalog script added the father's name to four linked authors, and the game adds it by itself.

## Debug events

`kehillah_rashi_debug`, `kehillah_rambam_story_debug.8` and `.9`, `kehillah_eldad_debug.8` to `.12`, `kehillah_visit_debug.1` to `.3`.

## To look at in the game

1. **867:** the map has communities in Lyon, Tahert, Kollam and Khanfu, with arms and leaders.
2. **Eldad:** visit two communities. Do they ask about different things? Appeal to Sura once.
3. **Any adventurer:** visit a community, eat with the merchants, deliver the letters.
4. **Rashi:** the event after 75 days, then a journey to a teacher.
5. **The Rambam:** no invented son, and he can't begin the code on the first day.
6. **Begin a book:** the language page, and the title of the finished book.
7. **Judge as a guest, and be a party to a case:** the ruling arrives a day later.
8. **Seek a Seat:** the two new pictures, and faces not cut off.
9. **Five years at Worms:** is it quiet enough? Are there still two or three new books?
