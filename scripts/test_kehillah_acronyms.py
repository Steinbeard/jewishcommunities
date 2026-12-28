"""Names made of initials, and the books called by them (2026-12-28)."""
import re
import unittest
from pathlib import Path
import kehillah_acronyms as acronyms
import kehillah_book_names as names
import kehillah_writing_niches as niches

ROOT = Path(__file__).resolve().parents[1]
def read(p): return (ROOT / p).read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
def body(text, name): return re.search(rf"^{re.escape(name)} = \{{\n(.*?)^\}}", text, re.M | re.S)[1]


class Acronyms(unittest.TestCase):
    def test_the_rules_give_the_names_men_really_had(self):
        for a, b, name in (("m", "m", "Rambam"), ("m", "n", "Ramban"), ("sh", "m", "Rashbam"), ("sh", "a", "Rashba"), ("l", "g", "Ralbag"),
                           ("d", "z", "Radbaz"), ("a", "d", "Ra'avad"), ("a", "n", "Ra'avan"), ("y", "a", "Riva"), ("y", "sh", "Rivash"),
                           ("y", "m", "Rivam"), ("y", "n", "Rivan"), ("sh", "y", "Rashbi"), ("sh", "sh", "Rashbash"), ("sh", "tz", "Rashbatz")):
            self.assertEqual(acronyms.ben(a, b), name)
        for a, b, name in (("sh", "y", "Rashi"), ("d", "k", "Radak"), ("y", "f", "Rif"), ("y", "d", "Rid")): self.assertEqual(acronyms.short(a, b), name)
        styles = acronyms.table()
        self.assertEqual([styles["rabbenu"]["n", None], styles["rabbenu"]["a", None], styles["mahar"]["m", None], styles["levi"]["z", None], styles["levi"]["m", None]],
                         ["Ran", "Rosh", "Maharam", "Razah", "Ramah"])

    def test_nobody_is_given_a_name_that_is_taken_or_a_word(self):
        given = [n for rows in acronyms.table().values() for n in rows.values()]
        self.assertFalse(set(given) & (acronyms.KEPT | acronyms.UNFIT))
        for name, style in acronyms.every().values(): self.assertRegex(name, "^(Ri|Ra|Rosh|Mahar)"); self.assertLess(len(name), 10)

    def test_every_name_of_our_lists_has_a_letter(self):
        text = re.sub(r"#.*", "", read("common/culture/name_lists/kehillah_israelite_names.txt")); listed = set()
        for m in re.finditer(r"\bmale_names\s*=\s*\{", text):
            depth, i = 1, m.end()
            while depth: depth += {"{": 1, "}": -1}.get(text[i], 0); i += 1
            listed |= {w for w in re.findall(r'[^\s{}="]+', text[m.end():i - 1]) if not w.isdigit()}
        have = [n for row in acronyms.LETTERS.values() for n in row]
        self.assertEqual(len(have), len(set(have))); self.assertFalse(listed - set(have))

    def test_the_files_are_as_generated(self):
        for path, make in acronyms.FILES.items(): self.assertEqual(read(path), make(), path)
        texts = read("localization/english/kehillah_acronym_generated_l_english.yml"); defined = read("common/nicknames/kehillah_acronym_generated_nicknames.txt")
        used = set(re.findall(r"take_effect = \{ N = (\w+) \}", read("common/scripted_effects/kehillah_acronym_generated_effects.txt")))
        self.assertEqual(used, set(acronyms.every()))
        for s in used:
            self.assertIn(f"nick_kehillah_rt_{s} = {{", defined)
            for key in (f"nick_kehillah_rt_{s}", f"nick_kehillah_rt_{s}_desc", f"kehillah_title_p_rt_{s}", f"kehillah_title_g_rt_{s}"): self.assertIn(f" {key}:0 ", texts)

    def test_a_celebrated_book_earns_it(self):
        for path, name in (("common/scripted_effects/kehillah_sefer_effects.txt", "kehillah_standing_announce_effect"),
                           ("common/scripted_effects/kehillah_open_book_generated_effects.txt", "kehillah_standing_announce_book_effect")):
            told = body(read(path), name)
            self.assertIn(">= 6", told); self.assertIn("kehillah_acronym_earn_effect = { NOTICE = yes }", told)
        self.assertIn('KEHILLAH_STANDING_6:0 "Celebrated"', read("localization/english/kehillah_sefer_l_english.yml"))
        once = read("common/scripted_effects/kehillah_books_from_slots_generated_effects.txt")
        self.assertIn("kehillah_acronyms_carry_over_effect = yes", once)

    def test_no_father_is_made_up(self):
        made = read("common/scripted_effects/kehillah_acronym_effects.txt")
        self.assertNotIn("set_father", made); self.assertNotIn("create_character", made)
        drawn = body(made, "kehillah_acronym_draw_effect")
        for style in ("ben", "short"): self.assertRegex(drawn, rf"trigger = \{{ exists = father \}}\s+kehillah_acronym_{style}_effect")
        for style in ("rabbenu", "mahar"): self.assertRegex(drawn, rf"10 = \{{ kehillah_acronym_{style}_effect = yes")

    def test_books_are_called_by_it(self):
        drawn = body(read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt"), "kehillah_title_draw_acronym_effect")
        for pool in niches.PHRASES:
            self.assertGreaterEqual(len(names.of_acronym(pool)), 5, pool); self.assertEqual(len(names.of_acronym(pool)), len(set(names.of_acronym(pool))))
        for p in niches.PATTERNS_OF_ACRONYM: self.assertIn(f"value = flag:{p} }}", drawn)
        taken = body(read("common/scripted_triggers/kehillah_book_object_triggers.txt"), "kehillah_book_has_drawn_pattern_trigger")
        self.assertIn("var:kehillah_bk_tk_of ?= scope:kehillah_title_author.var:kehillah_title_pattern_of", taken)
        named = body(read("common/scripted_effects/kehillah_book_object_effects.txt"), "kehillah_book_name_effect")
        self.assertLess(named.index("var:kehillah_bk_style ?= 2 exists = var:kehillah_bk_tk_of"), named.index("KEHILLAH_BOOK_TITLE_2 "))
        self.assertIn("text = kehillah_writing.0301.pattern_of", read("events/kehillah_writing_events.txt"))


if __name__ == "__main__": unittest.main()
