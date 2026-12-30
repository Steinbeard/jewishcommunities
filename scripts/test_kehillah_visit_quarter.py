"""The quarter of a community as a place to walk about in (docs/implementation/2026-12-27-the-quarter-as-a-place.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("0001", "0002", "0004", "0005", "0006", "0007", "0008", "0009", "0010")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


class QuarterTest(unittest.TestCase):
    def setUp(self):
        self.visit = read("events/kehillah_visit_events.txt")
        self.effects = read("common/scripted_effects/kehillah_visit_effects.txt")

    def event(self, number):
        return self.visit.split(f"kehillah_visit.{number} = {{", 1)[1].split("\n}\n", 1)[0]

    def test_every_page_has_its_own_picture(self):
        """Without one an adventurer sees the inside of his own tent."""
        for page in PAGES:
            self.assertIn("override_background", self.event(page), page)
            self.assertNotIn("theme = realm", self.event(page), page)

    def test_every_option_leads_somewhere(self):
        ways_out = ("trigger_event = ", "kehillah_visit_back_to_quarter_effect", "kehillah_visit_prayed_effect",
                    "kehillah_visit_stay_in_market_effect", "kehillah_visit_return_to_settlement_effect",
                    "kehillah_eldad_start_effect")
        for page in PAGES:
            body = self.event(page)
            if re.search(r"\n\tafter = \{[\s\S]*trigger_event", body):
                continue
            for option in body.split("\n\toption = {")[1:]:
                self.assertTrue(any(way in option for way in ways_out), option[:80])

    def test_a_page_can_always_be_left(self):
        for page, option in (("0001", "0001.d"), ("0002", "0002.d"), ("0006", "0006.leave"), ("0007", "0007.leave"), ("0008", "0008.leave"),
                             ("0009", "0009.back"), ("0010", "0010.back")):
            block = self.event(page).split(f"name = kehillah_visit.{option}\n", 1)[1].split("\n\t}", 1)[0]
            self.assertNotIn("trigger = {", block, option)

    def test_rolls_have_both_outcomes(self):
        loc = read("localization/english/kehillah_visit_community_l_english.yml")
        rolls = re.findall(r"KEY = (kehillah_visit\.\S+)[\s\S]*?WIN = (\S+)\s+LOSE = (\S+)", self.visit)
        self.assertGreaterEqual(len(rolls), 9)
        for key, win, lose in rolls:
            self.assertIn(f"\n{win} = {{", self.effects)
            self.assertIn(f"\n{lose} = {{", self.effects)
            self.assertIn(f" {key}.win:0 ", loc)
            self.assertIn(f" {key}.lose:0 ", loc)

    def test_the_tavern_is_as_the_game_has_it(self):
        square = read("events/dlc/ep3/ep3_laamp_decision_events.txt")
        tavern = square.split("#Tribal Holding Option: Visit the local tavern", 1)[1].split("# Jewish Communities, 2026-12-27", 1)[0]
        self.assertNotIn("kehillah", tavern)
        self.assertIn("trigger_event = ep3_laamp_decision_event.1030", tavern)

    def test_merchants_have_their_own_way_in_and_out(self):
        hub = read("events/kehillah_merchant_visit_hub_override.txt")
        self.assertIn("trigger_event = kehillah_visit.0001", hub)
        self.assertIn("id_override_priority", hub)
        back = self.effects.split("kehillah_visit_return_to_settlement_effect = {", 1)[1].split("\n}\n", 1)[0]
        self.assertIn("trigger_event = gdp_visit_holding_decision_event.1000", back)
        household = self.event("0006").split("name = kehillah_visit.0001.b\n", 1)[1].split("\n\t}", 1)[0]
        self.assertEqual(household.count("kehillah_visit_merchant_trigger = no"), 2)

    def test_every_good_has_a_name_and_is_kept(self):
        loc = read("localization/english/kehillah_visit_community_l_english.yml")
        pick = self.effects.split("kehillah_visit_pick_ware_effect = {", 1)[1].split("\n}\n", 1)[0]
        note = self.effects.split("kehillah_visit_note_ware_effect = {", 1)[1].split("\n}\n", 1)[0]
        goods = set(re.findall(r"flag:(kvw_\w+)", pick))
        self.assertEqual(len(goods), 8)
        for good in goods:
            self.assertIn(f" kvware_{good}:0 ", loc)
            self.assertIn(f"value = flag:{good} }}", note)

    def test_every_errand_ends(self):
        self.assertIn("id = kehillah_visit.0011 days = 1096", self.effects)
        self.assertIn("kehillah_visit_letters_years_value = 3\n", read("common/script_values/kehillah_visit_values.txt"))


if __name__ == "__main__":
    unittest.main()
