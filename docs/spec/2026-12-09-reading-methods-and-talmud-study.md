# Reading methods and access to Talmud study

**Status: First pass implemented in source, 2026-12-09. Live verification pending.** This extends [Books as scholarly tools](2026-12-09-books-as-scholarly-tools.md) and revises the proposed sequence in [Commentary and later landmark works](2026-11-18-commentary-and-landmark-expansion.md). The first success already represents one method on the selected text. A scholar can add other methods to the same text through new readings.

## Scope and purpose

The pilot covers Torah, Prophets and Writings, the ten catalogued Bavli and Yerushalmi volumes, and seven works of Machshavah. A book can support several methods. The opening of Learn Torah offers the methods available on the chosen book. A reader who continues normally pursues the approach suggested by their preparation and available guidance. A visiting reader uses the same calculation without the options from the standing scheme. The annual yeshiva curriculum teaches a Talmud volume only where it can actually offer guidance for that reading.

| Discipline | Methods in the pilot | Uses for future integration |
| --- | --- | --- |
| Parshanut | Midrashic Reading, Peshat, Homiletical Reading, Esoteric Reading | Exposition of a passage, textual argument, sermons, or esoteric interpretation |
| Talmudics | Iyyun, Pesak, Aggadah | Analysis of a sugya, practical rulings and responsa, or teaching Talmudic narrative |
| Machshavah | Philosophy and Theology, Defence of Tradition, Ethics and Devotion, Mysticism | Theological arguments, disputations, moral instruction, or esoteric scholarship |

Personal Literalism favors Peshat strongly. A rite that holds Literalism gives a smaller part of that advantage to its readers. Parshanut experience and study of Genesis Rabbah favor Midrashic Reading. Talmudics experience favors Iyyun, while Religious Legal Pronouncements favor Pesak. Hokhmah, Esotericism, personal traits and piety likewise distinguish readers of Machshavah. Someone trained in one method can acquire another with help from a relevant source.

Peshat has a higher initial difficulty for readers without a background in it. Historical texts enter as they become available. Early approaches to the plain sense and the later expansion of contextual exegesis can coexist in the 867 start. For the historical distinction, see [Robert A. Harris on Jewish biblical exegesis](https://www.cambridge.org/core/books/abs/new-cambridge-history-of-the-bible/jewish-biblical-exegesis-from-its-beginnings-to-the-twelfth-century/3ED76AC50E94349944ACFECBED73635A) and [Shabbat 63a](https://www.sefaria.org/Shabbat.63a.1).

## Access and odds

Ordinary study starts at 32. Pilot scripture and theology start at 12, which preserves their net starting chance from the first pass. Talmud starts at 5. Learning, personal and rite tenets, experience, traits, standing, rereads and insights produce a preparation score. Each factor contributes its own share of the preparation ceiling. For a preparation score over 100, all shares are reduced proportionally so the contribution stays within the ceiling. The tooltip lists the effective contribution of each factor and the ceiling above them. Language still matters at full strength.

The strongest available aid for the exact volume and method sets the preparation ceiling. It is 30 percentage points alone, 50 with a readable or previously mastered guide, and 40–60 with a qualified teacher. The teacher starts at 40 and can add up to 12 from Learning, 5 from Diplomacy and 3 from opinion of the student. When several teachers qualify, use the highest ceiling. A guide takes precedence if it offers a higher ceiling than the teacher. A score of 80 preparation contributes 24 points alone, 40 with a guide, or 44 with a teacher offering a 55-point ceiling. The base, language and scheme bonuses are separate. A readable aid comes from the home shelf or the selected library. A course partner, a Dayyan assigned to Learn in Chavruta, or the attending yeshiva's instructor can teach. Rashi and Rabbenu Hananel help readers follow the Bavli volumes they cover. Tosafot helps where the catalog records coverage. The Rif opens a path to Pesak in Berakhot, Moed, Nashim and Nezikin. A reread gives a familiarity bonus for a method the scholar has already mastered.

Robert Brody describes how Geonic academies privileged oral Talmud transmission even after written copies circulated. This justifies making 867 teaching especially valuable and preserving difficult independent reading. [The Geonim of Babylonia and the Shaping of Medieval Jewish Culture](https://www.jstor.org/stable/j.ctt5vkrdt).

In 1066, Isaac ben Judah at Mainz and Isaac ben Eliezer ha-Levi at Worms can teach Iyyun of Moed, Nashim and Nezikin. Each is a game representation of a scholar's range within the catalog's coarse volumes. Their yeshivot receive Nezikin, and Rashi retains his existing Nashim mastery with Iyyun recorded. A new start applies this at setup. An existing save receives it on the next annual library update for historical scholars who are still alive. Rashi describes Jacob ben Yaqar of Mainz as formative. After Jacob's death, he studied with Isaac ben Judah and then Isaac ha-Levi. [Rashi and the Rhineland academies](https://www.degruyterbrill.com/document/doi/10.9783/9780812297010-005/html).

An unassisted communal ruler reading Talmud is reminded that they can send a she’elah. The existing character interaction can lean on a qualified same-faith leader for a legal answer. Corresponding about a case and asking for help with a passage are two separate interactions. A future change can route the specific hard case from Bet Din into the letter and use learned Pesak for more detailed replies.

## Saves and rewards

Keep the existing mastered-work list for ordinary uses such as sources, writing sparks, tenet study and ordination. A new record stores the method on each work. First mastery rewards are paid once per book, even when a later course adds a different reading. An old mastery remains valid. It can teach the default method on that work, and the reader can earn named readings through study. Foundational works can still be reread. A mastered pilot title below Foundational can be revisited while it has a method left to learn.

An Authority rank earned through an applied deed, specialized bonuses in court and preaching, and more commentary coverage are follow-up work. The pilot records readings and makes access to instruction matter now.

## Live checklist

1. Read Bavli Nezikin with no guide in a disposable save. Compare the library chance, scheme breakdown and result. Read with Rashi on the shelf, then with a teacher trained in Nezikin. Verify the appropriate path and the contribution shown for it. A teacher skilled in Moed alone must give no Nezikin bonus. `event kehillah_mastery_methods_debug.1` logs the current route without changing the save.
2. Use a player with Literalism and one with Parshanut experience. Compare Peshat and Midrashic Reading. Choose both across two successful courses on the Torah and confirm first-mastery rewards occur once.
3. Repeat a reading from a pre-change save. Change books mid-course, then study at a destination yeshiva while a home study scheme is paused. Verify that each resolves its own aid and method.
4. Send a she’elah from a community without a trained Talmud reader. Check that the regular letter reaches a qualified leader and that the response leaves the asking ruler’s mastery unchanged.
5. Play Rashi in 1066 and use Plan a Yeshiva Visit for Bavli Nezikin at Worms or Mainz. Check that the destination has the book, its instructor supplies the teacher bonus, and the study tooltip shows Iyyun in English. Repeat after the annual library update in an existing save.
