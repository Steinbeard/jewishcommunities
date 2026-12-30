# Historical sefarim authors

**Status: SOURCE BUILT, 2026-12-13. Live check pending.** Extends the [library shelf and ledger](2026-11-08-library-shelf-and-ledger.md).

## Historical credits

The catalog distinguishes named authors, named traditional attributions, named contributors to collective works, and anonymous compilations. In-game dates for ancient and poorly documented figures are estimates or conventional dates. The catalog's composition year still controls availability and can differ considerably from the lifespan of a person named in a tradition.

For the Torah, Neviim and Ketuvim the catalog follows *Bava Batra* 14b–15a. Moses receives the Torah's traditional credit, including the source attribution for the Samaritan Pentateuch. The Prophets credit Joshua, Samuel, Jeremiah, Hezekiah and his circle, and the Great Assembly. The Writings credit David, Solomon, Samuel, Jeremiah, Moses, Hezekiah and his circle, the Great Assembly, Ezra and Nehemiah. In the catalog's three-volume model Ezra represents the Great Assembly, and the covers list selected named credits. The Orit credits the traditional authors of its underlying biblical books. Its Ge'ez translators remain anonymous. [Traditional biblical attributions](https://www.posenlibrary.com/entry/rabbis-authorship-biblical-books), [National Library of Israel, Beta Israel manuscripts](https://www.nli.org.il/en/at-your-service/announcements/beta-israel).

Ibn Gabirol was already character `9002076`. His historical *Mekor Hayyim* and poetry now use the same linked author credit. The Tosefta's attribution to Hiyya and Hoshaya is explicitly traditional. The Zohar distinguishes the traditional credit to Shimon bar Yohai and Moses de Leon's association with medieval composition. The Cochin plates link their issuer, Bhaskara Ravi Varman, using the base game's character. [Ibn Gabirol](https://plato.stanford.edu/entries/ibn-gabirol/), [Tosefta](https://www.jewishencyclopedia.com/articles/14458), [Cochin plates](https://sss.mgu.ac.in/jewish-copper-plates/).

## Implementation and verification

The catalog generator emits character links and its cache from the same registry. The shelf and ledger prefer the author recorded by the campaign for a rewritten work. Older saves that lack a character record display the text credit. In the ledger's Connections view an alternate writer does not inherit the historical writer's other books.

Run `event kehillah_library_authors_debug.1` in a fresh 1178 campaign. Check the Torah, Neviim, Ketuvim, *Mekor Hayyim*, Ibn Gabirol's *Diwan*, and an anonymous work in the shelf and ledger. Check that an alternative author's work shows the actual writer and that a legacy save without an author record displays a text credit.

**2026-12-13 playtest correction.** Each work displays one credited individual or “Anonymous.” The Torah credits Moses, Neviim uses Joshua ben Nun as a representative, and Ketuvim uses Ezra the Scribe as a representative. Their book cards use native character buttons addressed by history ID. Their underlying attribution traditions are recorded above. Other collective works with no representative credit display “Anonymous.”


## Moshe Rabbenu characterization, 2026-12-17

At Daniel's request, the existing `kehillah_sefer_author_moses` character now has the given name Moshe and the native nickname Rabbenu. His Learning education is five-star (`education_learning_5`), with Stuttering, Just, Humble and Wrathful traits. Wrathful is an authored characterization explicitly suggested by Daniel; it is not a new historical claim. His existing Saint, Possessed and Levite traits and genealogy are preserved. This updates the existing character rather than introducing another Moses; historical author and event character links retain their identity. History changes require a new campaign to populate the revised traits and nickname.

Character source checks confirm one education trait and the requested personality, speech and nickname entries. xTiger retained the baseline of 0 fatal reports, 1295 errors and 3302 warnings. Its only new suggestion was a nickname description, now supplied. The changed files pass `git diff --check`; character rendering remains untested.

## Every named author has a character, 2026-12-27

At Daniel's request. **Built and checked in source; not yet seen in the game.** Eighteen works named an author who was only text. All 18 now link to a character; works still without one are anonymous or collective.

- **Already in the mod, now linked:** Menahem ben Saruq (`9003005`, now shown by his full name) and Nathan ben Jehiel of Rome (`9002040`, alive in Rome in 1066).
- **New (`kehillah_sefer_author_*`):** Yusuf al-Basir, Jeshua ben Judah, Yusuf ibn Salama al-Askari, Abu'l-Hasan al-Suri, Eleazar ben Amram, Ahai of Shabha, Eleazar ha-Kallir, Shabbetai Donnolo, Solomon bar Samson, Benjamin of Tudela, Jonah Gerondi, Joseph Gikatilla, Asher ben Jehiel, Hasdai Crescas, Joseph Albo and Eleazar of Worms.
- **Alive at a start:** Jeshua ben Judah in 1066, with the Karaites of Ramla (he taught in Jerusalem, where the mod has no Karaite community); Eleazar of Worms in 1178, with Judah he-Hasid in Speyer.
- **Judah ben Kalonymus:** Mainz's leader of 1178 (`9001063`, "Yehuda") was a stand-in with no family. He is now identified as Eleazar's father and carries the Kalonymus dynasty.
- **Not born yet:** an author born after the start is not in the game, so the Ledger shows his name as plain text, as it already did for Ramban or Gersonides.

Lifespans are marked ESTIMATED in the history file where no source gives them: the three Samaritans, Jeshua, al-Basir's birth, Solomon bar Samson, ha-Kallir (disputed over centuries) and Gikatilla's death. Eleazar's birth is given as anywhere from 1160 to 1176; the file uses 1160. Personality traits are authored.

Ahai of Shabha is not the Aha who led Sura in 756 (`9000720`). The spelling is Jehiel throughout, as for the Anav family. Being linked also gives these men the existing pull towards writing their own book when they are alive. A new game is needed.

## Binyamin of Tudela, alive in 1178 (2026-12-30)

**Status: built at Daniel's request. Unit tests pass, no new xTiger reports. Not played.** He was dead by the 1178 start (1 July 1173), as most sources have it. Daniel wants him alive, with his book finished.

- He now dies in 1195, an invented date, and starts 1178 at 48 with 100 gold and a camp of his own at Tudela, `d_kehillah_binyamin`, "Binyamin's Company". It is set up as Petahiah's is, without a story or a start-screen card.
- *Massa'ot Binyamin* stays a book of 1173. The library marks it as written before the game begins, so he can't get the idea for it again.
- The base game makes a Benjamin of Tudela of its own, but only between 1150 and 1156, so a 1178 game has one.
- History takes effect in a new game only.

To look at: a new 1178 game, Binyamin at Tudela with his camp; the author's link on his book in the Ledger opens the living man.
