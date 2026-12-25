"""Choosing the question of a she'elah (2026-12-25;
docs/spec/2026-12-25-choose-your-sheelah.md)."""
import re
import unittest
from test_kehillah_tenet_polish import source, block

EFFECTS = 'common/scripted_effects/kehillah_sheelah_effects.txt'
EVENTS = 'events/kehillah_sheelah_events.txt'
VALUES = 'common/script_values/kehillah_sheelah_values.txt'
LOC = 'localization/english/kehillah_sheelah_l_english.yml'
SLOTS = {'easy': 'minor', 'mid': 'moderate', 'hard': 'major'}


def number(path, name):
    return float(re.search(r'^%s = ([\d.]+)' % name, source(path), re.M).group(1))


class ChooseSheelah(unittest.TestCase):
    def offered(self):
        text = block(source(EFFECTS), 'kehillah_sheelah_offer_questions_effect')
        return [(s, int(c)) for s, c in re.findall(r'SLOT = (\w+) CASE = (\d+)', text)]

    def test_every_case_is_offered_once(self):
        self.assertEqual(sorted(c for _, c in self.offered()), list(range(1, 15)))

    def test_each_slot_can_always_be_filled(self):
        # Without the cases that need a date or a place, and the last one asked.
        for slot in SLOTS:
            free = [c for s, c in self.offered() if s == slot and c not in (2, 14)]
            self.assertGreaterEqual(len(free), 2, slot)

    def test_every_case_has_its_texts(self):
        loc, events = source(LOC), source(EVENTS)
        for _, case in self.offered():
            for kind in ('matter', 'ask', 'asked'):
                key = f'kehillah_sheelah_{kind}_{case}'
                self.assertEqual(loc.count(f' {key}:0 "'), 1, key)
                self.assertRegex(events, r'\b%s\b' % key)

    def test_the_option_promises_the_size_that_is_paid(self):
        values = 'common/script_values/kehillah_script_values.txt'
        top = {w: number(values, f'kehillah_pillar_change_{w}_band') for w in ('minor', 'moderate', 'major')}
        low = {'minor': 0, 'moderate': top['minor'], 'major': top['moderate']}
        event = block(source(EVENTS), 'kehillah_sheelah.0004')
        for slot, word in SLOTS.items():
            amount = number(VALUES, f'kehillah_sheelah_{slot}_stability')
            self.assertTrue(low[word] < amount <= top[word], slot)
            self.assertIn(f'kehillah_stability_bonus_{word}_tt', event)

    def test_prestige_is_paid_for_a_question_only(self):
        interaction = source('common/character_interactions/kehillah_sheelah_interactions.txt')
        self.assertNotIn('add_prestige', interaction)
        self.assertEqual(block(source(EVENTS), 'kehillah_sheelah.0004').count('add_prestige'), 3)

    def test_the_reply_comes_in_three_days(self):
        self.assertIn('id = kehillah_sheelah.0002 days = 3', block(source(EFFECTS), 'kehillah_sheelah_reply_effect'))

    def test_the_reply_can_always_be_closed(self):
        self.assertIn('fallback = yes', block(source(EVENTS), 'kehillah_sheelah.0002'))


if __name__ == '__main__':
    unittest.main()
