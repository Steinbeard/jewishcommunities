# Catalog audit: fixes and 24 new works

**Status:** built 2026-12-18. Generated files regenerated; xTiger reports nothing on the new works; script tests updated. **Not seen in game.** Dates and attributions of the new works come from a read-only audit by a research agent and were mostly not checked against sources; the Samaritan and Beta Israel entries are the least certain.

Depends on [the one-scale standing spec](../spec/2026-11-11-standing-one-scale.md), [reading traditions](../spec/2026-12-10-reading-traditions.md) and [the study rework](../spec/2026-12-14-study-rework.md). It adds one dated exception to the study rework's D6 (below).

## Decision: can Tradition books teach?

Daniel, 2026-12-18: "Make a judgement on if tradition books can teach."

Yes, for a rite's own inherited law and its chain of priests. No, for polemic and Rabbanite history.

- D6 keeps its four books in `NO_TEACH`: Iggeret Rav Sherira, Sefer ha-Qabbalah, Sefer ha-Berit and Toldot Yeshu. Their rewards are fervour, opinion and Learning XP, as D6 designed them.
- Kitab al-Kafi, the Tulida and Jubilees teach Tradition. For the Samaritan and Priestly traditions Tradition is the base Talmudics reading, and until now no book but the Orit itself carried it.
- The Vikuach ha-Ramban is a polemic and joins `NO_TEACH`.
- The `tradition_history` writing form now opens to the Samaritan rite as well as the Rabbanite one, so a Samaritan scholar can write the Tulida.

The list stays per book (`NO_TEACH` in `scripts/kehillah_reading_traditions.py`), so reversing this is a one-line change.

## Fixes to existing entries

| Entry | Change |
|---|---|
| Sefer ha-Mivhar | author renamed "Aaron ben Joseph ha-Rofe"; place Constantinople |
| Etz Hayyim | place Bithynia (Nicomedia) |
| Kitab al-Anwar | place Baghdad |
| Toldot Yeshu | language Aramaic |
| Mekor Hayyim | place Zaragoza |
| Kuzari | place Cordoba |
| Zohar | place Avila |
| Halakhot Gedolot, Hilkhot ha-Rif | language Aramaic (readers now need Aramaic for them) |
| Levi ben Yefet's Sefer ha-Mitzvot | year 1007 |

Left alone, for Daniel: Te'ezaza Sanbat's date (1200 in the catalog; the audit found it reached final form in the 15th century, but moving it removes the Beta Israel's law book from a 1066 start); the Mekhilta filed under Parshanut while Sifra and Sifre are Talmudics; mixed "ch"/"h" transliteration; Ibn Ezra's place and year.

## New works (IDs 196-219, appended so existing work IDs do not move)

| Key | Work | Year | Rite | Reading | Writing form |
|---|---|---|---|---|---|
| `work_kitab_almuhtawi` | Kitab al-Muhtawi (al-Basir) | 1030 | Karaite | Philosophy | Faith and Reason |
| `work_kitab_alkafi` | Kitab al-Kafi | 1042 | Samaritan | Tradition | Book of Customs |
| `work_tulida` | Tulida | 1149 | Samaritan | Tradition | Chain of the Sages |
| `work_jubilees` | Mets'hafe Kufale (Jubilees) | ancient | Haymanot | Tradition; aid to the Orit's Tradition track | none (exists at start) |
| `work_radak_neviim` | Radak on the Prophets and Psalms | 1215 | Rabbanite | Peshat; large aid to Nevi'im and Ketuvim | Torah Commentary |
| `work_sefer_hayashar_jeshua` | Sefer ha-Yashar (Jeshua ben Judah) | 1070 | Karaite | Iyyun | Book of Commandments |
| `work_kitab_altabbakh` | Kitab al-Tabbakh | 1040 | Samaritan | Philosophy | Disputation |
| `work_enoch` | Mets'hafe Henok (1 Enoch) | ancient | Haymanot | Mysticism | none |
| `work_machberet_menahem` | Mahberet Menahem | 960 | Rabbanite | Peshat | Grammar |
| `work_sefer_haarukh` | Sefer he-Arukh | 1101 | Rabbanite | Iyyun; aid to the Bavli | Talmud Commentary |
| `work_sheiltot` | She'iltot | 750 | Rabbanite | Pesak | none |
| `work_gezerot_tatnu` | Gezerot Tatnu (1096 chronicle) | 1140 | Rabbanite | none (history) | Chronicle |
| `work_piyyutei_kallir` | Piyyutim of Kallir | 620 | Rabbanite | Devotion | none |
| `work_sefer_harokeach` | Sefer ha-Rokeach | 1210 | Rabbanite | Pesak | Halakhic Treatise |
| `work_piskei_harosh` | Piskei ha-Rosh | 1320 | Rabbanite | Pesak | Halakhic Treatise |
| `work_shaarei_orah` | Sha'arei Orah | 1290 | Rabbanite | Mysticism | Hidden Order of Creation |
| `work_vikuach_haramban` | Vikuach ha-Ramban | 1263 | Rabbanite | none (polemic) | Disputation |
| `work_or_adonai` | Or Adonai | 1410 | Rabbanite | Philosophy | Faith and Reason |
| `work_sefer_haikkarim` | Sefer ha-Ikkarim | 1425 | Rabbanite | Philosophy | Faith and Reason |
| `work_gan_eden` | Gan Eden | 1354 | Karaite | Pesak | Book of Commandments |
| `work_tafsir_saadia` | Tafsir of Saadia | 930 | Rabbanite | Peshat; aid to the Torah | Torah Commentary |
| `work_massaot_binyamin` | Massa'ot Binyamin | 1173 | Rabbanite | none (history) | Chronicle |
| `work_sefer_hakhmoni` | Sefer Hakhmoni | 946 | Rabbanite | Mysticism | Hidden Order of Creation |
| `work_shaarei_teshuvah` | Sha'arei Teshuvah | 1260 | Rabbanite | Devotion | Ethical Exhortation |

Departures from the audit's suggestions:
- She'iltot teaches Pesak, not Homiletics: Homiletics is a Parshanut reading and the book is Talmudics.
- Kitab al-Kafi's writing form is Book of Customs, because the law forms are gated to the Rabbanite and Toric rites.
- Enoch has no separate standing for a Hekhalot rite: baselines exist per tradition only.
- The six works the audit marked "check first" (3 Enoch, Midrash Tehillim or Yalkut Shimoni, Abulafia, al-Qumisi, Abu'l-Fath, Mota Muse or Ardi'et) are not added.

Each work dated after 867 has a writing niche with requirements in `scripts/kehillah_writing_landmarks.py` (`EXTRA`), drafted to the existing pattern: a Learning floor, the books its author stood on, and one deed, language or temperament. These are first drafts for balance review.

Not done:
- **No author characters.** Only Radak, Ramban, Saadia and Aaron ben Elijah, who already existed, are linked. The other authors show as plain names, and no AI scholar is steered to write their books.
- **No insights** (study breakthrough text) for the new works.
- **Spine marks.** `kehillah_spine_marks.dds` holds 143 frames, so every work after the hundred authored slots (52 older works and these 24) has no mark of its own. `scripts/kehillah_generate_library_ui_assets.py` stops with a `KeyError` at `work_sifra` because `HEBREW_MARKS` was never extended. This predates the audit. Marks for the 24 new works are in the table; the 52 older ones are still missing.

## Regenerating: two traps found

Running `scripts/kehillah_library_catalog.py` and `scripts/kehillah_writing_landmarks.py` today overwrites hand-edited loc with older text held in the scripts:
- `kehillah_learn_torah_journey.0001.desc` and `.desc.fallback` in `kehillah_l_english.yml` (from `scripts/kehillah_study_narrative.py`);
- four `kehillah_future_composer_<work>_historical` lines for anonymous works in `kehillah_writing_future_titles_l_english.yml` (Yosippon, Toldot Yeshu, Te'ezaza Sanbat, Sefer ha-Chinukh).

Both were put back from the last commit after this regeneration. The scripts still hold the old text, so the next regeneration will do the same until they are updated.

Also changed: the count check for demanding reads in the catalog generator (10 to 14) and three work counts in `scripts/test_kehillah_writing_flow.py`.

## Checks

- Every generator that reads the catalog was run unchanged first, to confirm its output matched the tree, then again after the additions.
- xTiger: no report names a new work or a regenerated library file.
- Script tests: no new failures against a copy of the tree from before the change. About 30 tests fail in both; none is in the library pipeline except `test_authored_future_work_is_visible_before_historical_date`, which already failed on Lekach Tov's ledger byline.
