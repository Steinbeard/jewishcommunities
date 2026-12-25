"""The household economy after 2026-12-24 (pillars step 2): no wealth score, no second settlement."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def block(text, name):
    start = re.search(r"\b" + re.escape(name) + r"\s*=\s*\{", text).end()
    depth = 1
    end = start
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return text[start:end - 1]


VALUES = read("common/script_values/kehillah_household_economy_values.txt")
EFFECTS = read("common/scripted_effects/kehillah_household_economy_effects.txt")


class HouseholdEconomyTest(unittest.TestCase):
    def test_refresh_cannot_pay_or_advance_time(self):
        refresh = block(EFFECTS, "kehillah_household_economy_refresh_effect")
        self.assertNotIn("add_gold", refresh)
        self.assertNotIn("random_list", refresh)
        self.assertNotIn("monthly_income =", read("common/modifiers/kehillah_household_modifiers.txt"))

    def test_the_wealth_score_is_gone(self):
        for folder in ("common", "events", "localization", "gui"):
            for path in (ROOT / folder).rglob("kehillah_*"):
                if path.suffix in (".txt", ".yml", ".gui"):
                    text = path.read_text(encoding="utf-8-sig")
                    for old in ("kehillah_household_change_wealth", "kehillah_household_assessment_", "kehillah_households_prosperity value"):
                        self.assertNotIn(old, text, path.name)
        self.assertNotIn("add = var:kehillah_household_wealth", VALUES)
        self.assertNotIn("add_gold", EFFECTS)

    def test_native_positions_recheck_authority(self):
        positions = read("common/court_positions/types/kehillah_business_positions.txt")
        triggers = read("common/scripted_triggers/kehillah_business_triggers.txt")
        self.assertIn("kehillah_business_worker_trigger = yes", positions)
        self.assertIn("kehillah_business_household_member_of_trigger = { TITLE = scope:liege.primary_title }", positions)
        self.assertIn("kehillah_post_assignment_cooldown", positions)
        self.assertIn("salary = { gold = 0 }", positions)
        self.assertIn("NOT = { has_variable = kehillah_household_ruling }", triggers)

    def test_assignments_reset_on_migration(self):
        initialize = block(EFFECTS, "kehillah_household_economy_initialize_effect")
        self.assertIn("var:kehillah_household_business_seat ?= scope:kh_ref_title", initialize)
        self.assertIn("name = kehillah_household_assignment value = 0", initialize)

    def test_the_fair_gives_a_trade_a_boon(self):
        council = read("common/scripted_effects/kehillah_council_task_effects.txt")
        fair = block(council, "kehillah_council_moment_roll_prosperity_effect")
        self.assertIn("kehillah_fair_buyers_effect = yes", fair)
        self.assertNotIn("kehillah_council_moment_set_effect", fair)

    def test_no_event_adds_affluence_points(self):
        for folder in ("common", "events"):
            for path in (ROOT / folder).rglob("kehillah_*.txt"):
                text = path.read_text(encoding="utf-8-sig")
                self.assertNotIn("kehillah_change_pillar_effect = { PILLAR = prosperity", text, path.name)

    def test_income_updates_precede_pillar_recomputation(self):
        pulse = read("common/on_action/kehillah_on_actions.txt")
        settlement = pulse.index("kehillah_household_economy_quarter_effect = yes")
        self.assertLess(settlement, pulse.index("kehillah_quarterly_pillars_effect = yes", settlement))
        self.assertEqual(pulse.count("kehillah_household_economy_quarter_effect = yes"), 1)

    def test_panel_and_lending_use_existing_systems(self):
        domicile = read("gui/window_domicile.gui")
        self.assertIn("kehillah_employment_body", domicile)
        self.assertNotIn("kehillah_household_economy_body", domicile)
        self.assertIn("DomicileBuilding.HasParameter('kehillah_household_management')", domicile)
        self.assertIn("kehillah_dom_families_strip", read("gui/window_my_realm.gui"))
        self.assertIn("add = kehillah_household_credit_terms_rate_value", read("common/script_values/kehillah_banking_values.txt"))
        self.assertNotIn("create_title", EFFECTS)
        self.assertNotIn("set_government", EFFECTS)


if __name__ == "__main__":
    unittest.main()
