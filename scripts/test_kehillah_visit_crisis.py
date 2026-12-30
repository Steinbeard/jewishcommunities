"""What a visitor can do in a crisis (docs/implementation/2026-12-30-visitors-in-a-crisis.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


class VisitorCrisisTest(unittest.TestCase):
    def setUp(self):
        self.pages = read("events/kehillah_visit_crisis_events.txt")
        self.effects = read("common/scripted_effects/kehillah_visit_crisis_effects.txt")
        self.street = read("events/kehillah_visit_events.txt").split("kehillah_visit.0002 = {", 1)[0]
        self.loc = read("localization/english/kehillah_visit_crisis_l_english.yml")

    def test_every_deed_is_told_in_the_street(self):
        deeds = set(re.findall(r"flag:kvd_(\w+)", self.effects))
        self.assertEqual(len(deeds), 14)
        for deed in deeds:
            self.assertIn(f"flag:kvd_{deed} }}", self.street)
            self.assertIn(f" kehillah_visit_crisis.deed_{deed}:0 ", self.loc)

    def test_every_text_exists(self):
        keys = set(re.findall(r"(?:desc|name|title|text) = (kehillah_visit_crisis\.[\w.]+)", self.pages + self.street))
        for key in re.findall(r"KEY = (\S+)", self.pages):
            keys |= {key + ".win", key + ".lose"}
        for key in keys:
            self.assertIn(f" {key}:0 ", self.loc)

    def test_rolls_have_both_outcomes(self):
        for name in re.findall(r"(?:WIN|LOSE) = (\S+)", self.pages):
            self.assertIn(f"\n{name} = {{", self.effects)

    def test_helper_is_noted_before_the_points(self):
        for block in self.effects.split("kehillah_visit_crisis_note_helper_effect = yes")[1:]:
            self.assertIn("race_add_effect", block.split("\n}\n", 1)[0])

    def test_each_visitor_has_at_most_four_choices(self):
        for page in self.pages.split("type = character_event")[1:]:
            options = page.split("\n\toption = {")[1:]
            for hidden in ("kehillah_visit_merchant_trigger = yes", "kehillah_visit_merchant_trigger = no"):
                self.assertLessEqual(len([o for o in options if hidden not in o]), 4)
            self.assertNotIn("trigger = {", options[-1])


if __name__ == "__main__":
    unittest.main()
