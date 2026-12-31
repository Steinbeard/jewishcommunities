"""2026-12-30: working through a library (docs/implementation/2026-12-30-work-through-a-library.md)."""
import re
import unittest
from pathlib import Path

import kehillah_study_through as through

ROOT = Path(__file__).resolve().parent.parent


def read(rel):
    return re.sub(r"(?m)#[^\n\"]*$", "", (ROOT / rel).read_text(encoding="utf-8-sig"))


def block(text, name):
    start = text.index(f"\n{name} = {{")
    return text[start:text.index("\n}\n", start) + 3]


EFFECTS = "common/scripted_effects/kehillah_study_through_effects.txt"
EVENTS = "events/kehillah_study_guidance_events.txt"


class WorkThrough(unittest.TestCase):
    def test_picker_is_as_generated_and_uses_the_numbers_the_course_reads(self):
        text = (ROOT / through.OUT).read_text(encoding="utf-8-sig")
        self.assertEqual(text, through.picker())
        picked = dict(re.findall(r"next value = flag:(\w+) \} set_variable = \{ name = kehillah_study_through_next_id value = (\d+)", text))
        sync = block(read("common/scripted_effects/kehillah_library_study_generated_effects.txt"), "kehillah_study_sync_current_work_effect")
        known = {w: n for n, w in re.findall(r"work_id \?= (\d+) \}\s+set_variable = \{ name = kehillah_study_current_work value = flag:(\w+)", sync)}
        self.assertEqual(picked, known)
        self.assertGreater(len(picked), 100)

    def test_a_book_the_rite_bans_or_distrusts_is_never_picked(self):
        self.assertIn("name = kehillah_study_through_best value = 3 }", block(read(EFFECTS), "kehillah_study_through_pick_effect"))
        text = through.picker()
        picks = text.count("name = kehillah_study_through_next value")
        self.assertEqual(len(re.findall(r"> var:kehillah_study_through_best kehillah_sefer_work_heterodox_\S+_trigger = no \}", text)), picks)
        # Where reading one begins to cost Piety.
        costs = re.findall(r"kehillah_lib_standing_\$KEY\$ <= (\d)", read("common/scripted_effects/kehillah_sefer_effects.txt"))
        self.assertEqual(max(costs), "3")

    def test_the_next_book_starts_after_the_scheme_is_reset(self):
        phase = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt").split("on_phase_completed = {", 1)[1].split("on_start = {", 1)[0]
        order = [phase.index(s) for s in ("kehillah_study_torah_resolve_current_work_effect = yes", "kehillah_study_through_check_effect = yes",
                                          "trigger_event = kehillah_study_torah.0001", "reset_scheme_progress = yes",
                                          "trigger_event = kehillah_study_guidance.0010")]
        self.assertEqual(order, sorted(order))

    def test_a_failed_book_is_tried_once_more(self):
        check = block(read(EFFECTS), "kehillah_study_through_check_effect")
        self.assertLess(check.index("kehillah_study_through_again_effect = yes"), check.index("else = { kehillah_study_through_pick_effect = yes }"))
        again = block(read("common/scripted_triggers/kehillah_study_through_triggers.txt"), "kehillah_study_through_again_trigger")
        self.assertIn("NOT = { is_target_in_variable_list = { name = kehillah_study_through_tried", again)
        self.assertIn("name = kehillah_study_through_tried", block(read(EFFECTS), "kehillah_study_through_again_effect"))
        self.assertIn("clear_variable_list = kehillah_study_through_tried", block(read(EFFECTS), "kehillah_study_through_end_effect"))

    def test_a_decision_still_opens_its_window(self):
        quiet = block(read("common/scripted_triggers/kehillah_study_through_triggers.txt"), "kehillah_study_through_quiet_trigger")
        for need in ("kehillah_study_reading_offered_trigger = no", "NOT = { has_variable = kehillah_study_forbidden_result }",
                     "NOT = { var:kehillah_study_finished_kind ?= 2 }", "has_variable = kehillah_study_through_next"):
            self.assertIn(need, quiet)
        follow = block(read("common/scripted_effects/kehillah_study_result_effects.txt"), "kehillah_study_result_follow_effect")
        order = [follow.index("trigger_event = " + e) for e in ("kehillah_reading_read.0002", "kehillah_reading_read.0003",
                                                               "kehillah_learn_torah_journey.0031", "kehillah_study_guidance.0011",
                                                               "kehillah_study_guidance.0001")]
        self.assertEqual(order, sorted(order))
        last = block(read(EVENTS), "kehillah_study_guidance.0011")
        self.assertLess(last.index("kehillah_study_through_finish_effect"), last.index("trigger_event = kehillah_study_guidance.0001"))

    def test_it_ends_with_the_course(self):
        self.assertIn("kehillah_study_through_drop_effect = yes",
                      block(read("common/scripted_effects/kehillah_study_result_effects.txt"), "kehillah_study_close_result_course_effect"))
        start = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt").split("on_start = {", 1)[1].split("on_monthly", 1)[0]
        self.assertIn("kehillah_study_through_drop_effect = yes", start)
        # A visit keeps the reading at home for the return.
        self.assertIn("NOT = { has_variable = kehillah_visit_home_work_id }", block(read(EFFECTS), "kehillah_study_through_drop_effect"))

    def test_every_text_exists(self):
        loc = "".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("kehillah_*.yml"))
        used = set(re.findall(r"= (kehillah_study_(?:through_\w+_(?:t|d|tt|desc)|through_option|choose_own_books_effect_tt))\b",
                              read(EFFECTS) + read(EVENTS) + read("common/decisions/kehillah_study_through_decisions.txt")))
        used |= {"kehillah_study_choose_own_books_decision" + s for s in ("", "_desc", "_tooltip", "_confirm")}
        self.assertGreater(len(used), 12)
        for key in used:
            self.assertEqual(loc.count(f"\n {key}:0 \""), 1, key)
        for scope in ("kehillah_through_read", "kehillah_through_next"):
            for kind in ("book", "work"):
                self.assertIn(f"\n kehillah_{kind}_in_{scope}:0 ", loc)


if __name__ == "__main__":
    unittest.main()
