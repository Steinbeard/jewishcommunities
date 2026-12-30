import re
import unittest
from pathlib import Path

import kehillah_author_rewards as gen

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


class AuthorRewardTests(unittest.TestCase):
    def test_outputs_are_current(self):
        for path, lines in (("common/modifiers/kehillah_author_modifiers.txt", gen.modifiers()),
                            ("common/script_values/kehillah_author_values.txt", gen.values()),
                            ("common/scripted_effects/kehillah_author_generated_effects.txt", gen.effects()),
                            ("localization/english/kehillah_author_generated_l_english.yml", gen.loc())):
            self.assertEqual(read(path).strip(), "\n".join(lines).strip(), path)

    def test_every_set_of_genres_has_a_modifier_and_a_name(self):
        self.assertEqual(7, len(gen.SETS))
        loc = read("localization/english/kehillah_author_generated_l_english.yml")
        self.assertIn('"Posek, Darshan, and Philosopher"', loc)
        for s in gen.SETS:
            self.assertIn(f" {gen.modifier(s)}:0 ", loc)

    def test_every_book_genre_counts(self):
        import kehillah_writing_sparks as sparks
        counted = {v for row in gen.GENRES.values() for v in row[4]}
        self.assertEqual(set(), {row[1] for row in sparks.FORMS.values()} - counted)

    def test_only_his_own_books_count_and_the_count_comes_before_the_report(self):
        text = read("common/scripted_effects/kehillah_writing_effects.txt")
        gate = r"has_variable = kehillah_writing_original \} "
        self.assertEqual(1, len(re.findall(gate + "kehillah_author_note_book_effect = yes", text)))
        self.assertEqual(1, len(re.findall(gate + "kehillah_author_refresh_effect = yes", text)))


if __name__ == "__main__":
    unittest.main()
