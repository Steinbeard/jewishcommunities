"""2026-12-29: the study scheme's chance is kept, not worked out each frame
(docs/implementation/2026-12-29-study-scheme-frame-cost.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(rel):
    return re.sub(r"#.*", "", (ROOT / rel).read_text(encoding="utf-8-sig"))


class KeptChance(unittest.TestCase):
    def test_scheme_reads_the_kept_chance(self):
        base = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        base = base[base.index("base_success_chance = {"):base.index("on_phase_completed = {")]
        self.assertIn("scope:owner.kehillah_study_course_kept_chance", base)
        self.assertNotIn("kehillah_study_course_base_chance", base)

    def test_roll_reads_the_live_chance(self):
        done = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        done = done[done.index("on_phase_completed = {"):done.index("on_start = {")]
        self.assertLess(done.index("remove_variable = kehillah_study_kept_chance"),
                        done.index("scope:scheme.scheme_success_chance"))
        self.assertNotIn("kehillah_study_keep_chance_effect", done)
        value = read("common/script_values/kehillah_study_kept_chance_values.txt")
        self.assertIn("else = { add = kehillah_study_course_base_chance }", value)

    def test_every_input_compared_is_also_kept(self):
        name = r"INPUT = (kehillah_\w+)"
        compared = re.findall(name, read("common/scripted_triggers/kehillah_study_kept_chance_triggers.txt"))
        kept = re.findall(name, read("common/scripted_effects/kehillah_study_kept_chance_effects.txt"))
        self.assertEqual(sorted(compared), sorted(kept))
        self.assertIn("kehillah_study_current_work", kept)  # books written in play share one id

    def test_widget_is_registered(self):
        self.assertIn("gui/kehillah_study_kept_chance.gui = kehillah_study_kept_chance",
                      read("gui/scripted_widgets/kehillah_scripted_widgets.txt"))


if __name__ == "__main__":
    unittest.main()
