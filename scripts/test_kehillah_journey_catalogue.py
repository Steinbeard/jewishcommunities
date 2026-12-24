"""Book visits use the whole catalogue (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

ACTIVITY = 'common/activities/activity_types/kehillah_learn_torah_journey.txt'
EVENTS = 'events/kehillah_learn_torah_journey_events.txt'
GENERATED = 'common/scripted_effects/kehillah_library_journey_generated_effects.txt'


class WholeCatalogue(unittest.TestCase):
    def test_no_hard_coded_works_left_in_the_activity(self):
        activity = source(ACTIVITY)
        self.assertNotIn('flag:work_', activity)
        # 2026-12-16: the checks moved to the merged visit's triggers and score.
        triggers = source('common/scripted_triggers/kehillah_library_journey_triggers.txt')
        self.assertEqual(block(triggers, 'kehillah_visit_book_location_trigger').count('kehillah_journey_library_has_unmastered_trigger'), 2)
        self.assertEqual(block(triggers, 'kehillah_visit_book_anywhere_trigger').count('kehillah_journey_library_has_unmastered_trigger'), 2)
        self.assertIn('add = holder.primary_title.kehillah_journey_landed_library_score_value',
                      block(source('common/script_values/kehillah_script_values.txt'), 'kehillah_visit_province_score_value'))

    def test_trigger_and_score_loop_the_library(self):
        trigger = block(source('common/scripted_triggers/kehillah_library_journey_triggers.txt'),
                        'kehillah_journey_library_has_unmastered_trigger')
        self.assertIn('any_in_list', trigger)
        score = block(source('common/script_values/kehillah_library_values.txt'),
                      'kehillah_journey_landed_library_score_value')
        self.assertIn('every_in_list', score)
        self.assertNotIn('flag:work_', score)

    def test_study_effect_covers_every_catalogue_work(self):
        chosen = block(source(GENERATED), 'kehillah_journey_study_chosen_work_effect')
        n = chosen.count('limit = { $WORK$ = flag:')
        self.assertGreaterEqual(n, 119)
        self.assertIn('kehillah_bind_book_trigger = { BOOK = $WORK$ }', chosen)  # and any book written in play
        planned = block(source(GENERATED), 'kehillah_journey_study_planned_work_effect')
        self.assertIn('WORK = scope:kehillah_journey_planned_work', planned)

    def test_arrival_suggests_two_works_from_the_shelf(self):
        arrival = block(source(EVENTS), 'kehillah_learn_torah_journey.0001')
        self.assertIn('kehillah_visit_select_readings_effect = { READER = root }', arrival)
        selection = block(source('common/scripted_effects/kehillah_library_journey_effects.txt'),
                          'kehillah_visit_select_readings_effect')
        self.assertIn('save_scope_as = kehillah_journey_suggest_1_work', selection)
        self.assertIn('save_scope_as = kehillah_journey_suggest_2_work', selection)
        self.assertIn('kehillah_journey_study_chosen_work_effect = { WORK = scope:kehillah_journey_suggest_1_work }', arrival)
        self.assertIn('kehillah_journey_study_chosen_work_effect = { WORK = scope:kehillah_journey_suggest_2_work }', arrival)
        loc = source('localization/english/kehillah_yeshiva_visit_l_english.yml')
        self.assertIn("KehillahJourneyOffer1Name", loc)
        self.assertIn("KehillahJourneyOffer2Name", loc)

    def test_shelves_show_four_books_a_page(self):
        arrival = block(source(EVENTS), 'kehillah_learn_torah_journey.0001')
        self.assertIn('trigger_event = kehillah_learn_torah_journey.0005', arrival)
        shelf = block(source(EVENTS), 'kehillah_learn_torah_journey.0005')
        self.assertEqual(shelf.count('kehillah_journey_study_chosen_work_effect'), 4)
        # "What else" and the way back never show together: five options at most.
        self.assertIn('kehillah_journey_shelf_next_page_trigger = yes', shelf)
        self.assertIn('kehillah_journey_shelf_next_page_trigger = no', shelf)
        for gone in ('0002', '0003', '0004'):
            self.assertNotIn('kehillah_learn_torah_journey.%s = {' % gone, source(EVENTS))


if __name__ == '__main__':
    unittest.main()
