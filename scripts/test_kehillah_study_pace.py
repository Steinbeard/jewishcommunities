"""2026-12-29: how long a course of study takes (docs/implementation/2026-12-29-study-pace.md)."""
import re
import unittest
from pathlib import Path

import kehillah_study_pace as pace

ROOT = Path(__file__).resolve().parent.parent


def read(rel):
    return re.sub(r"#.*", "", (ROOT / rel).read_text(encoding="utf-8-sig"))


class StudyPace(unittest.TestCase):
    def test_the_curve(self):
        self.assertEqual([pace.course_days(n) for n in (5, 10, 20, 30, 45)], [180, 126, 74, 55, 55])
        days = [pace.course_days(n) for n in range(31)]
        self.assertEqual(days, sorted(days, reverse=True))

    def test_files_are_as_generated(self):
        for rel, make in pace.FILES.items():
            self.assertEqual((ROOT / rel).read_text(encoding="utf-8-sig"), make(), rel)

    def test_script_and_generator_share_their_numbers(self):
        scheme = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        self.assertIn(f"base_progress_goal = {pace.BASE}\n", scheme)
        self.assertRegex(scheme, r"\n\tspeed_per_skill_point = 0\n")
        values = read("common/script_values/kehillah_study_pace_values.txt")
        self.assertIn(f"kehillah_study_shortest_course_days = {pace.SHORTEST}\n", values)
        self.assertIn(f"max = {pace.TOP_LEARNING}\t", values)
        self.assertIn(f"multiply = {pace.DEPTH_DAYS}\t", values)

    def test_a_missing_modifier_is_put_back(self):
        move = read("common/scripted_effects/kehillah_study_pace_effects.txt").split("kehillah_study_pace_move_effect = {", 1)[1]
        self.assertRegex(move, r"\n\tkehillah_study_pace_\$KIND\$_on_effect = yes\n}")
        effects = pace.effects()
        self.assertEqual(effects.count("add_scheme_modifier"), effects.count("NOT = { has_scheme_modifier"))

    def test_nothing_gives_a_course_flat_days(self):
        for path in list((ROOT / "events").glob("kehillah_*.txt")) + list((ROOT / "common").rglob("kehillah_*.txt")):
            text = re.sub(r"#.*", "", path.read_text(encoding="utf-8-sig"))
            self.assertNotRegex(text, r"add_scheme_progress = (\d|kehillah)", path.name)

    def test_a_course_begun_again_forgets_its_credit(self):
        for rel in ("common/schemes/scheme_types/kehillah_study_torah_scheme.txt",
                    "common/scripted_effects/kehillah_library_effects.txt",
                    "common/scripted_effects/kehillah_study_agent_effects.txt",
                    "common/scripted_effects/kehillah_yeshiva_effects.txt",
                    "events/kehillah_learn_torah_journey_events.txt",
                    "events/kehillah_study_torah_events.txt"):
            text = read(rel)
            self.assertEqual(len(re.findall(r"reset_scheme_progress = yes", text)),
                             len(re.findall(r"reset_scheme_progress = yes\s+remove_variable = kehillah_study_credit", text)), rel)


if __name__ == "__main__":
    unittest.main()
