"""Source checks for the first-steps lesson and the quiet first year of contracts."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSON = "common/tutorial_lessons/kehillah_welcome_advice.txt"
TEXT = "localization/english/kehillah_welcome_advice_l_english.yml"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def top_block(text, name):
    start = re.search(rf"^{name} = \{{", text, re.M).start()
    return text[start:text.index("\n}\n", start) + 3]


class FirstStepsTest(unittest.TestCase):
    def setUp(self):
        self.lesson = top_block(read(LESSON), "kehillah_first_steps")
        self.steps = re.findall(r"^\t(kehillah_first_steps_\w+) = \{", self.lesson, re.M)
        self.text = dict(re.findall(r'^ (\w+):\d* "(.*)"$', read(TEXT), re.M))

    def test_opens_by_itself_without_an_alert(self):
        self.assertIn("start_automatically = yes", self.lesson)
        self.assertNotIn("kehillah_first_steps }", read("common/important_actions/kehillah_welcome_advice.txt"))

    def test_every_target_is_a_step_and_every_step_can_be_reached(self):
        targets = set(re.findall(r"target = (\w+)", self.lesson)) - {"lesson_finish"}
        self.assertEqual(targets - set(self.steps), set())
        self.assertEqual(set(self.steps), targets)

    def test_every_step_can_be_left(self):
        for name in self.steps[:-1]:
            step = self.lesson.split(f"\t{name} = {{", 1)[1].split("\n\t}\n", 1)[0]
            self.assertIn('button_id = "skip"', step, name)
            self.assertIn('button_id = "next"', step, name)

    def test_text_is_there(self):
        for name in self.steps:
            self.assertIn(name, self.text)
            self.assertIn(name + "_desc", self.text)
        for prompt in re.findall(r'text = "(\w+_prompt)"', self.lesson):
            self.assertIn(prompt, self.text)

    def test_text_names_things_that_exist(self):
        everything = "\n".join(self.text.values())
        self.assertNotIn("Community's Goal", everything)
        names = "\n".join(
            p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("kehillah*.yml")
            if p.name != Path(TEXT).name)
        for decision in ("Learn Torah", "Convene the Bet Din", "Seek a Rabbi", "Distribute Tzedakah"):
            self.assertIn(decision, everything)
            self.assertRegex(names, rf'kehillah_\w*decision:\d* "{decision}"')

    def test_widgets_the_mod_owns_are_there_once(self):
        gui = read("gui/window_my_realm.gui")
        self.assertEqual(gui.count('name = "kehillah_laws_tab_tutorial_uses_this"'), 1)
        for widget in ("my_realm_window", "realm_panel_top_laws"):
            self.assertIn(f'widgetid = "{widget}"', gui)
        self.assertIn('widgetid = "domicile_window"', read("gui/window_domicile.gui"))


class QuietFirstYearTest(unittest.TestCase):
    def test_no_offer_in_the_first_year(self):
        roll = top_block(read("common/scripted_effects/kehillah_contract_effects.txt"), "kehillah_ct_board_roll_effect")
        starts = roll.index("name = kehillah_ct_first_wait ")
        waits = roll.index("has_variable = kehillah_ct_first_wait }")
        self.assertLess(starts, waits)
        self.assertLess(waits, roll.index("kehillah_ct_make_offer_effect = yes"))
        self.assertIn("NOT = { has_game_rule = kehillah_work_offers_often }", roll)

    def test_normal_lies_between_rare_and_often(self):
        values = read("common/script_values/kehillah_contract_values.txt")
        chance = {k: int(v) for k, v in re.findall(r"^kehillah_ct_offer_chance(_rare|_often)? = (\d+)$", values, re.M)}
        self.assertLess(chance["_rare"], chance[""])
        self.assertLess(chance[""], chance["_often"])


if __name__ == "__main__":
    unittest.main()
