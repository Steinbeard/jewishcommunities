"""One Yeshiva Visit with two purposes (2026-12-16, Daniel: "merge the two yeshiva journeys")."""
import unittest
from pathlib import Path
from test_kehillah_tenet_polish import source, block

ACT = 'common/activities/activity_types/kehillah_learn_torah_journey.txt'
ROOT = Path(__file__).resolve().parent.parent


class OneVisit(unittest.TestCase):
    def test_the_old_term_activity_is_gone(self):
        self.assertFalse((ROOT / 'common/activities/activity_types/kehillah_yeshiva_study.txt').exists())
        for path in ('common', 'events', 'gui'):
            for f in (ROOT / path).rglob('*.*'):
                if f.suffix in ('.txt', '.gui'):
                    text = f.read_text(encoding='utf-8-sig', errors='ignore')
                    lines = [l for l in text.splitlines() if 'activity_kehillah_yeshiva_study' in l and not l.strip().startswith('#')]
                    self.assertEqual(lines, [], str(f))

    def test_purpose_picks_the_destinations(self):
        act = source(ACT)
        self.assertIn('special_option_category = special_type', act)
        self.assertIn('kehillah_visit_term = {', act)
        self.assertIn('kehillah_visit_book = {', act)
        self.assertIn('scope:special_option ?= flag:kehillah_visit_term', act)
        self.assertIn('kehillah_visit_term_location_trigger = yes', act)
        self.assertIn('kehillah_visit_book_location_trigger = yes', act)
        self.assertNotIn('cooldown = {', act)
        self.assertIn('kehillah_book_visit_cooldown', act)

    def test_option_art_exists(self):
        for name in ('kehillah_visit_term', 'kehillah_visit_book', 'kehillah_visit_master'):
            self.assertTrue((ROOT / 'gfx/interface/illustrations/activity_types' / (name + '.dds')).exists())
            self.assertTrue((ROOT / 'gfx/interface/icons/activity_types' / (name + '_icon.dds')).exists())

    def test_map_preview_is_specific_to_the_purpose(self):
        description = block(source(ACT), '\tprovince_description')
        for label in ('term', 'knowledge', 'master'):
            self.assertIn('kehillah_visit_pin_' + label, description)
        preview = source('common/scripted_guis/kehillah_yeshiva_visit_preview_gui.txt')
        for label in ('teacher', 'planned_work', 'two_works'):
            self.assertIn('kehillah_visit_pin_' + label, preview)
        self.assertIn('kehillah_visit_select_readings_effect', preview)

    def test_a_teacher_can_make_a_destination_worth_visiting(self):
        triggers = source('common/scripted_triggers/kehillah_library_journey_triggers.txt')
        for key in ('kehillah_visit_book_location_trigger', 'kehillah_visit_book_anywhere_trigger'):
            route = block(triggers, key)
            self.assertIn('kehillah_visit_house_has_new_teacher_trigger', route)
            self.assertIn('kehillah_journey_library_has_unmastered_trigger', route)
        teacher = block(triggers, 'kehillah_visit_new_teacher_trigger')
        self.assertIn('NOT = { has_relation_kehillah_talmid', teacher)
        self.assertIn('NOT = { has_relation_kehillah_rebbe', teacher)
        arrival = block(source('events/kehillah_learn_torah_journey_events.txt'), 'kehillah_learn_torah_journey.0001')
        self.assertIn('kehillah_visit_find_new_teacher_effect = { READER = root }', arrival)
        self.assertIn('STUDENT = root TEACHER = scope:kehillah_visit_arrival_teacher', arrival)

    def test_learning_from_a_master(self):
        act = source(ACT)
        self.assertIn('kehillah_visit_master_location_trigger = yes', act)
        self.assertIn('trigger_event = kehillah_learn_torah_journey.0040', act)
        events = source('events/kehillah_learn_torah_journey_events.txt')
        meeting = block(events, 'kehillah_learn_torah_journey.0041')
        self.assertIn('STUDENT = root TEACHER = scope:kehillah_visit_master_teacher', meeting)
        self.assertIn('kehillah_journey_study_planned_work_effect = yes', meeting)
        lesson = block(source('common/scripted_effects/kehillah_library_journey_effects.txt'), 'kehillah_visit_master_lesson_effect')
        self.assertIn('kehillah_reading_read.0003', lesson)
        leave = block(source('common/scripted_effects/kehillah_study_agent_effects.txt'), 'kehillah_visit_leave_effect')
        self.assertIn('domicile_location = scope:kehillah_visit_leaver.location', leave)
        for var in ('kehillah_visit_master', 'kehillah_visit_master_reading', 'kehillah_visit_master_taught'):
            self.assertIn('remove_variable = ' + var + '\n', leave)

    def test_one_decision_opens_the_planner(self):
        dec = source('common/decisions/kehillah_yeshiva_decisions.txt')
        self.assertNotIn('kehillah_study_at_yeshiva_decision = {', dec)
        self.assertNotIn('kehillah_return_to_yeshiva_decision = {', dec)
        self.assertIn('kehillah_leave_yeshiva_decision = {', dec)
        visit = block(source('common/decisions/kehillah_yeshiva_visit_decisions.txt'), 'kehillah_plan_yeshiva_visit_decision')
        self.assertIn('data = activity_type:activity_kehillah_learn_torah_journey', visit)
        self.assertIn('kehillah_visit_term_possible_trigger = yes', visit)

    def test_loc(self):
        loc = source('localization/english/kehillah_yeshiva_visit_l_english.yml')
        for key in ('kehillah_visit_term', 'kehillah_visit_term_desc', 'kehillah_visit_book', 'kehillah_visit_book_desc',
                    'kehillah_visit_term_eligible_tt'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


class TermAtHome(unittest.TestCase):
    """2026-12-30 (Daniel): a term in his own community lasts, and can be begun again."""

    def test_a_term_at_home_is_not_cut_short(self):
        act = source('common/activities/activity_types/kehillah_learn_torah_journey.txt')
        self.assertNotIn('domicile.domicile_location = scope:activity.activity_location', act)

    def test_a_student_between_terms_may_begin_one(self):
        may = block(source('common/scripted_triggers/kehillah_library_journey_triggers.txt'), 'kehillah_visit_term_possible_trigger')
        self.assertIn('kehillah_yeshiva_on_term_visit_trigger = no', may)
        self.assertNotIn('student_present', may)

    def test_his_own_library_stays_open(self):
        leave = block(source('common/scripted_effects/kehillah_yeshiva_effects.txt'), 'kehillah_yeshiva_leave_benches_effect')
        self.assertIn('NOT = { primary_title ?= var:kehillah_yeshiva_enrolled }', leave)


if __name__ == '__main__':
    unittest.main()
