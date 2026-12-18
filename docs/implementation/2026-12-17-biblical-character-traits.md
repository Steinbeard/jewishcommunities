**Status:** Historical profiles implemented 2026-12-17; three source regression checks pass; xTiger error counts unchanged. New campaigns required.

# Biblical and tzadik personalities

Extends the [biblical genealogies](2026-12-15-biblical-genealogies.md), [tzadik roster](2026-12-17-tzadik-roster.md), and [fixed-personality convention](2026-10-29-personality-trait-completion.md).

Daniel requested traits for other biblical characters and at least every tzadik. Coverage combines the history saint trait with every target in the current startup tzadik registry, including Shimon bar Yochai, Akiva and Anan. Major biblical leaders and authors are also included. All 30 have three authored personality traits and one education. Moshe keeps his previously approved five-star profile; the other educations range from three to four stars. David also receives Poet.

These are editorial CK3 characterizations, not claims that a personality inventory can be established from ancient texts. Narrative episodes and traditional portrayals guide choices; thematic profiles of the minor prophets are especially interpretive. No new congenital, speech or health traits are inferred. Existing Saint, prophet, priestly, rabbinic and lineage traits are retained; saint registration, ancestry, dates, titles and names are unchanged. Random traits are disabled for these fixed profiles.

| Character | Education | Personalities | Basis / editorial rationale |
|---|---|---|---|
| Avraham | Diplomacy 4 | Generous, Brave, Zealous | Hospitality, intervention for his kin, covenantal commitment; Genesis 14, 18, 22. |
| Sarah | Diplomacy 3 | Generous, Stubborn, Impatient | Hospitality and determined intervention in the succession of her household; Genesis 16, 18, 21. |
| Yitzchak | Learning 3 | Calm, Humble, Content | The binding and his withdrawal from disputes over wells; Genesis 22, 26. |
| Rivkah | Intrigue 3 | Generous, Brave, Stubborn | Hospitality at the well, departure for Canaan, determination over the blessing; Genesis 24, 27. |
| Yaakov | Stewardship 3 | Patient, Diligent, Ambitious | Long service, household management and pursuit of the blessing; Genesis 27, 29-31. |
| Leah | Learning 3 | Patient, Compassionate, Zealous | A restrained traditional portrayal of prayer, endurance and concern for family; Genesis 29-30, Rashi on Genesis 30:21. |
| Rachel | Diplomacy 3 | Compassionate, Patient, Stubborn | Traditional compassion and endurance alongside her determined pursuit of motherhood; Genesis 29-30, Megillah 13b. |
| Yosef | Stewardship 4 | Just, Diligent, Forgiving | Administration in Egypt and reconciliation with his brothers; Genesis 39, 41, 45, 50. |
| Moshe Rabbenu | Learning 5 | Just, Humble, Wrathful | Retain the profile Daniel explicitly requested, including Stuttering. |
| Aharon | Diplomacy 4 | Calm, Compassionate, Humble | The traditional peacemaker; Avot 1:12 and the priestly role. |
| Miriam | Learning 4 | Brave, Gregarious, Zealous | Protecting Moshe and leading communal song; Exodus 2, 15. |
| Devorah | Martial 4 | Brave, Just, Zealous | Judgment and leadership against Sisera; Judges 4-5. |
| Mordechai | Diplomacy 4 | Stubborn, Brave, Just | Refusal to bow and action on behalf of the community; Esther 3-4, 10. |
| Esther | Intrigue 4 | Brave, Patient, Diligent | The carefully timed approach to the king and her petitions; Esther 4-8. |
| Daniel | Learning 4 | Temperate, Brave, Zealous | Dietary discipline and steadfast worship under royal pressure; Daniel 1, 6. |
| Yechezkel | Learning 4 | Zealous, Diligent, Stubborn | A thematic portrayal of prophetic persistence and exacting instruction; Ezekiel 3, 18, 40-48. |
| Chaggai | Learning 3 | Zealous, Diligent, Stubborn | A thematic portrayal of his repeated call to rebuild; Haggai 1-2. |
| Zechariah | Learning 4 | Zealous, Compassionate, Patient | A thematic portrayal of restoration, mercy and patient expectation; Zechariah 1, 7-8. |
| Malachi | Learning 3 | Just, Zealous, Honest | A thematic portrayal of rebukes of corrupt worship and injustice; Malachi 1-3. |
| Rabbi Akiva | Learning 4 | Patient, Diligent, Brave | Traditional late study and martyrdom; Avot de-Rabbi Natan 6, Berakhot 61b. |
| Shimon bar Yochai | Learning 4 | Zealous, Wrathful, Diligent | The cave narrative and the first emergence from it; Shabbat 33b. |
| Anan ben David | Learning 4 | Diligent, Stubborn, Just | Editorial portrait of a determined legal teacher. Not inferred from Karaite affiliation or hostile origin legends. |
| Yehoshua | Martial 4 | Brave, Zealous, Diligent | Military leadership and covenantal exhortation; Joshua 1, 24. |
| Shmuel | Learning 4 | Just, Zealous, Diligent | Judgment and the public accounting of his office; 1 Samuel 7, 12. |
| Yeshayahu | Learning 4 | Brave, Zealous, Compassionate | Prophetic commission, rebuke and consolation; Isaiah 6, 40. |
| Yirmiyahu | Learning 4 | Honest, Compassionate, Stubborn | Persistence in unwelcome prophecy and lament for his people; Jeremiah 9, 20, 26. |
| Ezra | Learning 4 | Just, Diligent, Zealous | Study and public teaching of the law; Ezra 7, Nehemiah 8. |
| Nechemiah | Stewardship 4 | Diligent, Stubborn, Brave | Rebuilding, administration and resistance to intimidation; Nehemiah 4-6. |
| David | Martial 4 | Brave, Gregarious, Lustful | Military courage, public music and the Bathsheba episode; 1 Samuel 17, 2 Samuel 6, 11. |
| Shlomo | Learning 4 | Just, Ambitious, Lustful | Judgment, royal building and his many marriages; 1 Kings 3, 5-11. |

Primary reading examples: [Genesis 18](https://mechon-mamre.org/p/pt/pt0118.htm), [Genesis 30](https://mechon-mamre.org/p/pt/pt0130.htm), [Daniel 1](https://mechon-mamre.org/p/pt/pt3401.htm). Other references above identify the narrative or tradition used, not a literal assignment of modern game traits.

Character IDs remain the same, so library authors, family links and tzadik registrations still refer to the same people. Trait and education changes are character history: they do not retroactively modify existing saved characters.

## Validation

`scripts/test_kehillah_biblical_traits.py` audits the union of history Saints, all current tzadik registry targets, and the eight additional biblical profiles: 30 people. All three checks pass: personality/education coverage, valid traits without duplicate or opposing traits, and preservation of Moshe's requested profile alongside distinct role educations and David's Poet trait. The changed history files pass `git diff --check`.

No live control is necessary to establish these history declarations. Display in a new campaign remains unverified. Git publication remains blocked by the session's read-only `.git` metadata; unrelated changes in the shared master worktree are preserved.

Final xTiger comparison retained 0 fatal reports, 1295 errors, 3302 warnings, 37 untidy reports and 156 tips. The only changed character-file warning was a stripped UTF-8 BOM on `kehillah_biblical_ancestors.txt`; its original BOM was restored and verified directly. No new script or trait errors remain.
