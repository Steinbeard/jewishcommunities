"""2026-12-16: the study scheme's chavruta and teacher agent slots
(docs/implementation/2026-12-16-study-agents.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig")


class StudyAgents(unittest.TestCase):
    def test_agent_types_exist_with_contributions(self):
        text = read("common/schemes/agent_types/kehillah_study_agent_types.txt")
        self.assertRegex(text, r"kehillah_agent_chavruta = \{[\s\S]*?contribution_type = success_chance")
        self.assertRegex(text, r"kehillah_agent_teacher = \{[\s\S]*?contribution_type = speed")
        # speed shortens the phase only when negative
        teacher = text[text.index("kehillah_agent_teacher = {"):]
        self.assertIn("multiply = -1", teacher)
        self.assertIn("kehillah_study_teacher_eligible_trigger = yes", teacher)

    def test_scheme_adds_slots_and_syncs(self):
        text = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        self.assertIn("agent_groups_owner_perspective", text)
        self.assertEqual(text.count("kehillah_study_add_agent_slots_effect = yes"), 2)  # on_start, on_monthly
        self.assertEqual(text.count("kehillah_study_sync_agents_effect = yes"), 2)  # on_monthly, on_phase_completed
        self.assertNotIn("add = scope:owner.kehillah_study_chavrusa_bonus_value", text)

    def test_slots_added_once(self):
        text = read("common/scripted_effects/kehillah_study_agent_effects.txt")
        block = text[text.index("kehillah_study_add_agent_slots_effect = {"):]
        self.assertIn("NOT = { has_variable = kehillah_study_agent_slots }", block)
        self.assertIn("add_agent_slot = kehillah_agent_chavruta", block)
        self.assertIn("add_agent_slot = kehillah_agent_teacher", block)

    def test_teacher_rule(self):
        text = read("common/scripted_triggers/kehillah_study_agent_triggers.txt")
        for part in ("rosh_yeshiva_kehillah_position", "church_holding",
                     "kehillah_is_karaite_character_trigger", "kehillah_agent_karaite_teacher_min_learning"):
            self.assertIn(part, text)

    def test_reading_teacher_is_the_slot(self):
        trig = read("common/scripted_triggers/kehillah_reading_depth_triggers.txt")
        self.assertIn("scope:kehillah_reading_student.var:kehillah_study_teacher_agent ?= this", trig)
        gen = read("common/script_values/kehillah_mastery_methods_generated_values.txt")
        self.assertIn("var:kehillah_study_teacher_agent = {", gen)
        # the court's and the enrolled yeshiva's roshim teach a player only from the slot
        self.assertRegex(gen, r"if = \{ limit = \{ is_ai = yes has_variable = kehillah_yeshiva_enrolled \}")

    def test_loc(self):
        loc = read("localization/english/kehillah_study_agent_l_english.yml")
        for key in ("kehillah_agent_chavruta", "kehillah_agent_chavruta_i", "kehillah_agent_chavruta_desc",
                    "kehillah_agent_teacher", "kehillah_agent_teacher_i", "kehillah_agent_teacher_desc"):
            self.assertRegex(loc, rf"(?m)^ {key}:0 ")


if __name__ == "__main__":
    unittest.main()
