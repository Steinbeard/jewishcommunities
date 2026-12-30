"""2026-12-16 (Daniel, option 2): the first course on any book is a plain Read;
reading tracks open later, only where the book is core in the reader's rite."""
import unittest
from test_kehillah_tenet_polish import source, block

GEN = 'common/scripted_effects/kehillah_mastery_methods_generated_effects.txt'


class FirstRead(unittest.TestCase):
    def test_depth_steps_only_after_a_read(self):
        record = block(source(GEN), 'kehillah_record_reading_method_effect')
        steps = [l for l in record.splitlines() if 'kehillah_depth_step_effect' in l]
        self.assertTrue(steps)
        conds = [l for l in record.splitlines() if '_core_trigger = yes is_target_in_variable_list = { name = kehillah_mastered_works' in l]
        self.assertEqual(len(conds), len(steps))

    def test_core_first_read_teaches_no_reading(self):
        record = block(source(GEN), 'kehillah_record_reading_method_effect')
        torah = ('if = { limit = { $WORK$ ?= flag:work_tanakh_torah kehillah_reading_work_tanakh_torah_method = 2 '
                 'OR = { kehillah_reading_work_tanakh_torah_core_trigger = no is_target_in_variable_list = '
                 '{ name = kehillah_mastered_works target = flag:work_tanakh_torah } }')
        self.assertIn(torah, record)
        self.assertIn('kehillah_reading_work_tanakh_torah_core_trigger = yes NOT = { is_target_in_variable_list = '
                      '{ name = kehillah_mastered_works target = flag:work_tanakh_torah } } } '
                      'add_to_variable_list = { name = kehillah_mastery_typed_first_works', record)

    def test_reading_options_need_open_tracks(self):
        ev = source('events/kehillah_study_torah_events.txt')
        self.assertEqual(ev.count('show_as_unavailable = { is_ai = no kehillah_current_tracks_open_trigger = yes kehillah_current_reading_allows_'), 11)
        self.assertEqual(ev.count('text = kehillah_study_way_open_tt is_ai = no kehillah_current_tracks_open_trigger = yes kehillah_current_reading_allows_'), 11)
        self.assertNotIn('trigger = { is_ai = no kehillah_current_reading_allows_', ev)
        read = ev[ev.index('name = kehillah_study_torah.0002.read'):ev.index('name = kehillah_study_torah.0002.never_mind')]
        for need in ('kehillah_current_tracks_open_trigger = no', 'kehillah_study_first_read_start_effect = yes',
                     'kehillah_study_chavrusa_candidate'):
            self.assertIn(need, read)
        start = block(source('common/scripted_effects/kehillah_study_through_effects.txt'), 'kehillah_study_first_read_start_effect')
        for need in ('kehillah_current_first_read_trigger = yes', 'multiply = kehillah_study_first_read_head_start'):
            self.assertIn(need, start)
        trig = source('common/scripted_triggers/kehillah_mastery_methods_triggers.txt')
        tracks = block(trig, 'kehillah_current_tracks_open_trigger')
        self.assertIn('kehillah_current_reading_core_trigger = yes', tracks)
        self.assertIn('name = kehillah_mastered_works', tracks)

    def test_loc(self):
        loc = source('localization/english/kehillah_mastery_methods_l_english.yml')
        for key in ('kehillah_study_torah.0002.read', 'kehillah_reading_option_first_read', 'kehillah_reading_option_lesser_read',
                    'kehillah_reading_option_plain_read', 'kehillah_reading_option_first_read_short'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
