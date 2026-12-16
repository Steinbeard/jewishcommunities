"""Women students and rabbis by the rite's clerical-gender doctrine (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

ORD = 'common/scripted_triggers/kehillah_ordination_triggers.txt'


class ClericalGender(unittest.TestCase):
    def test_trigger_reads_the_rite(self):
        gate = block(source(ORD), 'kehillah_clerical_gender_eligible_trigger')
        self.assertIn('rite_has_allowed_gender_for_clergy = scope:kehillah_clergy_gender_test', gate)
        self.assertIn('global_var:kehillah_egalitarian_succession', gate)

    def test_rabbi_gates_use_it(self):
        self.assertIn('kehillah_clerical_gender_eligible_trigger = yes',
                      block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_enrollable_trigger'))
        self.assertNotIn('is_male = yes',
                         block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_enrollable_trigger'))
        for name in ('kehillah_rabbi_ordination_candidate_trigger', 'kehillah_rabbi_ordination_foundation_candidate_trigger',
                     'kehillah_rabbinic_guardian_trigger'):
            self.assertIn('kehillah_clerical_gender_eligible_trigger = yes', block(source(ORD), name), name)
        benches = source('common/scripted_triggers/kehillah_bet_din_benches_triggers.txt')
        for name in ('kehillah_bet_din_lay_judge_capable_trigger', 'kehillah_bet_din_can_seek_semicha_trigger'):
            self.assertIn('kehillah_clerical_gender_eligible_trigger = yes', block(benches, name), name)
        self.assertIn('kehillah_clerical_gender_eligible_trigger = yes',
                      block(source('events/kehillah_bet_din_semicha_events.txt'), 'kehillah_bet_din_semicha.0001'))

    def test_succession_keeps_its_own_rule(self):
        succession = source('common/succession_appointment/kehillah_leadership.txt')
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger', succession)
        self.assertNotIn('kehillah_clerical_gender_eligible_trigger', succession)

    def test_generated_students_follow_the_rite(self):
        self.assertIn('gender_female_chance = kehillah_yeshiva_student_female_chance_value',
                      source('common/scripted_effects/kehillah_yeshiva_effects.txt'))

    def test_no_fixed_pronouns_left_in_enrolment_loc(self):
        loc = source('localization/english/kehillah_yeshiva_enrolment_l_english.yml')
        for phrase in (' he has ', 'Relieve him', 'Keep Him Home', ' his years'):
            self.assertNotIn(phrase, loc)


if __name__ == '__main__':
    unittest.main()
