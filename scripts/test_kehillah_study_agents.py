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
        self.assertIn("kehillah_study_teacher_may_sit_trigger = { READER = scope:owner }", teacher)
        rule = read("common/scripted_triggers/kehillah_study_agent_triggers.txt").split("kehillah_study_teacher_may_sit_trigger = {")[1]
        self.assertIn("kehillah_study_teacher_eligible_trigger = yes", rule)

    def test_scheme_adds_slots_and_syncs(self):
        text = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        self.assertIn("agent_groups_owner_perspective", text)
        self.assertEqual(text.count("kehillah_study_add_agent_slots_effect = yes"), 2)  # on_start, on_monthly
        self.assertEqual(text.count("kehillah_study_sync_agents_effect = yes"), 2)  # on_monthly, on_phase_completed
        self.assertNotIn("add = scope:owner.kehillah_study_chavrusa_bonus_value", text)

    def test_chavruta_counts_once(self):
        """2026-12-23 (Daniel): the slot is his whole contribution; no flat bonus beside it."""
        for name in ("kehillah_library_language_values", "kehillah_track_chance_generated_values",
                     "kehillah_study_option_tooltip_generated_values", "kehillah_reading_depth_values"):
            self.assertNotIn("kehillah_depth_chavruta_bonus", read(f"common/script_values/{name}.txt"))
        self.assertNotIn("kehillah_depth_chavruta_bonus", read("scripts/kehillah_reading_depth.py"))
        gui = read("gui/kehillah_scheme_widget.gui")
        self.assertIn("kehillah_study_chavruta_contribution", gui)
        self.assertNotIn("kehillah_study_native_chance_adjustment", gui)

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

    def test_book_visit_runs_scheme_for_players(self):
        eff = read("common/scripted_effects/kehillah_library_journey_effects.txt")
        block = eff[eff.index("kehillah_journey_study_work_effect = {"):]
        block = block[:block.index("\n}\n")]
        self.assertIn("kehillah_visit_runs_scheme_trigger = yes", block)
        self.assertIn("kehillah_learn_torah_journey.0008", block)
        self.assertIn("kehillah_learn_torah_journey.0007", block)
        ev = read("events/kehillah_learn_torah_journey_events.txt")
        e8 = ev[ev.index("kehillah_learn_torah_journey.0008 = {"):ev.index("kehillah_learn_torah_journey.0030 = {")]
        for part in ("kehillah_journey_set_work_id_effect = yes", "start_scheme", "kehillah_visit_study_modifier",
                     "kehillah_learn_torah_journey.0030"):
            self.assertIn(part, e8)
        gen = read("common/scripted_effects/kehillah_library_journey_generated_effects.txt")
        self.assertIn("kehillah_journey_set_work_id_effect = {", gen)

    def test_visit_ids_match_the_shelf(self):
        gen = read("common/scripted_effects/kehillah_library_journey_generated_effects.txt")
        block = gen[gen.index("kehillah_journey_set_work_id_effect = {"):]
        ids = dict(re.findall(r"flag:(work_\w+) \}\n\t\tset_variable = \{ name = kehillah_study_current_work_id value = (\d+) \}", block.replace("\r", "")))
        gui = read("common/scripted_guis/kehillah_library_study_gui.txt")
        shelf = dict(re.findall(r"kehillah_lib_study_(work_\w+) = \{[\s\S]*?WORK_ID = (\d+)", gui))
        self.assertGreater(len(ids), 20)
        for work, i in shelf.items():
            if work in ids:
                self.assertEqual(ids[work], i, work)

    def test_visit_assigns_agents_and_term_teacher_sets_book(self):
        ev = read("events/kehillah_learn_torah_journey_events.txt")
        e30 = ev[ev.index("kehillah_learn_torah_journey.0030 = {"):ev.index("kehillah_learn_torah_journey.0031 = {")]
        self.assertIn("kehillah_study_force_agent_effect = { AGENT = scope:kehillah_visit_teacher SLOT = kehillah_agent_teacher DAYS = kehillah_visit_agent_days }", e30)
        self.assertIn("kehillah_study_open_course_effect = yes", e30)
        sch = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        self.assertIn("trigger_event = kehillah_study_torah.0001", sch)
        self.assertNotIn("trigger_event = kehillah_learn_torah_journey.0031", sch)
        # 2026-12-29: what follows the completion event (kehillah_study_result_follow_effect).
        result = read("common/scripted_effects/kehillah_study_result_effects.txt")
        self.assertIn("kehillah_visit_teacher_sets_book_trigger = yes", result)
        self.assertIn("trigger_event = kehillah_learn_torah_journey.0031", result)
        self.assertIn("trigger_event = kehillah_study_guidance.0001", result)
        yes = read("common/scripted_effects/kehillah_yeshiva_effects.txt")
        self.assertIn("id = kehillah_learn_torah_journey.0030 days = 1", yes)

    def test_visit_end_clears(self):
        act = read("common/activities/activity_types/kehillah_learn_torah_journey.txt")
        self.assertEqual(act.count("kehillah_visit_leave_effect = yes"), 2)
        self.assertIn("days = kehillah_visit_book_ceiling_days", act)
        ev = read("events/kehillah_study_torah_events.txt")
        self.assertIn("name = kehillah_study_torah.0001.go_home", ev)


    def test_host_provides_the_chavruta(self):
        # 2026-12-16 (Daniel: "Host provides one").
        eff = read("common/scripted_effects/kehillah_study_agent_effects.txt")
        sync = eff[eff.index("kehillah_study_sync_agents_effect = {"):eff.index("kehillah_study_add_agent_slots_effect = {")]
        self.assertIn("NOT = { has_variable = kehillah_visit_agents }", sync)
        # 2026-12-23: an empty seat no longer ends the partnership
        self.assertNotIn("kehillah_chavruta_end_effect", sync)
        leave = eff[eff.index("kehillah_visit_leave_effect = {"):]
        self.assertNotIn("kehillah_chavruta_end_effect", leave)
        self.assertIn("kehillah_chavruta_take_seat_effect = yes", leave)
        agents = read("common/schemes/agent_types/kehillah_study_agent_types.txt")
        self.assertIn("NOT = { is_courtier_of = scope:owner }", agents)
        self.assertIn("has_variable = kehillah_visit_host_chavruta", agents)
        ev = read("events/kehillah_learn_torah_journey_events.txt")
        e32 = ev[ev.index("kehillah_learn_torah_journey.0032 = {"):]
        # 2026-12-29: shared with the monthly check of a yeshiva term
        self.assertIn("kehillah_visit_seat_teacher_effect = yes", e32)
        seat = eff[eff.index("kehillah_visit_seat_teacher_effect = {"):]
        self.assertIn("kehillah_study_clear_teacher_slot_effect = yes", seat[:seat.index("\n}")])
        self.assertNotIn("kehillah_study_clear_agent_slots_effect", e32)
        e30 = ev[ev.index("kehillah_learn_torah_journey.0030 = {"):ev.index("kehillah_learn_torah_journey.0031 = {")]
        self.assertIn("set_variable = kehillah_visit_host_chavruta", e30)

    def test_one_lasting_chavruta(self):
        """2026-12-23 (Daniel: "Build it"): the course's chavruta and the yeshiva's are one."""
        def effect(text, name):
            start = text.index("\n" + name + " = {")
            return text[start:text.index("\n}", start)]
        ch = read("common/scripted_effects/kehillah_chavruta_effects.txt").replace("\r", "")
        bind = effect(ch, "kehillah_chavruta_bind_effect")
        self.assertIn("set_relation_kehillah_chavruta", bind)
        self.assertIn("kehillah_chavruta_drop_relation_effect = yes", effect(ch, "kehillah_chavruta_end_effect"))
        self.assertIn("remove_relation_kehillah_chavruta", effect(ch, "kehillah_chavruta_forget_dead_effect"))
        # being apart does not end it
        self.assertNotIn("can_partner_trigger", effect(ch, "kehillah_chavruta_check_effect"))
        # he sits down in every new book, and at the start of a course
        self.assertIn("kehillah_chavruta_take_seat_effect = yes", effect(ch, "kehillah_study_open_course_effect"))
        ag = read("common/scripted_effects/kehillah_study_agent_effects.txt").replace("\r", "")
        self.assertIn("kehillah_chavruta_take_seat_effect = yes", effect(ag, "kehillah_study_add_agent_slots_effect"))
        # on a term the rosh pairs you
        self.assertIn("NOT = { has_variable = kehillah_visit_host_chavruta }", effect(ch, "kehillah_chavruta_take_seat_effect"))
        # nothing else makes the relation
        for path in (ROOT / "common").rglob("*.txt"):
            if path.name != "kehillah_chavruta_effects.txt":
                self.assertNotIn("set_relation_kehillah_chavruta", path.read_text(encoding="utf-8-sig"), path.name)
        inv = read("common/character_interactions/00_invite_agent_to_scheme.txt")
        self.assertIn("kehillah_chavruta_joined_effect = { PARTNER = scope:recipient }", inv)
        act = read("common/activities/activity_types/kehillah_learn_torah_journey.txt")
        self.assertIn("scope:owner.var:kehillah_chavruta_partner ?= this", act)
        self.assertIn("NOT = { scope:special_option ?= flag:kehillah_visit_term }", act)

    def test_visit_keeps_the_home_book(self):
        ev = read("events/kehillah_learn_torah_journey_events.txt")
        e08 = ev[ev.index("kehillah_learn_torah_journey.0008 = {"):ev.index("kehillah_learn_torah_journey.0030 = {")]
        self.assertLess(e08.index("name = kehillah_visit_home_work_id"), e08.index("kehillah_journey_set_work_id_effect = yes"))
        self.assertIn("scheme_progress", e08)
        leave = read("common/scripted_effects/kehillah_study_agent_effects.txt")
        self.assertIn("multiply = scope:kehillah_visit_leaver.var:kehillah_visit_home_progress", leave)

    def test_chavruta_card_and_slot_agree(self):
        agents = read("common/schemes/agent_types/kehillah_study_agent_types.txt")
        self.assertEqual(agents.count("value = kehillah_agent_chavruta_aptitude_value"), 3)
        self.assertIn("kehillah_reading_partner_knows_bonus", agents)
        self.assertIn("kehillah_chavruta_together_bonus_value", agents)
        card = read("common/script_values/kehillah_writing_values.txt")
        self.assertIn("add = kehillah_agent_chavruta_friend_bonus", card)


if __name__ == "__main__":
    unittest.main()
