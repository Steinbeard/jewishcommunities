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
                            ("common/scripted_triggers/kehillah_author_generated_triggers.txt", gen.triggers()),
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

    def test_a_great_work_has_its_own_reward_and_every_other_book_counts(self):
        text = read("common/scripted_effects/kehillah_writing_effects.txt")
        self.assertEqual(1, text.count("limit = { kehillah_author_great_work_due_trigger = no } kehillah_author_note_book_effect = yes"))
        self.assertEqual(1, text.count("kehillah_author_reward_effect = yes"))

    def test_great_works_are_historical_works_that_can_be_written(self):
        import kehillah_writing_sparks as sparks
        self.assertEqual(10, len(gen.GREAT))
        for work in gen.GREAT:
            self.assertIn(f"work_{work}", gen.LANDMARK_FORMS)
        self.assertEqual({f: ("parshanut" if row[1] == "poetry" else row[1]) for f, row in sparks.FORMS.items()}, gen.GENRE_OF_FORM)

    def test_the_house_gets_less_than_the_author(self):
        for work, (_, his, _, _, house, _, _) in gen.GREAT.items():
            for key, value in house.items():
                self.assertLess(value, his.get(key, 4), work)


if __name__ == "__main__":
    unittest.main()
