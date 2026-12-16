"""Book visits (2026-12-16, docs/spec/2026-12-15-learning-journeys.md 1,
section 4, 14.7, 14.9 item 4). Static checks; the live check is in
docs/implementation/2026-12-15-learning-journeys-overnight.md.
"""
import re
import unittest
from test_kehillah_tenet_polish import source, block

ACTIVITY = 'common/activities/activity_types/kehillah_learn_torah_journey.txt'
EVENTS = 'events/kehillah_learn_torah_journey_events.txt'
EFFECTS = 'common/scripted_effects/kehillah_library_journey_effects.txt'
TRIGGERS = 'common/scripted_triggers/kehillah_library_journey_triggers.txt'
LOC = 'localization/english/kehillah_yeshiva_visit_l_english.yml'


class OpenToEveryJew(unittest.TestCase):
    def test_visitor_trigger_is_any_adult_jew(self):
        visitor = block(source(TRIGGERS), 'kehillah_journey_visitor_trigger')
        self.assertIn('is_adult = yes', visitor)
        self.assertIn('faith.religion = religion:judaism_religion', visitor)
        self.assertNotIn('government', visitor)

    def test_no_kehillah_gate_left(self):
        for path in (ACTIVITY, 'common/decisions/kehillah_yeshiva_visit_decisions.txt', TRIGGERS):
            text = re.sub(r'#.*', '', source(path))
            self.assertNotIn('government_has_flag = government_is_kehillah', text, path)
        activity = source(ACTIVITY)
        start = activity.index('\tis_shown = {')
        self.assertIn('kehillah_journey_visitor_trigger = yes', activity[start:start + 200])
        self.assertIn('kehillah_journey_visitor_trigger = yes', block(source(TRIGGERS), 'kehillah_journey_can_plan_trigger'))
        arrival = block(source(EVENTS), 'kehillah_learn_torah_journey.0001')
        self.assertNotIn('government_is_kehillah', re.sub(r'#.*', '', arrival))


class CopyIsOccasional(unittest.TestCase):
    def test_copy_offer_is_a_chance_and_uses_own_library(self):
        effects = source(EFFECTS)
        offer = block(effects, 'kehillah_journey_copy_offer_effect')
        for need in ('kehillah_library_refresh_acquisition_candidates_effect = yes',
                     'kehillah_lib_acquisition_free_trigger = yes',
                     'kehillah_library_acquisition_candidates',
                     'kehillah_journey_copy_offer_chance',
                     'kehillah_journey_no_copy_offer_chance',
                     'trigger_event = kehillah_learn_torah_journey.0006'):
            self.assertIn(need, offer)
        finish = block(effects, 'kehillah_journey_finish_study_effect')
        self.assertIn('kehillah_journey_copy_offer_effect = yes', finish)
        self.assertIn('kehillah_journey_maskil_check_effect = yes', finish)
        self.assertNotIn('kehillah_journey_carry_copy_effect = {', effects)
        self.assertNotIn('kehillah_journey_can_carry_copy_trigger = {', source(TRIGGERS))

    def test_copy_event_starts_the_sofer_at_a_discount(self):
        # 2026-12-16 (Daniel): the sofer starts at once, not Acquire Books' route choice.
        event = block(source(EVENTS), 'kehillah_learn_torah_journey.0006')
        self.assertNotIn('kehillah_library.0005', event)
        self.assertEqual(event.count('kehillah_journey_start_sofer_copy_effect'), 2)
        self.assertEqual(event.count('kehillah_communal_funds_value >= kehillah_journey_copy_price_value'), 2)
        self.assertNotIn('kehillah_journey_carry_copy_effect', event)
        start = block(source(EFFECTS), 'kehillah_journey_start_sofer_copy_effect')
        for need in ('AMOUNT = kehillah_journey_copy_price_value', 'kehillah_library_commission_work',
                     'trigger_event = { id = kehillah_library.0003 days = kehillah_library_scriptorium_copy_days }',
                     'trigger_event = { id = kehillah_library.0003 days = kehillah_library_local_copy_days }'):
            self.assertIn(need, start)
        values = source('common/script_values/kehillah_library_values.txt')
        price = block(values, 'kehillah_journey_copy_price_value')
        self.assertIn('kehillah_sefer_price_minor_value', price)
        discount = float(re.search(r'kehillah_journey_copy_discount = ([\d.]+)', values).group(1))
        self.assertLess(discount, 1)
        offer = block(source(EFFECTS), 'kehillah_journey_copy_offer_effect')
        self.assertIn('kehillah_journey_has_copyist_trigger = yes', offer)

    def test_retired_values_are_gone(self):
        values = source('common/script_values/kehillah_library_values.txt')
        for gone in ('kehillah_journey_self_copy_days', 'kehillah_journey_hired_copy_days'):
            self.assertNotIn(gone + ' =', values)
        self.assertNotIn('kehillah_journey_self_copy', source(EVENTS))


class Maskil(unittest.TestCase):
    def test_karaite_teacher_names_a_maskil(self):
        check = block(source(EFFECTS), 'kehillah_journey_maskil_check_effect')
        for need in ('kehillah_is_karaite_character_trigger = yes', 'kehillah_maskil_min_visits',
                     'kehillah_ordination_learning_floor_value', 'trigger_event = kehillah_learn_torah_journey.0020'):
            self.assertIn(need, check)
        event = block(source(EVENTS), 'kehillah_learn_torah_journey.0020')
        self.assertIn('add_trait = lifestyle_scholar', event)
        self.assertNotIn('kehillah_rabbi_trait', event)


class Loc(unittest.TestCase):
    def test_every_key_has_loc(self):
        loc = source(LOC)
        for key in ('kehillah_learn_torah_journey.0006.t', 'kehillah_learn_torah_journey.0006.desc',
                    'kehillah_learn_torah_journey.0006.desc.fallback', 'kehillah_learn_torah_journey.0006.a',
                    'kehillah_learn_torah_journey.0006.b', 'kehillah_learn_torah_journey.0006.c',
                    'kehillah_learn_torah_journey.0006.copy_tt', 'kehillah_learn_torah_journey.0020.t',
                    'kehillah_learn_torah_journey.0020.desc', 'kehillah_learn_torah_journey.0020.a'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)
        self.assertNotIn('needs_sofer_tt', loc)


class TempleHoldings(unittest.TestCase):
    """Daniel, 2026-12-16: temple holdings that are advanced enough."""

    def test_landed_library_needs_a_house_of_study(self):
        landed = block(source(TRIGGERS), 'kehillah_journey_landed_library_trigger')
        for need in ('has_building_or_higher = kehillah_temple_beit_midrash_02', 'religion:judaism_religion',
                     'kehillah_library_sealed'):
            self.assertIn(need, landed)
        unmastered = block(source(TRIGGERS), 'kehillah_journey_library_has_unmastered_trigger')
        # 2026-12-16: every work the library holds, not the 23 legacy works.
        self.assertIn('variable = kehillah_library_works', unmastered)
        self.assertNotIn('flag:work_', unmastered)

    def test_planner_start_arrival_and_score_reach_it(self):
        # 2026-12-16: the merged activity reads its book destinations and score
        # from kehillah_visit_book_location_trigger and kehillah_visit_province_score_value.
        location = block(source('common/scripted_triggers/kehillah_library_journey_triggers.txt'), 'kehillah_visit_book_location_trigger')
        self.assertEqual(location.count('kehillah_journey_landed_library_trigger = yes'), 2)
        self.assertIn('kehillah_visit_book_location_trigger = yes', source(ACTIVITY))
        self.assertIn('add = kehillah_journey_landed_library_score_value', block(source('common/script_values/kehillah_script_values.txt'), 'kehillah_visit_province_score_value'))
        arrival = block(source(EVENTS), 'kehillah_learn_torah_journey.0001')
        self.assertIn('variable = kehillah_libraries', arrival)
        self.assertIn('title_province = root.location', arrival)


if __name__ == '__main__':
    unittest.main()
