"""2026-12-22 (Daniel): a first reading has its own odds, and the penalty for unknown ground
looks at the whole faith (docs/implementation/2026-12-22-first-reading-odds.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def body(text, name):
    return text.split(f"\n{name} = {{", 1)[1].split("\n}", 1)[0]


class FirstReadOdds(unittest.TestCase):
    chances = read("common/script_values/kehillah_library_language_values.txt")
    methods = read("common/script_values/kehillah_mastery_methods_generated_values.txt")
    tooltip = read("common/script_values/kehillah_study_option_tooltip_generated_values.txt")
    works = re.findall(r"(?m)^kehillah_reading_(work_\w+)_course = ", methods)

    def test_course_is_minus_one_only_before_a_core_text_is_read(self):
        self.assertGreater(len(self.works), 30)
        for w in self.works:
            course = body(self.methods, f"kehillah_reading_{w}_course")
            self.assertIn(f"kehillah_reading_{w}_core_trigger = yes NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{w} }} }} }} value = -1", course)

    def test_odds_never_read_the_method_past_the_course(self):
        for w in self.works:
            for g in (1, 2, 3):
                self.assertNotIn(f"kehillah_reading_{w}_method = ", body(self.chances, f"kehillah_lib_chance_g{g}_{w}"), w)

    def test_base_chance_holds_the_first_reading(self):
        values = read("common/script_values/kehillah_reading_depth_values.txt")
        bases = dict(re.findall(r"(?m)^(kehillah_\w+) = (\d+)$", values + read("common/script_values/kehillah_mastery_methods_values.txt") + read("common/script_values/kehillah_language_values.txt")))
        for base in ("kehillah_reading_base_talmud", "kehillah_reading_base_specialized", "kehillah_study_chance_base"):
            self.assertEqual(int(bases[base + "_first"]), int(bases[base]) + 20)

    def test_first_reading_tooltip_has_no_method_row(self):
        for w in self.works:
            text = "".join(body(self.tooltip, f"kehillah_study_option_g{g}_{w}_read") for g in (1, 2) )
            for word in ("favoured", "kehillah_reading_name_", "CHANCE_FRONTIER", "_held_label"):
                self.assertNotIn(word, text, w)

    def test_penalty_looks_at_the_faith_and_pioneers_at_the_rite(self):
        self.assertNotRegex(self.chances, r"_target > kehillah_reading_\w+_frontier ")
        step = body(read("common/scripted_effects/kehillah_reading_depth_effects.txt"), "kehillah_depth_step_effect")
        self.assertIn("scope:kehillah_depth_new > rite.var:kehillah_record_$W$_$M$", step)
        self.assertIn("name = kehillah_ffront_$W$_$SLOT$ value = scope:kehillah_depth_new", step)

    def test_step_and_penalty_name_the_same_slot(self):
        effects = read("common/scripted_effects/kehillah_mastery_methods_generated_effects.txt")
        steps = {(w, m): s for w, m, s in re.findall(r"kehillah_depth_step_effect = \{ W = (\w+) M = (\w+) ID = \d+ SLOT = (\d)", effects)}
        faith = {(w, m): s for w, m, w2, s in re.findall(r"kehillah_reading_(work_\w+)_([a-z]+)_target > kehillah_lib_reading_faith_(\w+)_(\d)", self.chances)}
        taken = {(w, m): s for w, m, s in re.findall(r"has_variable = kehillah_frontier_(work_\w+)_([a-z]+) var:\S+ > scope:kehillah_ff_faith\.var:kehillah_ffront_\w+_(\d) ", effects)}
        self.assertTrue(faith)
        for part, slot in faith.items():
            self.assertEqual(steps[part], slot, part)
            self.assertEqual(taken[part], slot, part)

    def test_seeding_follows_the_last_rite(self):
        synod = read("common/on_action/kehillah_synod_on_actions.txt")
        self.assertLess(synod.index("kehillah_seed_minhag_ashkenaz_effect = yes"), synod.index("kehillah_study_seed_at_start_effect = yes"))


if __name__ == "__main__":
    unittest.main()
