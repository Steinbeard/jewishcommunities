"""Disciples, the student cap and AI students as guests (2026-12-16,
docs/spec/2026-12-15-learning-journeys.md 6.3, 12.6, 13.5; 14.9 item 5).
Static checks; the live check is in
docs/implementation/2026-12-15-learning-journeys-overnight.md.
"""
import re
import unittest
from test_kehillah_tenet_polish import source, block

RELATIONS = 'common/scripted_relations/kehillah_yeshiva_relations.txt'
STUDENTS = 'common/scripted_effects/kehillah_yeshiva_student_effects.txt'
YESHIVA = 'common/scripted_effects/kehillah_yeshiva_effects.txt'
TRIGGERS = 'common/scripted_triggers/kehillah_yeshiva_triggers.txt'
VALUES = 'common/script_values/kehillah_yeshiva_values.txt'


class DiscipleRelation(unittest.TestCase):
    def test_teacher_side_shows_and_student_side_is_hidden(self):
        relations = source(RELATIONS)
        disciple = block(relations, 'kehillah_disciple')
        teacher = block(relations, 'kehillah_disciple_teacher')
        self.assertIn('corresponding = kehillah_disciple_teacher', disciple)
        self.assertNotIn('hidden', disciple)
        self.assertIn('hidden = yes', teacher)

    def test_loc_names_the_concept(self):
        loc = source('localization/english/kehillah_yeshiva_l_english.yml')
        for key in ('relation_kehillah_disciple', 'kehillah_disciple', 'kehillah_disciple_desc', 'kehillah_disciple_teacher',
                    'kehillah_relation_reason_disciple', 'kehillah_yeshiva.0340.t', 'kehillah_yeshiva.0340.desc',
                    'kehillah_yeshiva.0340.a', 'kehillah_yeshiva.0340.a.tt', 'kehillah_yeshiva.0340.b', 'kehillah_yeshiva.0340.b.tt'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)
        self.assertIn('talmid muvhak', loc)

    def test_tick_names_one_disciple_up_to_the_cap(self):
        tick = block(source(YESHIVA), 'kehillah_yeshiva_tick_effect')
        self.assertIn('kehillah_yeshiva_name_disciple_effect = yes', tick)
        name = block(source(STUDENTS), 'kehillah_yeshiva_name_disciple_effect')
        for need in ('count >= kehillah_disciple_cap', 'kehillah_yeshiva_disciple_candidate_trigger = yes',
                     'trigger_event = kehillah_yeshiva.0340', 'set_relation_kehillah_disciple'):
            self.assertIn(need, name)
        candidate = block(source(TRIGGERS), 'kehillah_yeshiva_disciple_candidate_trigger')
        for need in ('kehillah_disciple_min_quarters', 'kehillah_disciple_teacher', 'kehillah_disciple_passed'):
            self.assertIn(need, candidate)

    def test_passed_over_is_remembered(self):
        event = block(source('events/kehillah_yeshiva_events.txt'), 'kehillah_yeshiva.0340')
        self.assertIn('flag = kehillah_disciple_passed', event)
        self.assertIn('years = kehillah_disciple_passed_years', event)


class StudentCap(unittest.TestCase):
    def test_cap_grows_with_tier_and_greatness(self):
        values = source(VALUES)
        cap = block(values, 'kehillah_yeshiva_student_cap_value')
        for need in ('kehillah_yeshiva_student_cap_metivta', 'kehillah_yeshiva_student_cap_academy',
                     'kehillah_yeshiva_student_cap_yeshiva', 'kehillah_var_greatness',
                     'kehillah_yeshiva_student_cap_greatness_per'):
            self.assertIn(need, cap)
        metivta = int(re.search(r'kehillah_yeshiva_student_cap_metivta = (\d+)', values).group(1))
        per = int(re.search(r'kehillah_yeshiva_student_cap_greatness_per = (\d+)', values).group(1))
        self.assertGreaterEqual(metivta + 700 // per, 30)  # "dozens at a Metivta" of a Far-Famed community

    def test_arrivals_wait_for_a_place(self):
        tick = block(source(YESHIVA), 'kehillah_yeshiva_tick_effect')
        self.assertIn('kehillah_yeshiva_has_student_place_trigger = yes', tick)


class GuestStudents(unittest.TestCase):
    def test_a_real_bachur_comes_from_the_catchment(self):
        travel = block(source(STUDENTS), 'kehillah_yeshiva_travelling_student_effect')
        for need in ('variable = kehillah_registered_communities', 'is_ai = yes', 'kehillah_has_yeshiva_trigger = no',
                     'kehillah_title_in_yeshiva_reach_trigger', 'add_visiting_courtier = scope:kehillah_new_student',
                     'kehillah_student_home', 'kehillah_yeshiva_generated_student_effect = yes'):
            self.assertIn(need, travel)

    def test_generated_student_is_a_guest(self):
        generated = block(source(YESHIVA), 'kehillah_yeshiva_generated_student_effect')
        self.assertIn('add_visiting_courtier = scope:kehillah_new_student', generated)
        self.assertNotIn('add_courtier = scope:kehillah_new_student', generated)

    def test_graduates_and_lamdanim_go_home(self):
        effects = source(YESHIVA)
        self.assertIn('kehillah_yeshiva_send_student_home_effect = yes', block(effects, 'kehillah_yeshiva_graduate_effect'))
        self.assertIn('kehillah_yeshiva_send_student_home_effect = yes', block(effects, 'kehillah_yeshiva_lamdan_effect'))
        home = block(source(STUDENTS), 'kehillah_yeshiva_send_student_home_effect')
        self.assertIn('is_foreign_court_or_pool_guest = yes', home)
        self.assertIn('var:kehillah_student_home.holder', home)


if __name__ == '__main__':
    unittest.main()
