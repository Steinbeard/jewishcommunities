"""Egalitarian succession, restricted by the rite's gender doctrine (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

TRIG = 'common/scripted_triggers/kehillah_scripted_triggers.txt'


class EgalitarianLeadership(unittest.TestCase):
    def test_trigger_reads_vanilla_gender_law_and_the_rite(self):
        gate = block(source(TRIG), 'kehillah_leadership_gender_eligible_for_trigger')
        self.assertIn('kehillah_leadership_gender_eligible_trigger = yes', gate)
        self.assertIn('kehillah_rite_allows_egalitarian_leadership_trigger = yes', gate)
        self.assertIn('kehillah_holder_has_egalitarian_gender_law_trigger = yes', gate)
        self.assertNotIn('kehillah_egalitarian_leadership }', gate)
        law = block(source(TRIG), 'kehillah_holder_has_egalitarian_gender_law_trigger')
        for key in ('equal_law', 'female_preference_law', 'female_only_law'):
            self.assertIn('has_realm_law = ' + key, law)
        self.assertNotIn('= male_preference_law', law)
        rite = block(source(TRIG), 'kehillah_rite_allows_egalitarian_leadership_trigger')
        self.assertIn('doctrine_gender_equal', rite)
        self.assertIn('doctrine_gender_female_dominated', rite)

    def test_leader_choosers_read_the_seat(self):
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:title }',
                      source('common/succession_appointment/kehillah_leadership.txt'))
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:title }',
                      source('common/script_values/kehillah_candidacy_values.txt'))
        self.assertIn('kehillah_leadership_gender_eligible_for_trigger = { SEAT = scope:actor.primary_title }',
                      source('common/character_interactions/kehillah_character_interactions.txt'))

    def test_folded_into_vanilla(self):
        # 2026-12-16 (Daniel): no second law beside vanilla's gender law.
        from pathlib import Path
        root = Path(__file__).resolve().parent.parent
        for rel in ('common/laws/kehillah_leadership_gender_laws.txt',
                    'common/law_groups/kehillah_leadership_gender_law_groups.txt',
                    'common/decisions/kehillah_egalitarian_leadership_decisions.txt'):
            self.assertFalse((root / rel).exists(), rel)


if __name__ == '__main__':
    unittest.main()
