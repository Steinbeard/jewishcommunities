"""Egalitarian succession, restricted by the rite's gender doctrine (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

TRIG = 'common/scripted_triggers/kehillah_scripted_triggers.txt'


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

    def test_a_law_locked_by_doctrine(self):
        group = source('common/law_groups/kehillah_leadership_gender_law_groups.txt')
        self.assertIn('default = kehillah_leadership_men_law', group)
        laws = source('common/laws/kehillah_leadership_gender_laws.txt')
        egal = block(laws, 'kehillah_leadership_egalitarian_law')
        self.assertIn('law_group_type = kehillah_leadership_gender', egal)
        # passed and kept only under an allowing doctrine
        self.assertEqual(egal.count('kehillah_rite_allows_egalitarian_leadership_trigger = yes'), 3)
        self.assertIn('set_variable = kehillah_egalitarian_leadership', egal)
        self.assertIn('remove_variable = kehillah_egalitarian_leadership', block(laws, 'kehillah_leadership_men_law'))

    def test_no_decision_left(self):
        from pathlib import Path
        root = Path(__file__).resolve().parent.parent
        self.assertFalse((root / 'common/decisions/kehillah_egalitarian_leadership_decisions.txt').exists())

    def test_trigger_honours_a_reverted_law(self):
        gate = block(source(TRIG), 'kehillah_leadership_gender_eligible_for_trigger')
        self.assertIn('has_realm_law = kehillah_leadership_men_law', gate)

    def test_loc(self):
        loc = source('localization/english/kehillah_egalitarian_leadership_l_english.yml')
        for key in ('kehillah_leadership_gender', 'kehillah_leadership_men_law', 'kehillah_leadership_men_law_effects',
                    'kehillah_leadership_egalitarian_law', 'kehillah_leadership_egalitarian_law_effects',
                    'kehillah_egalitarian_leadership_doctrine_tt', 'kehillah_leadership_law_cooldown_tt'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
