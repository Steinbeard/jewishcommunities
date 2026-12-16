"""The Assembly on the Mount of Olives (2026-12-15,
docs/spec/2026-12-15-learning-journeys.md 14.13). Static checks; the live
check is in docs/testing.
"""
import re
import unittest
from test_kehillah_tenet_polish import source, block


class MountOfOlives(unittest.TestCase):
    def test_host_is_the_gaon_of_the_land_of_israel(self):
        trigger = block(source('common/scripted_triggers/kehillah_olives_triggers.txt'), 'kehillah_olives_can_host_trigger')
        for need in ('kehillah_leads_geonic_academy_trigger = yes', 'flag:eretz_yisrael', 'flag:land_of_israel', 'has_trait = kehillah_rabbi_trait',
                     'domicile.domicile_location.county = title:c_jerusalem'):
            self.assertIn(need, trigger)

    def test_three_phases_their_events_and_the_close(self):
        activity = source('common/activities/activity_types/kehillah_mount_of_olives.txt')
        for phase, event in (('phase_kehillah_olives_procession', 'kehillah_olives.0001'),
                             ('phase_kehillah_olives_proclamation', 'kehillah_olives.0010'),
                             ('phase_kehillah_olives_titles', 'kehillah_olives.0020')):
            start = activity.index('\t' + phase + ' = {')
            self.assertIn(event, activity[start:start + 900])
        self.assertIn('kehillah_olives_host_close_effect = yes', activity)
        self.assertIn('kehillah_olives_guest_close_effect = yes', activity)
        self.assertIn('current_month = 9', activity)
        self.assertEqual(activity.count('on_enter_phase'), 2)

    def test_every_event_and_option_has_loc(self):
        events = source('events/kehillah_olives_events.txt')
        loc = source('localization/english/kehillah_olives_l_english.yml')
        keys = set(re.findall(r'(?:name|title|desc|custom_tooltip) = (kehillah_olives\.[0-9]{4}[\w.]*)', events))
        self.assertTrue(keys)
        for key in keys:
            self.assertIn(' ' + key + ':0 "', loc)

    def test_option_tooltips_do_not_read_root(self):
        loc = source('localization/english/kehillah_olives_l_english.yml')
        for line in loc.splitlines():
            if re.match(r'\s*kehillah_olives\.\d{4}\.\w\.tt:', line):
                self.assertNotIn('ROOT', line)


if __name__ == '__main__':
    unittest.main()
