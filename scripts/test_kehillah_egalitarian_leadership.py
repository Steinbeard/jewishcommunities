"""Egalitarian succession, restricted by the rite's gender doctrine (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

TRIG = 'common/scripted_triggers/kehillah_scripted_triggers.txt'
DEC = 'common/decisions/kehillah_egalitarian_leadership_decisions.txt'


class EgalitarianLeadership(unittest.TestCase):
    def test_trigger_needs_the_seat_and_the_doctrine(self):
        gate = block(source(TRIG), 'kehillah_leadership_gender_eligible_for_trigger')
        self.assertIn('kehillah_leadership_gender_eligible_trigger = yes', gate)
        self.assertIn('$SEAT$ ?= { has_variable = kehillah_egalitarian_leadership }', gate)
        self.assertIn('kehillah_rite_allows_egalitarian_leadership_trigger = yes', gate)
        rite = block(source(TRIG), 'kehillah_rite_allows_egalitarian_leadership_trigger')
        self.assertIn('doctrine_gender_equal', rite)
        self.assertIn('doctrine_gender_female_dominated', rite)
        self.assertNotIn('male_dominated =', rite)

    def test_leader_choosers_read_the_seat(self):
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:title }',
                      source('common/succession_appointment/kehillah_leadership.txt'))
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:title }',
                      source('common/script_values/kehillah_candidacy_values.txt'))
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:actor.primary_title }',
                      source('common/character_interactions/kehillah_character_interactions.txt'))

    def test_no_new_engine_law(self):
        # section 8 of the implementation doc: mod-defined succession laws crashed the game
        self.assertNotIn('law_group_type', source(DEC))

    def test_decisions_and_loc(self):
        dec = source(DEC)
        self.assertIn('set_variable = kehillah_egalitarian_leadership', dec)
        self.assertIn('remove_variable = kehillah_egalitarian_leadership', dec)
        loc = source('localization/english/kehillah_egalitarian_leadership_l_english.yml')
        for key in ('kehillah_adopt_egalitarian_leadership_decision', 'kehillah_adopt_egalitarian_leadership_decision_desc',
                    'kehillah_adopt_egalitarian_leadership_decision_tooltip', 'kehillah_adopt_egalitarian_leadership_decision_confirm',
                    'kehillah_repeal_egalitarian_leadership_decision', 'kehillah_egalitarian_leadership_doctrine_tt',
                    'kehillah_egalitarian_leadership_cooldown_tt'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
