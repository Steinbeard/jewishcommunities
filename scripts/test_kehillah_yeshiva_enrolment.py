"""Source checks for the 2026-12-03 yeshiva enrolment and semicha rework.

docs/spec/2026-12-03-yeshiva-enrolment-and-semicha.md
"""
import unittest
from test_kehillah_tenet_polish import source, block, parse, child


class YeshivaEnrolment(unittest.TestCase):
    def test_auto_enrolment_is_bachurim_only(self):
        trig = block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_auto_enrol_trigger')
        for needle in ('kehillah_yeshiva_enrollable_trigger = yes', 'is_married = no',
                       'age <= kehillah_yeshiva_auto_enrol_max_age', 'has_any_court_position = no',
                       'is_councillor = no', 'kehillah_yeshiva_kept_home'):
            self.assertIn(needle, trig)
        tick = block(source('common/scripted_effects/kehillah_yeshiva_effects.txt'), 'kehillah_yeshiva_tick_effect')
        self.assertIn('kehillah_yeshiva_auto_enrol_trigger = yes', tick)
        self.assertNotIn('kehillah_yeshiva_enrollable_trigger = yes', tick)

    def test_semicha_needs_learning_and_depth_and_lamdan_path(self):
        grad = block(source('common/scripted_effects/kehillah_yeshiva_effects.txt'), 'kehillah_yeshiva_graduation_effect')
        self.assertIn('kehillah_yeshiva_semicha_ready_trigger = yes', grad)
        self.assertIn('kehillah_yeshiva_max_quarters', grad)
        self.assertIn('kehillah_yeshiva_lamdan_effect = yes', grad)
        ready = block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_semicha_ready_trigger')
        self.assertIn('kehillah_yeshiva_semicha_learning', ready)
        self.assertIn('kehillah_yeshiva_semicha_depth_trigger = yes', ready)

    def test_local_students_stay_householders(self):
        trig = block(source('common/scripted_triggers/kehillah_household_triggers.txt'), 'kehillah_householder_trigger')
        self.assertNotIn('has_variable = kehillah_yeshiva_enrolled', trig)
        self.assertIn('kehillah_visiting_student', trig)

    def test_interactions_and_loc_exist(self):
        text = source('common/character_interactions/kehillah_yeshiva_interactions.txt')
        loc = source('localization/english/kehillah_yeshiva_enrolment_l_english.yml')
        for key in ('kehillah_send_to_yeshiva_interaction', 'kehillah_keep_home_from_yeshiva_interaction'):
            self.assertIn(key + ' = {', text)
            self.assertIn(' ' + key + ':0 ', loc)
            self.assertIn(' ' + key + '_desc:0 ', loc)
        for key in ('kehillah_yeshiva_lamdan_modifier', 'kehillah_yeshiva_msg_lamdanim_t',
                    'kehillah_yeshiva_msg_lamdanim_d', 'kehillah_yeshiva_msg_lamdan_one_d',
                    'kehillah_send_to_yeshiva_post_tt', 'kehillah_send_to_yeshiva_dormant_tt'):
            self.assertIn(' ' + key + ':0 ', loc)


if __name__ == '__main__':
    unittest.main()
