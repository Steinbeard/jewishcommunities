"""What a Disciple does (2026-12-16, Daniel; learning journeys 6.3, 12.6):
milestones, notices for other students, and the school carried on."""
import unittest
from test_kehillah_tenet_polish import source, block

EFFECTS = 'common/scripted_effects/kehillah_disciple_effects.txt'
ON_ACTIONS = 'common/on_action/kehillah_disciple_on_actions.txt'


class Milestones(unittest.TestCase):
    def test_semicha_reaches_the_teacher(self):
        grant = block(source('common/scripted_effects/kehillah_ordination_effects.txt'), 'kehillah_grant_semicha_effect')
        self.assertIn('EVENT = kehillah_yeshiva.0341', grant)

    def test_disciple_gets_an_event_others_a_notice(self):
        news = block(source(EFFECTS), 'kehillah_disciple_milestone_news_effect')
        self.assertIn('has_relation_kehillah_disciple = scope:kehillah_milestone_student', news)
        self.assertIn('trigger_event = $EVENT$', news)
        self.assertIn('type = msg_kehillah_yeshiva_milestone', news)  # the yeshiva news filter

    def test_leading_a_community(self):
        on_actions = source(ON_ACTIONS)
        gain = block(on_actions, 'kehillah_disciple_on_title_gain')
        self.assertIn('is_kehillah_title_trigger = yes', gain)
        self.assertIn('EVENT = kehillah_yeshiva.0342', gain)


class SchoolCarriedOn(unittest.TestCase):
    def test_most_learned_able_disciple_takes_the_orphans(self):
        carry = block(source(EFFECTS), 'kehillah_disciple_carry_school_effect')
        self.assertIn('type = kehillah_disciple', carry)
        self.assertIn('order_by = learning', carry)
        self.assertIn('kehillah_disciple_can_carry_school_trigger = yes', carry)
        self.assertIn('REASON = kehillah_relation_reason_school_heir', carry)
        self.assertIn('NOT = { this = scope:kehillah_school_teacher_dead }', carry)  # only those with no other teacher
        self.assertIn('trigger_event = kehillah_yeshiva.0343', carry)

    def test_runs_on_death(self):
        self.assertIn('kehillah_disciple_carry_school_effect = yes', block(source(ON_ACTIONS), 'kehillah_disciple_on_death'))

    def test_loc(self):
        loc = source('localization/english/kehillah_yeshiva_l_english.yml')
        for key in ('kehillah_relation_reason_school_heir', 'kehillah_yeshiva.0341.t', 'kehillah_yeshiva.0341.desc',
                    'kehillah_yeshiva.0341.desc_place', 'kehillah_yeshiva.0342.t', 'kehillah_yeshiva.0343.t',
                    'kehillah_yeshiva.0343.a.tt', 'kehillah_student_ordained_msg_t', 'kehillah_student_leads_msg_d',
                    'kehillah_school_heir_msg_d'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
