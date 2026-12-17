"""Sending a student to a yeshiva abroad (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

# 2026-12-16: one Send to a Yeshiva now carries the abroad option.
INTERACTION = 'common/character_interactions/kehillah_yeshiva_interactions.txt'
TRIGGERS = 'common/scripted_triggers/kehillah_yeshiva_triggers.txt'
STUDENT = 'common/scripted_effects/kehillah_yeshiva_student_effects.txt'


class SendAbroad(unittest.TestCase):
    def test_any_jewish_player_ruler(self):
        text = source(INTERACTION)
        shown = text[text.index('is_shown = {'):text.index('is_valid_showing_failures_only')]
        self.assertIn('is_rabbinic_authority_jewish_trigger = yes', shown)
        self.assertNotIn('government_is_kehillah', shown)
        self.assertIn('kehillah_yeshiva_can_be_sent_trigger = yes', shown)

    def test_best_yeshiva_in_reach_with_a_place(self):
        seat = block(source(TRIGGERS), 'kehillah_yeshiva_abroad_seat_trigger')
        for need in ('kehillah_yeshiva_runs_terms_trigger = yes', 'kehillah_yeshiva_has_student_place_trigger = yes',
                     'has_variable = kehillah_yeshiva_dormant', 'kehillah_yeshiva_abroad_in_reach_trigger'):
            self.assertIn(need, seat)
        interaction = source(INTERACTION)
        self.assertIn('order_by = kehillah_yeshiva_abroad_score_value', interaction)
        self.assertIn('gold >= kehillah_yeshiva_abroad_cost_value', interaction)

    def test_reach_measured_from_where_the_sender_is(self):
        reach = block(source(TRIGGERS), 'kehillah_yeshiva_abroad_in_reach_trigger')
        self.assertIn('$SENDER$.location', reach)
        self.assertIn('kehillah_yeshiva_reach_respected_sq', reach)

    def test_goes_as_a_guest_and_comes_home(self):
        send = block(source(STUDENT), 'kehillah_yeshiva_send_abroad_effect')
        for need in ('add_visiting_courtier = scope:kehillah_abroad_student', 'name = kehillah_student_home',
                     'name = kehillah_yeshiva_sent_by_family', 'add_character_flag = kehillah_visiting_student',
                     'kehillah_yeshiva_enroll_effect = yes'):
            self.assertIn(need, send)
        home = block(source(STUDENT), 'kehillah_yeshiva_send_student_home_effect')
        self.assertIn('remove_variable = kehillah_yeshiva_sent_by_family', home)

    def test_graduate_is_not_placed_elsewhere(self):
        grad = block(source('common/scripted_effects/kehillah_yeshiva_effects.txt'), 'kehillah_yeshiva_graduate_effect')
        family = grad.index('has_variable = kehillah_yeshiva_sent_by_family')
        self.assertLess(family, grad.index('kehillah_place_alumnus_effect'))

    def test_loc(self):
        loc = source('localization/english/kehillah_yeshiva_enrolment_l_english.yml')
        for key in ('kehillah_send_option_abroad', 'kehillah_send_abroad_faith_tt',
                    'kehillah_send_abroad_effect_tt', 'kehillah_send_abroad_none_tt',
                    'kehillah_send_abroad_home_msg_t', 'kehillah_send_abroad_home_msg_d'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
