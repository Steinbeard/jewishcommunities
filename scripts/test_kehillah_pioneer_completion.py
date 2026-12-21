"""Source regression checks for integrated pioneer rewards and teaching schools."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def read(p):
    return (ROOT / p).read_text(encoding="utf-8-sig")

class PioneerCompletion(unittest.TestCase):
    def test_no_delayed_event_and_automatic_free_slot(self):
        depth = read("common/scripted_effects/kehillah_reading_depth_effects.txt")
        self.assertNotIn("id = kehillah_depth.0001", depth)
        # 2026-12-21: a step gives an inspiration of its own accord; there is no offer to answer.
        self.assertIn("kehillah_spark_from_step_effect = { W = $W$ M = $M$ }", depth)
        event = read("events/kehillah_study_torah_events.txt").split("kehillah_study_torah.0002 = {")[0]
        self.assertNotIn("kehillah_study_pioneer_pending_trigger", event)
        self.assertIn("KEHILLAH_STUDY_NO_PLACE_DESC", event)
    def test_distinct_students_advanced_under_rosh(self):
        effect = read("common/scripted_effects/kehillah_study_pioneer_effects.txt")
        teaching = effect.split("kehillah_school_record_teaching_effect = {", 1)[1]
        self.assertIn("scope:kehillah_depth_new >= var:kehillah_depth_first_$W$_$M$", teaching)
        self.assertIn("scope:kehillah_depth_rebbe_depth >= scope:kehillah_depth_new", teaching)
        self.assertIn("has_court_position = rosh_yeshiva_kehillah_position", teaching)
        self.assertLess(teaching.index("NOT = { is_target_in_variable_list"), teaching.index("add_to_variable_list"))
        self.assertLess(teaching.index(">= kehillah_school_teaching_students_required", teaching.index("kehillah_school_taught_count_$W$_$M$")), teaching.index("name = kehillah_school value = this"))
        self.assertIn("NOT = { var:kehillah_school ?= this }", teaching)
    def test_reading_follows_inspiration_into_the_book(self):
        sparks = read("common/scripted_effects/kehillah_writing_spark_generated_effects.txt")
        self.assertIn("name = kehillah_writing_way value = var:kehillah_spark_$S$_way", sparks)
        publication = read("common/scripted_effects/kehillah_mastery_methods_effects.txt")
        self.assertIn("name = kehillah_wk_$SLOT$_reading value = var:kehillah_writing_way", publication)

if __name__ == "__main__":
    unittest.main()
