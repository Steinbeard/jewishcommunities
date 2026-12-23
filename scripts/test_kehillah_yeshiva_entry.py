"""2026-12-16 (Daniel): one Send to a Yeshiva with consent; everyone admitted,
weak students sent home; teachers from visits for players and AI."""
import unittest
from pathlib import Path
from test_kehillah_tenet_polish import source, block

ROOT = Path(__file__).resolve().parent.parent
SEND = 'common/character_interactions/kehillah_yeshiva_interactions.txt'


class YeshivaEntry(unittest.TestCase):
    def test_one_send_interaction_with_consent(self):
        self.assertFalse((ROOT / 'common/character_interactions/kehillah_yeshiva_abroad_interactions.txt').exists())
        text = source(SEND)
        send = text[text.index('kehillah_send_to_yeshiva_interaction = {'):text.index('kehillah_keep_home_from_yeshiva_interaction = {')]
        for need in ('flag = own_yeshiva', 'flag = yeshiva_abroad', 'flag = insist', 'ai_accept = {',
                     'opinion_target = scope:actor', 'kehillah_sent_to_yeshiva_insisted_opinion',
                     'kehillah_yeshiva_send_effect = yes', 'kehillah_yeshiva_send_abroad_effect = yes'):
            self.assertIn(need, send)
        self.assertNotIn('auto_accept = yes', send)

    def test_everyone_admitted(self):
        trig = block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_enrollable_trigger')
        self.assertNotIn('kehillah_yeshiva_min_learning', trig)

    def test_lamdan_may_return_but_not_on_his_own(self):
        trig = source('common/scripted_triggers/kehillah_yeshiva_triggers.txt')
        gate = 'NOT = { has_variable = kehillah_yeshiva_lamdan }'
        self.assertNotIn(gate, block(trig, 'kehillah_yeshiva_enrollable_trigger'))
        self.assertIn(gate, block(trig, 'kehillah_yeshiva_auto_enrol_trigger'))
        eff = source('common/scripted_effects/kehillah_yeshiva_effects.txt')
        self.assertIn('limit = { has_variable = kehillah_yeshiva_lamdan }', block(eff, 'kehillah_yeshiva_enroll_effect'))
        self.assertIn('remove_character_modifier = kehillah_yeshiva_lamdan_modifier', block(eff, 'kehillah_yeshiva_graduate_effect'))

    def test_weak_terms_send_you_home(self):
        term = source('common/scripted_effects/kehillah_yeshiva_term_effects.txt')
        check = block(term, 'kehillah_yeshiva_term_end_check_effect')
        self.assertLess(check.index('kehillah_yeshiva_judge_term_effect = yes'), check.index('kehillah_yeshiva_player_ready_trigger'))
        self.assertIn('trigger_event = kehillah_yeshiva.0331', check)
        self.assertIn('kehillah_yeshiva_lamdan_effect = yes', block(term, 'kehillah_yeshiva_sent_home_effect'))
        self.assertIn('kehillah_yeshiva_mark_term_start_effect = yes', block(term, 'kehillah_yeshiva_join_term_effect'))
        self.assertIn('kehillah_yeshiva_mark_term_start_effect = yes', block(term, 'kehillah_yeshiva_stay_next_term_effect'))
        ev = source('events/kehillah_yeshiva_events.txt')
        self.assertIn('kehillah_yeshiva.0331 = {', ev)
        self.assertIn('kehillah_yeshiva.0330.desc_warning', ev)

    def test_teachers_from_visits(self):
        eff = block(source('common/scripted_effects/kehillah_study_agent_effects.txt'), 'kehillah_visit_maybe_take_teacher_effect')
        for need in ('chance = kehillah_visit_book_teacher_chance', 'kehillah_study_teacher_eligible_trigger = yes',
                     'kehillah_learn_torah_journey.0033', 'kehillah_depth_bind_teacher_effect'):
            self.assertIn(need, eff)
        self.assertIn('kehillah_visit_maybe_take_teacher_effect', source('common/schemes/scheme_types/kehillah_study_torah_scheme.txt'))
        ev = source('events/kehillah_learn_torah_journey_events.txt')
        e07 = ev[ev.index('kehillah_learn_torah_journey.0007 = {'):ev.index('kehillah_learn_torah_journey.0020 = {')]
        self.assertIn('kehillah_visit_maybe_take_teacher_effect', e07)
        self.assertIn('kehillah_learn_torah_journey.0033 = {', ev)

    def test_loc(self):
        for rel, keys in (
            ('localization/english/kehillah_yeshiva_enrolment_l_english.yml',
             ('kehillah_send_option_own', 'kehillah_send_option_abroad', 'kehillah_send_option_insist',
              'kehillah_send_to_yeshiva_choose_tt', 'kehillah_send_insist_auto_accept', 'kehillah_sent_to_yeshiva_insisted_opinion')),
            ('localization/english/kehillah_yeshiva_l_english.yml',
             ('kehillah_yeshiva.0331.t', 'kehillah_yeshiva.0331.desc', 'kehillah_yeshiva.0330.desc_warning', 'kehillah_relation_reason_visit')),
            ('localization/english/kehillah_visit_study_l_english.yml',
             ('kehillah_learn_torah_journey.0033.t', 'kehillah_learn_torah_journey.0033.a.tt')),
        ):
            loc = source(rel)
            for key in keys:
                self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
