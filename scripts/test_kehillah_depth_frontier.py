"""Regression tests for historical knowledge and the writing opportunity."""
from pathlib import Path
import re
import unittest
ROOT=Path(__file__).resolve().parents[1]
def read(rel): return (ROOT/rel).read_text(encoding="utf-8-sig")

class DepthFrontierTests(unittest.TestCase):
    def test_records_are_distinct_and_never_reset(self):
        effects=read("common/scripted_effects/kehillah_reading_depth_effects.txt")
        step=effects.split("kehillah_depth_step_effect = {",1)[1].split("# Character scope: raise",1)[0]
        self.assertIn("scope:kehillah_depth_new >= 3",step)
        self.assertIn("scope:kehillah_depth_new > rite.var:kehillah_record_$W$_$M$",step)
        self.assertNotIn("name = kehillah_school value = this",step)
        self.assertIn("kehillah_depth_raise_frontier_effect",step)
        reset=effects.split("kehillah_depth_reset_one_frontier_effect = {",1)[1].split("# Rite scope.",1)[0]
        self.assertIn("kehillah_established_$W$_$M$",reset)
        self.assertIn("kehillah_living_$W$_$M$",reset)
        self.assertLess(reset.index("kehillah_depth_remember_frontier_effect"),reset.index("name = kehillah_frontier_$W$_$M$"))
        self.assertNotIn("remove_variable = kehillah_record_",effects)

    def test_written_frontier_requires_acceptance(self):
        values=read("common/script_values/kehillah_mastery_methods_generated_values.txt")
        self.assertIn("kehillah_lib_available_work_targum_onkelos_trigger = yes kehillah_lib_rite_standing_work_targum_onkelos >= 7",values)
        effects=read("common/scripted_effects/kehillah_mastery_methods_generated_effects.txt")
        for n in range(1,101):
            slot=f"work_authored_{n:02d}"
            self.assertIn(f"kehillah_lib_available_{slot}_trigger = yes kehillah_lib_rite_standing_{slot} >= 7",effects)
        pshat=values.split("kehillah_depth_frontier_base_work_tanakh_torah_pshat = {",1)[1].split("\n}",1)[0]
        self.assertNotIn("global_var:kehillah_wguide_depth_",pshat)

    def test_seed_bookmark_only_and_xp_only_for_rabbis(self):
        seed=read("common/scripted_effects/kehillah_depth_background_effects.txt")
        self.assertIn("NOT = { has_global_variable = kehillah_depth_bookmark_initialized }",seed)
        self.assertIn("every_living_character",seed)
        self.assertIn("is_adult = yes faith.religion = religion:judaism_religion",seed)
        self.assertIn("has_trait = kehillah_rabbi_trait",seed)
        self.assertNotIn("add_piety",seed)
        self.assertNotIn("trigger_event",seed)
        self.assertNotIn("name = kehillah_school value = this",seed)
        on=read("common/on_action/kehillah_library_on_actions.txt")
        self.assertEqual(on.count("kehillah_depth_initialize_bookmark_effect = yes"),1)
        self.assertIn("kehillah_depth_initialize_bookmark_effect = yes",on.split("yearly_global_pulse",1)[0])
        triggers=read("common/scripted_triggers/kehillah_mastery_methods_generated_triggers.txt")
        for work,method in re.findall(r"W = (work_\w+) M = (\w+) D =",seed):
            self.assertIn(f"kehillah_reading_{work}_{method}_offered_trigger =",triggers)

    def test_school_follows_great_work_publication(self):
        writing=read("common/scripted_effects/kehillah_writing_effects.txt")
        pos=writing.index("set_variable = { name = kehillah_school value = this }")
        context=writing[pos-600:pos]
        self.assertIn("var:kehillah_writing_spark_tier ?= 3",context)
        self.assertIn("has_variable = kehillah_sefer_my_latest_work",context)
        self.assertIn("flag:landmark",context)
        self.assertIn("flag:original",context)
        self.assertIn("name = kehillah_writing_comment_target value = var:kehillah_reading_pioneer_target",writing)
        pioneer=read("common/scripted_effects/kehillah_mastery_methods_generated_effects.txt").split("kehillah_reading_pioneer_spark_effect = {",1)[1].split("\n}",1)[0]
        self.assertIn("name = kehillah_spark_parshanut_tier value = 3",pioneer)
        self.assertIn("name = kehillah_spark_talmudics_tier value = 3",pioneer)

    def test_success_intro_and_tier_concepts(self):
        custom=read("common/customizable_localization/kehillah_study_result_custom_loc.txt")
        intro=custom.split("KehillahStudyResultIntro = {",1)[1]
        self.assertEqual(intro.count("var:kehillah_study_finished_result ?= 1"),11)
        loc=read("localization/english/kehillah_study_result_l_english.yml")
        concepts=read("common/game_concepts/kehillah_mastery_tier_concepts.txt")
        for tier in range(1,6):
            self.assertIn(f"[kehillah_mastery_tier_{tier}|E]",loc)
            self.assertIn(f"kehillah_mastery_tier_{tier} =",concepts)
        self.assertIn("KehillahStudyResultIntro",loc)

if __name__ == "__main__": unittest.main()
