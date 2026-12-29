"""Rashi's opening scene, 1066: files agree with each other."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(os.environ.get("KEHILLAH_MOD_ROOT", Path(__file__).resolve().parents[1]))


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


EVENTS = "events/kehillah_rashi_events.txt"
START = "common/on_action/kehillah_rashi_on_actions.txt"
MODIFIERS = "common/modifiers/kehillah_rashi_modifiers.txt"
LOC = "localization/english/kehillah_rashi_l_english.yml"


def scene():
    text = read(EVENTS)
    start = text.index("\nkehillah_rashi.0001 = {")
    return text[start:text.index("\n}", start)]


class RashiOpeningTests(unittest.TestCase):
    def test_opens_on_the_first_day_for_a_player(self):
        start = read(START)
        self.assertIn("trigger_event = { id = kehillah_rashi.0001 days = 1 }", start)
        self.assertIn("is_ai = no", start)

    def test_every_text_exists(self):
        loc = read(LOC)
        used = set(re.findall(r"(?:title|desc|name|custom_tooltip) = (kehillah_rashi[\w.]+)", scene()))
        self.assertGreater(len(used), 8)
        for key in used:
            self.assertRegex(loc, r"(?m)^ %s:0 " % re.escape(key))

    def test_each_choice_has_its_own_lasting_modifier(self):
        used = re.findall(r"modifier = (\w+) years = 10", scene())
        self.assertEqual(len(used), 2)
        self.assertEqual(len(set(used)), 2)
        for key in used:
            self.assertIn("\n%s = {" % key, read(MODIFIERS))
            for suffix in ("", "_desc"):
                self.assertRegex(read(LOC), r"(?m)^ %s%s:0 " % (key, suffix))

    def test_heavy_effects_stay_out_of_options(self):
        self.assertNotIn("kehillah_spark_receive_own_idea_effect", scene())
        self.assertEqual(scene().count("hidden_effect = { trigger_event = kehillah_rashi.0002 }"), 2)

    def test_the_household_is_in_the_history_files(self):
        family = read("history/characters/kehillah_historical_families_1066.txt")
        for number in re.findall(r"character:(\d+) \?=", scene()):
            self.assertRegex(family, r"(?m)^%s = .*employer = 9000201" % number)


if __name__ == "__main__":
    unittest.main()
