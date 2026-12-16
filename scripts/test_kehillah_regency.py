"""The regency (2026-12-15, docs/spec/2026-12-15-learning-journeys.md 13.6, 14.8):
vanilla's temporary regency for a Kehillah leader who travels or is imprisoned,
ended once he is home and free. Static checks only; the live check is in
docs/testing.
"""
import unittest
from test_kehillah_tenet_polish import source, block


class Regency(unittest.TestCase):
    def test_hooks_start_on_travel_and_prison_and_end_after_travel_and_release(self):
        text = source('common/on_action/kehillah_regency_on_actions.txt')
        for hook, child in [
            ('on_travel_plan_start', 'kehillah_regency_on_travel_start'),
            ('on_travel_plan_complete', 'kehillah_regency_on_travel_end'),
            ('on_travel_plan_abort', 'kehillah_regency_on_travel_end'),
            ('on_imprison', 'kehillah_regency_on_imprison'),
            ('on_release_from_prison', 'kehillah_regency_on_release'),
        ]:
            self.assertIn(child, block(text, hook))
        self.assertIn('kehillah_regency_start_effect = yes', block(text, 'kehillah_regency_on_travel_start'))
        self.assertIn('kehillah_regency_start_effect = yes', block(text, 'kehillah_regency_on_imprison'))
        self.assertIn('kehillah_regency.0001', block(text, 'kehillah_regency_on_release'))

    def test_vanilla_regency_type_and_vanilla_files_untouched(self):
        effects = source('common/scripted_effects/kehillah_regency_effects.txt')
        self.assertIn('try_start_diarchy = temporary_regency', block(effects, 'kehillah_regency_start_effect'))
        end = block(effects, 'kehillah_regency_end_if_home_effect')
        for need in ('has_diarchy_type = temporary_regency', 'is_imprisoned = no', 'is_travelling = no', 'end_diarchy = yes'):
            self.assertIn(need, end)
        trigger = block(source('common/scripted_triggers/kehillah_regency_triggers.txt'), 'kehillah_regency_may_start_trigger')
        self.assertIn('government_has_flag = government_is_kehillah', trigger)
        self.assertIn('has_active_diarchy = no', trigger)


if __name__ == '__main__':
    unittest.main()
