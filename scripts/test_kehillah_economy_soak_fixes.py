"""Source checks for the economy errors found by the 2026-12-06 Exilarchate soak (867-917).
Run: python -X utf8 -m unittest scripts/test_kehillah_economy_soak_fixes.py
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MUTUAL_AID = ROOT / 'common/scripted_effects/kehillah_mutual_aid_effects.txt'


def script_files():
    """Play code. Console-only debug probes (which zero purses as test setup) are left out."""
    for folder in ('common', 'events'):
        yield from (p for p in (ROOT / folder).rglob('*.txt') if 'debug' not in p.name)


def block(text, start):
    """The balanced { } block that opens at or after index start."""
    i = text.index('{', start)
    depth = 0
    for j in range(i, len(text)):
        depth += {'{': 1, '}': -1}.get(text[j], 0)
        if depth == 0:
            return text[i:j + 1]
    raise AssertionError('unbalanced block')


class NegativeGold(unittest.TestCase):
    def test_no_add_gold_with_a_negative_value(self):
        # CK3 logs "Trying to add add_gold with negative value" for each call. The
        # soak's 56,005 such errors buried debug.log from about 906.
        negative = re.compile(r'add_gold\s*=\s*(-|\{[^{}]*multiply\s*=\s*-)')
        found = []
        for path in script_files():
            for n, line in enumerate(path.read_text(encoding='utf-8-sig', errors='replace').splitlines(), 1):
                code = line.split('#', 1)[0]
                if negative.search(code):
                    found.append(f'{path.relative_to(ROOT)}:{n}')
        self.assertEqual([], found)

    def test_converted_one_off_charges_check_the_purse_first(self):
        # A refused negative add_gold cost nothing, so these were free until 2026-12-06.
        # remove_short_term_gold can run a purse into debt: each charge needs its own check.
        files = ['common/scripted_effects/kehillah_synod_effects.txt',
                 'common/scripted_effects/kehillah_revival_effects.txt',
                 'events/kehillah_revival_events.txt',
                 'events/kehillah_sermon_events.txt',
                 'events/kehillah_visit_events.txt']
        unguarded = []
        for file in files:
            text = (ROOT / file).read_text(encoding='utf-8-sig')
            for hit in re.finditer(r'remove_short_term_gold\s*=', text):
                start = enclosing_block_start(text, hit.start())
                if not re.search(r'\bgold >= ', text[start:hit.start()]):
                    unguarded.append(f'{file}:{text.count(chr(10), 0, hit.start()) + 1}')
        self.assertEqual([], unguarded)


def enclosing_block_start(text, index):
    """Index of the { that most closely encloses index."""
    depth = 0
    for i in range(index - 1, -1, -1):
        if text[i] == '}':
            depth += 1
        elif text[i] == '{':
            if depth == 0:
                return i
            depth -= 1
    raise AssertionError('not inside a block')


class MutualAidDeadNeeds(unittest.TestCase):
    def setUp(self):
        self.text = MUTUAL_AID.read_text(encoding='utf-8-sig')

    def test_need_scans_check_life_before_reading_variables(self):
        # A needy character can die between yearly sweeps; a dead one holds no variables.
        scans = [m.start() for m in re.finditer(r'(?:every|random)_in_global_list = \{\s*variable = kehillah_aid_needs', self.text)]
        self.assertGreaterEqual(len(scans), 3)
        for start in scans:
            limit = block(self.text, self.text.index('limit', start))
            if 'is_target_in_variable_list' not in limit and 'has_variable' not in limit:
                continue
            first_var = min(i for i in (limit.find('is_target_in_variable_list'), limit.find('has_variable')) if i >= 0)
            alive = limit.find('is_alive')
            self.assertTrue(0 <= alive < first_var, limit[:200])

    def test_closing_a_dead_need_reads_no_variables(self):
        close = block(self.text, self.text.index('kehillah_aid_close_effect = {'))
        self.assertIn('remove_list_global_variable = { name = kehillah_aid_needs target = this }', close)
        self.assertIn('limit = { is_alive = yes } kehillah_aid_clear_need_variables_effect = yes', close)
        self.assertNotIn('remove_variable', close)
        # The helper is defined before its caller.
        self.assertLess(self.text.index('kehillah_aid_clear_need_variables_effect = {'),
                        self.text.index('kehillah_aid_close_effect = {'))
        lapse = block(self.text, self.text.index('kehillah_aid_lapse_effect = {'))
        refund = lapse[lapse.index('flag:ransom') - 200:lapse.index('flag:ransom')]
        self.assertIn('is_alive = yes', refund)


if __name__ == '__main__':
    unittest.main()
