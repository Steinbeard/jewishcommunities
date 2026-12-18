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
        event = read("events/kehillah_study_torah_events.txt").split("kehillah_study_torah.0002 = {")[0]
        self.assertIn("kehillah_study_pioneer_pending_trigger = yes NOT = { kehillah_study_pioneer_slot_occupied_trigger = yes }", event)
        self.assertIn("KEHILLAH_STUDY_PIONEER_REPLACE_TT", event)
        self.assertEqual(event.count("custom_tooltip = KEHILLAH_STUDY_PIONEER_KEEP_TT"), 3)
        self.assertIn("kehillah_study_pioneer_clear_effect = yes", event)
    def test_supported_works_match_slot_gates(self):
        import re
        triggers = read("common/scripted_triggers/kehillah_depth_pioneer_triggers.txt")
        can, occupied = triggers.split("kehillah_study_pioneer_slot_occupied_trigger = {", 1)
        book = r"var:kehillah_reading_pioneer_work \?= flag:(work_\w+)"
        self.assertEqual(set(re.findall(book, can)), set(re.findall(book, occupied)))
    def test_distinct_students_advanced_under_rosh(self):
        effect = read("common/scripted_effects/kehillah_study_pioneer_effects.txt")
        teaching = effect.split("kehillah_school_record_teaching_effect = {", 1)[1]
        self.assertIn("scope:kehillah_depth_new >= var:kehillah_depth_first_$W$_$M$", teaching)
        self.assertIn("scope:kehillah_depth_rebbe_depth >= scope:kehillah_depth_new", teaching)
        self.assertIn("has_court_position = rosh_yeshiva_kehillah_position", teaching)
        self.assertLess(teaching.index("NOT = { is_target_in_variable_list"), teaching.index("add_to_variable_list"))
        self.assertLess(teaching.index(">= kehillah_school_teaching_students_required", teaching.index("kehillah_school_taught_count_$W$_$M$")), teaching.index("name = kehillah_school value = this"))
        self.assertIn("NOT = { var:kehillah_school ?= this }", teaching)
    def test_pioneer_metadata_follows_spark_into_project(self):
        effect = read("common/scripted_effects/kehillah_study_pioneer_effects.txt")
        for discipline in ("parshanut", "talmudics"):
            self.assertIn(f"kehillah_spark_{discipline}_pioneer_reading", effect)
        writing = read("common/scripted_effects/kehillah_writing_effects.txt")
        self.assertIn("name = kehillah_writing_pioneer_reading value = var:kehillah_spark_$DISC$_pioneer_reading", writing)
        publication = read("common/scripted_effects/kehillah_mastery_methods_effects.txt")
        self.assertIn("name = kehillah_wk_$SLOT$_reading value = var:kehillah_writing_pioneer_reading", publication)

if __name__ == "__main__":
    unittest.main()
