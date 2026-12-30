"""Binyamin of Tudela is alive in 1178 with a camp at Tudela, and his book is finished."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUTHOR = "kehillah_sefer_author_benjamin_of_tudela"
TITLE = "d_kehillah_binyamin"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def block(text, key):
    return re.search(rf"(?ms)^{key} = \{{.*?^\}}", text).group(0)


class BinyaminTests(unittest.TestCase):
    def test_he_lives_past_the_start_and_holds_his_camp(self):
        man = block(read("history/characters/kehillah_historical_sefer_authors.txt"), AUTHOR)
        died = int(re.search(r"(\d+)\.\d+\.\d+ = \{ death", man).group(1))
        self.assertGreater(died, 1178)
        history = block(read("history/titles/kehillah_binyamin_titles.txt"), TITLE)
        self.assertIn("1178.10.1 = {", history)
        self.assertIn(f"holder = {AUTHOR}", history)
        self.assertIn("government = landless_adventurer_government", history)
        # The camp ends no later than he does.
        self.assertLessEqual(int(re.search(r"(\d+)\.1\.1 = \{ holder = 0", history).group(1)), died)

    def test_camp_is_at_tudela_with_a_name_and_arms(self):
        self.assertIn("capital = c_tudela", block(read("common/landed_titles/kehillah_binyamin_titles.txt"), TITLE))
        self.assertIn(f" {TITLE}:0 ", read("localization/english/kehillah_binyamin_l_english.yml"))
        block(read("common/coat_of_arms/coat_of_arms/kehillah_adventurer_coas.txt"), TITLE)

    def test_his_book_counts_as_written_before_the_start(self):
        study = read("common/scripted_effects/kehillah_library_study_generated_effects.txt")
        year = re.search(r"kehillah_wk_work_massaot_binyamin_year value = (\d+)", study)
        self.assertLess(int(year.group(1)), 1178)


if __name__ == "__main__":
    unittest.main()
