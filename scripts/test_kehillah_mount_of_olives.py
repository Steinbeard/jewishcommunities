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
        for need in ('kehillah_leads_geonic_academy_trigger = yes', 'flag:eretz_yisrael', 'flag:land_of_israel', 'has_trait = kehillah_rabbi_trait'):
            self.assertIn(need, trigger)
        # 2026-12-24: in exile too, and an AI Gaon through a stand-in.
        self.assertNotIn('c_jerusalem', trigger)
        self.assertNotIn('is_ai', trigger)

    def test_in_exile_there_is_no_procession_and_no_pilgrims_gifts(self):
        effects = source('common/scripted_effects/kehillah_olives_effects.txt')
        guard = 'NOT = { kehillah_olives_in_exile_trigger = yes }'
        opening = block(effects, 'kehillah_olives_open_effect')
        self.assertLess(opening.index(guard), opening.index('kehillah_olives.0001'))
        rewards = block(effects, 'kehillah_olives_host_rewards_effect')
        self.assertLess(rewards.index(guard), rewards.index('kehillah_receive_communal_funds_effect'))
        self.assertIn(guard, block(source('common/activities/intents/kehillah_olives_intents.txt'), 'kehillah_olives_gifts_intent'))
        # What the player reads in exile never puts him on the Mount.
        loc = source('localization/english/kehillah_olives_l_english.yml')
        shared = [line for line in loc.splitlines() if 'the Mount' in line and re.match(r' (?:activity|phase|TRAVEL)', line)]
        self.assertEqual(shared, [])

    def test_three_phases_their_events_and_the_close(self):
        activity = source('common/activities/activity_types/kehillah_mount_of_olives.txt')
        for phase, event in (('phase_kehillah_olives_procession', 'kehillah_olives_open_effect'),
                             ('phase_kehillah_olives_proclamation', 'kehillah_olives.0010'),
                             ('phase_kehillah_olives_titles', 'kehillah_olives.0020')):
            start = activity.index('\t' + phase + ' = {')
            self.assertIn(event, activity[start:start + 1300])
        # The opening is an effect: an AI's guests may still be on their way.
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
