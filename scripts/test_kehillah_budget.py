"""The pillar budgets (docs/implementation/2026-12-27-pillar-budgets.md)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILLARS = ('affluence', 'stability', 'greatness')


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def body(text, name):
    at = re.search(r'(?m)^' + re.escape(name) + r' = \{', text).end()
    depth, i = 1, at
    while depth:
        depth += {'{': 1, '}': -1}.get(text[i], 0)
        i += 1
    return text[at:i - 1]


VALUES = read('common/script_values/kehillah_budget_values.txt')
EFFECTS = read('common/scripted_effects/kehillah_budget_effects.txt')
QUARTER = body(read('common/scripted_effects/kehillah_employment_effects.txt'), 'kehillah_employment_quarter_effect')


def number(name):
    return float(re.search(r'(?m)^' + name + r' = (-?[\d.]+)', VALUES)[1])


class Budget(unittest.TestCase):
    def settle(self, cash, upkeep, wages, relief, generous, lean, income):
        """The quarter's arithmetic, with the numbers in the script."""
        each = max(income * number('kehillah_budget_generous_share'), number('kehillah_budget_generous_least'))
        extra = generous * each - lean * each * number('kehillah_budget_lean_share')
        extra = 3 * max(extra, upkeep * number('kehillah_budget_saving_limit'))
        due = [upkeep * 3 + min(extra, 0), wages * 3, relief * 3, max(extra, 0)]
        share = min(1, cash / sum(due)) if sum(due) > cash else 1
        return due, [d * share for d in due], share

    def test_no_payment_overdraws_the_chest_or_mints_gold(self):
        for cash in (0, .01, 1, 5, 100):
            for income in (0, 1, 4.9, 30):
                for generous, lean in ((0, 0), (1, 0), (3, 0), (0, 1), (0, 3), (1, 2), (2, 1)):
                    due, paid, share = self.settle(cash, .36, .12, .1, generous, lean, income)
                    self.assertTrue(all(d >= 0 for d in due), due)
                    self.assertTrue(all(p >= 0 for p in paid), paid)
                    self.assertLessEqual(sum(paid), cash + 1e-9)
                    self.assertTrue(0 <= share <= 1)

    def test_every_part_is_cut_by_the_same_share(self):
        due, paid, share = self.settle(1, .36, .12, .1, 3, 0, 4.9)
        self.assertLess(share, 1)
        for d, p in zip(due, paid):
            self.assertAlmostEqual(p, d * share)
        self.assertIn('change_variable = { name = ke_em_upkeep multiply = var:ke_em_share }', QUARTER)
        self.assertIn('set_variable = { name = ke_em_funding value = var:ke_em_share }', QUARTER)
        self.assertIn('value = var:ke_em_giving_due multiply = var:ke_em_share', QUARTER)
        self.assertIn('value = var:ke_em_extra multiply = var:ke_em_share', QUARTER)
        self.assertLess(QUARTER.index('name = ke_em_share value = {'), QUARTER.index('kehillah_spend_communal_funds_effect'))

    def test_customary_budgets_change_nothing(self):
        due, paid, share = self.settle(100, .36, .12, .1, 0, 0, 4.9)
        for got, was in zip(paid, (.36 * 3, .12 * 3, .1 * 3, 0)):
            self.assertAlmostEqual(got, was)
        for p in PILLARS:
            strength = body(VALUES, f'kehillah_budget_{p}_strength_value')
            self.assertTrue(strength.strip().startswith('value = 0'))

    def test_a_generous_budget_counts_only_as_far_as_it_is_paid(self):
        for p in PILLARS:
            self.assertIn(f'value = primary_title.var:kehillah_budget_{p}_paid', body(VALUES, f'kehillah_budget_{p}_strength_value'))
        self.assertIn('remove_variable = kehillah_budget_$PILLAR$_paid', body(EFFECTS, 'kehillah_budget_set_effect'))
        self.assertIn('kehillah_budget_record_effect = yes', QUARTER)

    def test_relief_never_exceeds_the_hardship(self):
        self.assertLessEqual(number('kehillah_budget_relief_generous'), 1)
        self.assertIn('value = kehillah_employment_hardship_value', body(VALUES, 'kehillah_in_prosperity_relief_value'))

    def test_each_budget_counts_in_one_pillar_only(self):
        baselines = read('common/script_values/kehillah_script_values.txt')
        self.assertIn('kehillah_in_stability_budget_value', body(baselines, 'kehillah_stability_baseline_value'))
        self.assertIn('kehillah_in_prosperity_relief_value',
                      body(read('common/script_values/kehillah_employment_values.txt'), 'kehillah_employment_baseline_value'))
        self.assertNotIn('kehillah_budget', read('common/script_values/kehillah_danger_values.txt'))
        # Greatness is earned: its budget buys chances, never points.
        self.assertNotIn('budget', read('common/script_values/kehillah_record_values.txt'))

    def test_a_budget_changes_once_a_year_unless_the_chest_falls_short(self):
        self.assertIn('_lock value = yes days = 365', body(EFFECTS, 'kehillah_budget_set_effect'))
        can = body(read('common/scripted_triggers/kehillah_budget_triggers.txt'), 'kehillah_budget_can_set_trigger')
        self.assertIn('kehillah_budget_short_trigger = yes', can)
        self.assertIn('kehillah_budget_$PILLAR$_level_value > $LEVEL$', can)
        guis = read('common/scripted_guis/kehillah_budget_gui.txt')
        self.assertEqual(guis.count('kehillah_budget_can_set_trigger'), 9)

    def test_no_vanilla_budget_law_is_set(self):
        for path in ('events/kehillah_treasury_budget_events.txt', 'common/scripted_effects/kehillah_budget_effects.txt'):
            text = read(path)
            self.assertNotIn('add_realm_law', text)
            self.assertNotIn('enact_treasury_budgets', text)
        self.assertNotIn('kehillah_budget.0003 days', read('common/scripted_effects/kehillah_sanhedrin_effects.txt'))

    def test_every_text_exists(self):
        loc = read('localization/english/kehillah_treasury_budget_l_english.yml')
        have = set(re.findall(r'(?m)^ ([\w.]+):', loc))
        event = read('events/kehillah_treasury_budget_events.txt')
        used = set(re.findall(r'(?:desc|name|title|custom_tooltip) = (kehillah_budget\.[\w.]+)', event))
        used |= set(re.findall(r'(?:text|tooltip) = "(kehillah_budget_\w+)"', read('gui/kehillah_budget.gui')))
        used |= set(re.findall(r'\$(kehillah_budget_\w+)\$', loc))
        self.assertEqual(sorted(used - have), [])
        self.assertGreater(len(used), 40)


if __name__ == '__main__':
    unittest.main()
