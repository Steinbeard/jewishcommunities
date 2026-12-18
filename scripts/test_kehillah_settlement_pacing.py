"""Structural regression checks for the migration-first voluntary founding routes.

These check script wiring, not the engine's AI scheduling or demographic balance.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")

def block(path, key):
    source = read(path)
    start = source.index(key + " = {")
    opening = source.index("{", start)
    depth = 1
    for i in range(opening + 1, len(source)):
        if source[i] == "{":
            depth += 1
        elif source[i] == "}":
            depth -= 1
            if depth == 0:
                return source[opening + 1:i]
    raise AssertionError(key)

class SettlementPacingTests(unittest.TestCase):
    def test_organic_gate(self):
        source = block("common/scripted_triggers/kehillah_settlers_triggers.txt",
                       "kehillah_ai_organic_founding_ready_trigger")
        for term in ("kehillah_ai_founding_available_trigger = yes",
                     "kehillah_idle_excess_value >= kehillah_ai_founding_min_adults",
                     "var:kehillah_founding_pressure_quarters >= kehillah_ai_founding_crowded_quarters",
                     "NOT = { kehillah_migration_destination_available_trigger = yes }",
                     "count >= kehillah_ai_founding_min_adults",
                     "kehillah_leave_candidate_trigger = yes"):
            self.assertIn(term, source)
        source = read("common/scripted_effects/kehillah_scripted_effects.txt")
        self.assertIn("remove_variable = kehillah_founding_pressure_quarters", source)

    def test_ordinary_decision_no_invitation_bypass(self):
        source = block("common/decisions/kehillah_settlers_decisions.txt",
                       "kehillah_send_out_settlers_decision")
        self.assertIn("kehillah_community_crowded_trigger = yes", source)
        self.assertNotIn("kehillah_settlers_invited_destination_trigger", source)
        self.assertIn("kehillah_ai_organic_founding_ready_trigger = yes", source)

    def test_migration_first(self):
        source = block("common/script_values/kehillah_leave_values.txt",
                       "kehillah_leave_ai_will_do_value")
        self.assertIn("kehillah_migration_destination_available_trigger = yes", source)
        source = block("common/scripted_effects/kehillah_leave_effects.txt",
                       "kehillah_leave_go_effect")
        self.assertIn("kehillah_household_can_take_newcomers_trigger = yes", source)
        self.assertIn("NOT = { is_in_list = kh_leave_takers }", source)
        self.assertIn("kehillah_leave_wander_effect = yes", source)

    def test_shared_cooldown(self):
        paths = {
            "common/scripted_effects/kehillah_natural_founding_effects.txt": "kehillah_settlers_go_effect",
            "common/scripted_effects/kehillah_invitation_effects.txt": "kehillah_invitation_merchant_go_effect",
            "common/scripted_effects/kehillah_wanderer_effects.txt": "kehillah_wanderers_found_effect",
            "common/scripted_effects/kehillah_exiles_effects.txt": "kehillah_found_community_here_effect",
        }
        for path, key in paths.items():
            self.assertIn("kehillah_ai_founding_record_effect = yes", block(path, key))
        self.assertIn("kehillah_ai_founding_interval_years = 3",
                      read("common/script_values/kehillah_natural_founding_values.txt"))
        self.assertIn("kehillah_ai_founding_available_trigger = yes",
                      block("common/scripted_effects/kehillah_wanderer_effects.txt",
                            "kehillah_wanderers_yearly_effect"))

    def test_invitation_single_named_site_and_renewal(self):
        source = block("common/scripted_effects/kehillah_invitation_effects.txt",
                       "kehillah_invitation_issue_effect")
        self.assertIn("capital_county = { save_scope_as = kehillah_call_county }", source)
        self.assertIn("name = kehillah_invitation_open value = yes years = kehillah_invitation_call_years", source)
        self.assertIn("name = kehillah_invitation_cooldown value = yes years = 20", source)
        source = block("common/scripted_effects/kehillah_invitation_effects.txt",
                       "kehillah_invitation_answered_effect")
        self.assertIn("var:kehillah_invitation_county ?= scope:kh_invitation_new_leader", source)
        self.assertIn("remove_variable = kehillah_invitation_county", source)
        self.assertIn("remove_variable = kehillah_invitation_open", source)

    def test_ai_letter_retries_and_viability(self):
        source = block("events/kehillah_invitation_events.txt", "kehillah_invitation.0020")
        self.assertIn("kehillah_invitation_call_open_trigger = yes", source)
        self.assertIn("NOT = { kehillah_ai_invitation_pacing_trigger = yes }", source)
        self.assertIn("trigger_event = { id = kehillah_invitation.0020 days = { 240 360 } }", source)
        self.assertEqual(source.count("kehillah_ai_invitation_party_ready_trigger = yes"), 2)

    def test_hosts_and_exceptions(self):
        source = block("common/scripted_triggers/kehillah_invitation_triggers.txt",
                       "kehillah_ai_invitation_eligible_trigger")
        self.assertIn("capital_county ?= { kehillah_founding_site_base_trigger = yes }", source)
        self.assertNotIn("NOT = { kehillah_ruler_hosts_a_community_trigger = yes }", source)
        source = block("common/scripted_triggers/kehillah_invitation_triggers.txt",
                       "kehillah_ai_invitation_pacing_trigger")
        self.assertIn("scope:kehillah_policy_host ?= { is_ai = no }", source)
        self.assertIn("kehillah_norman_special_invitation", source)
        self.assertIn("has_variable = kehillah_exiles_from",
                      block("common/scripted_triggers/kehillah_invitation_triggers.txt",
                            "kehillah_ai_adventurer_founding_allowed_trigger"))
        self.assertIn("has_variable = kehillah_invitation_cooldown",
                      block("events/kehillah_norman_conquest_events.txt",
                            "kehillah_norman_conquest.0002"))

if __name__ == "__main__":
    unittest.main()
