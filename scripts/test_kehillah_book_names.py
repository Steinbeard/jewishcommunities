"""No two books written in play are called the same (2026-12-28)."""
import re, unittest
from pathlib import Path
import kehillah_book_names as names
import kehillah_book_subjects as subjects
import kehillah_writing_niches as niches
from test_kehillah_open_tenets import MADE, SPARKS, body, read
OBJECTS = read("common/scripted_triggers/kehillah_book_object_triggers.txt")
RULES = OBJECTS + "\n" + read("common/scripted_triggers/kehillah_writing_spark_generated_triggers.txt")
flat = lambda x: re.sub(r"\s+", " ", x)
TABLES = [niches.PATTERNS, {p: row[:2] for p, row in niches.PATTERNS_OF_KIND.items()}, *niches.PHRASES.values(), names.HEADS, *names.TAILS.values()]


def men():
    """The first names of the mod's own lists."""
    text = re.sub(r"#.*", "", read("common/culture/name_lists/kehillah_israelite_names.txt")); out = set()
    for m in re.finditer(r"\bmale_names\s*=\s*\{", text):
        end = depth = m.end(); depth = 1
        while depth: depth += {"{": 1, "}": -1}.get(text[end], 0); end += 1
        out |= {a or b for a, b in re.findall(r'"([^"]+)"|([^\s{}="]+)', text[m.end():end - 1]) if not b.isdigit()}
    return out


class BookNames(unittest.TestCase):
    def test_every_word_has_its_own_id_and_text(self):
        ids = [i for table in TABLES for i in table]
        self.assertEqual(len(ids), len(set(ids)))
        for table in TABLES:
            for i, (hebrew, english) in table.items():
                self.assertIn(f' kehillah_title_p_{i}:0 "{hebrew}"', SPARKS); self.assertIn(f' kehillah_title_g_{i}:0 "{english}"', SPARKS)
        # GetFlagName translates a flag that has the name of one of the game's texts, so new ids have a prefix.
        self.assertTrue(all(i.startswith("hd_") for i in names.HEADS)); self.assertTrue(all(i.startswith("tl_") for t in names.TAILS.values() for i in t))
        self.assertEqual(set(names.TAILS), set(niches.PHRASES))
        self.assertEqual(set(niches.POOL_OF_FORM.values()), set(names.TAILS))

    def test_no_two_titles_read_the_same(self):
        barred = set(names.barred()); made = {pair: names.plain(title) for pair, title in names.composed().items() if pair not in barred}
        hand = [names.plain(h) for table in niches.PHRASES.values() for h, _ in table.values()]
        phrases = [*made.values(), *hand]
        self.assertEqual(len(phrases), len(set(phrases)))
        self.assertFalse(set(phrases) & {names.plain(x) for x in names.DATED})
        self.assertGreater(len(phrases), 3500)
        people = men(); self.assertGreater(len(people), 150)
        named = [names.plain(row[0] + n) for table in (niches.PATTERNS, niches.PATTERNS_OF_KIND) for row in table.values() for n in people]
        self.assertFalse(set(named) & set(phrases))  # "Keter Shem Tov" was once a phrase, and is a crown of Shem Tov

    def test_a_pair_that_is_another_title_is_never_kept(self):
        rule = body(RULES, "kehillah_title_phrase_barred_trigger")
        for head, tail in names.barred(): self.assertIn(f"var:kehillah_title_phrase ?= flag:{head} var:kehillah_title_phrase_of ?= flag:{tail} ", rule)
        self.assertIn(("hd_shaarei", "tl_teshuvah"), names.barred())
        self.assertIn("kehillah_title_phrase_barred_trigger = yes", body(RULES, "kehillah_title_phrase_taken_trigger"))

    def test_a_title_is_used_up_by_a_book_and_not_by_an_offer(self):
        offers = flat(body(MADE, "kehillah_title_offers_effect"))
        self.assertNotIn("kehillah_titles_used", MADE)
        self.assertIn("limit = { kehillah_title_pattern_taken_trigger = yes } remove_variable = kehillah_title_pattern", offers)
        self.assertIn("limit = { kehillah_title_phrase_taken_trigger = yes } remove_variable = kehillah_title_phrase remove_variable = kehillah_title_phrase_of", offers)
        drawn = body(MADE, "kehillah_title_draw_pattern_effect")
        for p in niches.PATTERNS: self.assertEqual(drawn.count(f"value = flag:{p} }}"), 1, p)
        # "Iggerot Isaac" is a book of letters: an opening that says what the book is goes on such books only.
        for p, (*_, pools) in niches.PATTERNS_OF_KIND.items():
            self.assertLessEqual(set(pools), set(niches.PHRASES)); self.assertEqual(drawn.count(f"value = flag:{p} }}"), len(pools), p)
        for pool in niches.PHRASES: self.assertGreaterEqual(len(names.of_kind(pool)), 2, pool)
        drawn = body(MADE, "kehillah_title_draw_phrase_effect")
        for table in (*niches.PHRASES.values(), *names.TAILS.values()):
            for i in table: self.assertIn(f"value = flag:{i} }}", drawn)

    def test_every_kind_of_name_is_held_against_every_book_there_ever_was(self):
        for rule in ("kehillah_book_name_taken_trigger", "kehillah_book_author_name_free_trigger", "kehillah_book_glosses_taken_trigger", "kehillah_book_glosses_free_trigger",
                     "kehillah_title_pattern_taken_trigger", "kehillah_title_phrase_taken_trigger", "kehillah_title_from_subject_trigger"):
            for books in ("kehillah_books", "kehillah_books_past"): self.assertIn(f"any_in_global_list = {{ variable = {books} ", body(RULES, rule), rule)
        gone = body(read("common/scripted_effects/kehillah_book_object_effects.txt"), "kehillah_books_forget_effect")
        self.assertIn("add_to_global_variable_list = { name = kehillah_books_past target = this }", gone)

    def test_two_authors_of_one_name_are_told_apart(self):
        for rule in ("kehillah_book_same_author_name_trigger", "kehillah_book_has_drawn_pattern_trigger", "kehillah_book_has_subject_name_trigger"):
            self.assertIn("has_first_name = { character = ", body(RULES, rule), rule)
        self.assertEqual(names.PEOPLE, ["poetry_dead", "poetry_living"])

    def test_kinds_that_read_the_same_count_as_one(self):
        rule = body(RULES, "kehillah_book_same_kind_name_trigger"); texts = {}
        for n in niches.NICHES: texts.setdefault(niches.by_author(n), []).append(n)
        for kinds in texts.values():
            for n in kinds: self.assertEqual(len(kinds) > 1, f"flag:{n} " in rule, n)

    def test_a_taken_name_is_not_offered(self):
        window = flat(body(read("events/kehillah_writing_events.txt"), "kehillah_writing.0301"))
        self.assertIn("trigger = { kehillah_title_by_author_trigger = yes } custom_tooltip = kehillah_writing.0301.tt hidden_effect = { kehillah_title_give_effect = { STYLE = 1 } }", window)
        self.assertIn("text = kehillah_writing.0301.phrase_of", window)
        # A shown option reads its rule on every frame: no search through the books there.
        shown = body(RULES, "kehillah_title_by_author_trigger")
        self.assertNotIn("any_in_global_list", shown); self.assertNotIn("kehillah_book_", shown); self.assertNotIn("kehillah_title_from_subject_trigger", window)
        for v in ("own", "told"): self.assertIn(f"set_variable = kehillah_title_{v}", body(MADE, "kehillah_title_offers_effect"))
        writing = read("common/scripted_effects/kehillah_writing_effects.txt"); opened = flat(body(writing, "kehillah_writing_open_titles_effect"))
        self.assertIn("trigger = { kehillah_title_by_author_trigger = yes } kehillah_title_give_effect = { STYLE = 1 }", opened)
        self.assertIn("kehillah_book_glosses_free_trigger = yes } } kehillah_title_give_effect = { STYLE = 4 }", opened)
        for effect in ("kehillah_writing_open_titles_effect", "kehillah_writing_clear_result_effect"):
            for v in ("phrase_of", "own", "told"): self.assertIn(f"remove_variable = kehillah_title_{v}\n", body(writing, effect).replace("\r", ""))

    def test_a_name_of_two_words_is_written_with_both(self):
        name = flat(body(read("common/scripted_effects/kehillah_book_object_effects.txt"), "kehillah_book_name_effect"))
        self.assertLess(name.index("KEHILLAH_BOOK_TITLE_3C "), name.index("KEHILLAH_BOOK_TITLE_3 "))
        for later, first in (("4AB", "4B"), ("4A", "4")): self.assertLess(name.index(f"KEHILLAH_BOOK_TITLE_{later} "), name.index(f"KEHILLAH_BOOK_TITLE_{first} "))
        texts = read("localization/english/kehillah_book_object_l_english.yml")
        for key in ("3C", "4A", "4AB"): self.assertIn(f" KEHILLAH_BOOK_TITLE_{key}:0 ", texts)
        self.assertRegex(texts, r"TITLE_3C:0 .*kehillah_bk_tk'\).*kehillah_bk_tk_of'\)")
        kept = read("common/scripted_effects/kehillah_open_book_generated_effects.txt")
        self.assertIn("name = kehillah_bk_tk_of value", body(kept, "kehillah_title_give_slot_book_effect"))


if __name__ == "__main__": unittest.main()
