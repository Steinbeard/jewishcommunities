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
