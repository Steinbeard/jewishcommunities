"""What a book is about: every kind of subject can be found, named and remembered."""
import re, unittest
from pathlib import Path
import kehillah_book_subjects as subjects
import kehillah_writing_niches as niches
import kehillah_writing_sparks as sparks
from kehillah_din_topics import TOPIC_ORDERS
ROOT = Path(__file__).resolve().parents[1]
def read(p): return (ROOT / p).read_text(encoding="utf-8-sig")
def body(text, name):
    """The block called name, comments left out."""
    text = re.sub(r"#.*", "", text); i = text.index(f"\n{name} = {{") + 1; depth = 0
    for j in range(text.index("{", i), len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if not depth: return text[i:j + 1]
HAND = read("common/scripted_effects/kehillah_book_subject_effects.txt")
MADE = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
RULES = read("common/scripted_triggers/kehillah_writing_spark_generated_triggers.txt")
LOC = read("localization/english/kehillah_book_subject_generated_l_english.yml")
class BookSubjects(unittest.TestCase):
    def test_every_subject_can_be_found_remembered_and_forgotten(self):
        for a, (form, kind, *_ ) in subjects.ABOUT.items():
            self.assertIn(form, sparks.FORMS)
            if kind != "topic": self.assertTrue(any(f"\nkehillah_subject_find_{a}_effect = {{" in t for t in (HAND, MADE)), a)
            self.assertIn(f"add_to_variable_list = {{ name = kehillah_treated_{a} ", body(MADE, "kehillah_subject_note_effect"))
            self.assertIn(f"ABOUT = {a} ", body(MADE, "kehillah_subject_forget_effect"))
    def test_every_subject_has_its_words_for_every_holder(self):
        for h, (_, abouts) in subjects.holders(sparks.SLOTS, sparks.FORM_DISC).items():
            for a in abouts: self.assertIn(f" kehillah_idea_{h}_{a}:0 ", LOC)
        for a in subjects.ABOUT: self.assertIn(f" kehillah_book_matter_{a}:0 ", LOC)
        for a in subjects.TITLED:
            self.assertIn(f" KEHILLAH_BOOK_TITLE_5_{a}:0 ", LOC)
            self.assertIn(f"set_title_name = KEHILLAH_BOOK_TITLE_5_{a} ", re.sub(r"\s+", " ", body(MADE, "kehillah_book_name_from_subject_effect")))
    def test_a_finder_leaves_its_list_empty(self):
        """A temporary list outlives its effect: the next writer in the same script got the last one's faiths."""
        for name in re.findall(r"^(kehillah_subject_find_\w+_effect) = \{", HAND, re.M):
            b = body(HAND, name)
            for l in re.findall(r"random_in_list = \{\s*list = (\w+)", b):
                self.assertRegex(b, rf"every_in_list = \{{ list = {l} remove_from_list = {l} \}}\s*\}}$", name)
    def test_flags_that_are_shown_have_a_prefix_of_their_own(self):
        """GetFlagName translates a flag when the game has a text of its name: flag:prayer came back as "Prayer"."""
        for t in TOPIC_ORDERS: self.assertIn(f"flag:on_{t} ", body(MADE, "kehillah_subject_take_topic_effect")); self.assertIn(f" kehillah_book_on_{t}:0 ", LOC)
        for s in subjects.SEASONS: self.assertIn(f"flag:season_{s} ", body(MADE, "kehillah_subject_find_poetry_season_effect")); self.assertIn(f" kehillah_book_season_{s}:0 ", LOC)
    def test_a_text_built_from_a_kind_allows_for_poetry(self):
        """The same trap: vanilla has a text called poetry, so the title read "kehillah_title_a_Poetry"."""
        for p in [*(ROOT / "localization/english").rglob("*.yml"), ROOT / "gui/kehillah_spark_cards.gui", ROOT / "gui/kehillah_sefarim_ledger.gui"]:
            for m in re.finditer(r"'(kehillah_title_[ab]_|kehillah_spark_book_|kehillah_spark_card_)', ([^\n]{12})", p.read_text(encoding="utf-8-sig")):
                if "'kehillah_niche_rival" in p.read_text(encoding="utf-8-sig")[m.end():m.end() + 60]: continue  # only kinds that compete
                self.assertEqual(m[2], "Select_CStri", (p.name, m[1]))
        self.assertNotIn("'Poetry'", read("gui/kehillah_sefarim_ledger.gui"))
    def test_kinds_with_a_subject_are_never_closed_to_their_author(self):
        """The subject keeps two books of a kind apart, so writing one does not end the kind."""
        kinds = [n for n in niches.NICHES if n in subjects.FORMS or n.startswith("law_") and n not in ("law_code", "law_mitzvot")]
        self.assertLessEqual({"chronicle", "minhag", "responsa"}, set(kinds))
        for n in kinds: self.assertIn(n, niches.REPEATS); self.assertNotIn(n, niches.COMPETES)
    def test_the_naming_rule_compares_like_with_like(self):
        """A shown option reads every line of its rule: a town against a faith wrote an error each frame."""
        b = re.sub(r"\s+", " ", body(RULES, "kehillah_book_has_subject_name_trigger"))
        self.assertRegex(b, r"trigger_if = \{ limit = \{ var:kehillah_bk_about \?= [^}]*\} (trigger_if = \{ limit = \{ [^}]*\} \} )?var:kehillah_bk_subject \?=")
        self.assertIn("trigger_else = { always = no }", b)
    def test_a_book_carries_its_subject(self):
        import kehillah_books_from_slots as slots
        self.assertLessEqual({"about", "subject"}, set(slots.FACTS))
        record = read("common/scripted_effects/kehillah_open_book_generated_effects.txt")
        for k in ("about", "subject"): self.assertIn(f"set_variable = {{ name = kehillah_bk_{k} ", record)
        self.assertIn("kehillah_subject_note_effect = yes", record)
    def test_no_text_in_an_option_reads_root(self):
        """ROOT is blank in the tooltip of an event's option."""
        self.assertNotIn("ROOT.", read("localization/english/kehillah_book_subject_l_english.yml").split("kehillah_writing_copied_for_home_tt", 1)[1].split("\n", 1)[0])
if __name__ == "__main__": unittest.main()
