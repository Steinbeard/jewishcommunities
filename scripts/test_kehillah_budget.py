"""The pillar budgets (docs/implementation/2026-12-27-pillar-budgets.md)."""
import functools
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import kehillah_budget as budget  # noqa: E402

PILLARS = budget.PILLARS
KEYS = [key for key, *_ in budget.LEVELS]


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
JOBS = read('common/script_values/kehillah_employment_values.txt')
JOB_TRIGGERS = read('common/scripted_triggers/kehillah_employment_triggers.txt')
QUARTER = body(read('common/scripted_effects/kehillah_employment_effects.txt'), 'kehillah_employment_quarter_effect')
WAGE = float(re.search(r'(?m)^kehillah_employment_wage_month = ([\d.]+)', JOBS)[1])


class Script:
    """Reads script values as the game does: one line after another, top to bottom."""
    def __init__(self, given):
        self.given = given

    def number(self, token):
        if re.fullmatch(r'-?[\d.]+', token):
            return float(token)
        if token in self.given:
            return self.given[token]
        found = self.find(token)
        return self.run(found) if isinstance(found, list) else found

    @staticmethod
    @functools.lru_cache(None)
    def find(token):
        for text in (VALUES, JOBS):
            m = re.search(r'(?m)^' + re.escape(token) + r' = (\{|-?[\d.]+)', text)
            if m:
                return Script.parse(body(text, token)) if m[1] == '{' else float(m[1])
        raise KeyError(token)

    @staticmethod
    def parse(text):
        words = re.findall(r'[{}]|[<>]=?|!=|=|[^\s{}=<>!]+', re.sub(r'#.*', '', text))

        def block(i):
            out = []
            while i < len(words) and words[i] != '}':
                key, op = words[i], words[i + 1]
                if words[i + 2] == '{':
                    value, i = block(i + 3)
                    i += 1
                else:
                    value, i = words[i + 2], i + 3
                out.append((key, op, value))
            return out, i
        return block(0)[0]

    def holds(self, lines):
        ops = {'<': lambda a, b: a < b, '>': lambda a, b: a > b, '<=': lambda a, b: a <= b,
               '>=': lambda a, b: a >= b, '=': lambda a, b: a == b}
        return all(ops[op](self.number(key), self.number(value)) for key, op, value in lines)

    def run(self, lines):
        return self.steps(lines, 0.0)[0]

    def steps(self, lines, total):
        taken = False
        for key, _, value in lines:
            if key in ('if', 'else_if', 'else'):
                taken = taken and key != 'if'
                inner = [x for x in value if x[0] != 'limit']
                limit = [x[2] for x in value if x[0] == 'limit']
                if not taken and (not limit or self.holds(limit[0])):
                    total, _ = self.steps(inner, total)
                    taken = True
                continue
            if key == 'round':
                total = float(round(total))
                continue
            n = self.run(value) if isinstance(value, list) else self.number(value)
            total = {'value': lambda: n, 'add': lambda: total + n, 'subtract': lambda: total - n,
                     'multiply': lambda: total * n, 'divide': lambda: total / n,
                     'min': lambda: max(total, n), 'max': lambda: min(total, n)}[key]()
        return total, taken


def community(income=4.9, posts=(2, 4, 3), students=5, poor=10, maaser=.05, rates=(1, 1, 1), paid=None, hardship=40, others=(5, 2, 1)):
    given = {'kehillah_communal_native_income_value': income, 'kehillah_budget_students_value': students,
             'kehillah_budget_poor_value': poor, 'kehillah_employment_relief_value': poor * .012,
             'kehillah_employment_maaser_value': maaser, 'kehillah_employment_salaried_value': sum(posts),
             'kehillah_employment_hardship_value': hardship}
    for p, n in zip(PILLARS, others):
        given[f'kehillah_budget_{p}_others_value'] = n
    for p, n, rate, got in zip(PILLARS, posts, rates, paid or rates):
        given[f'kehillah_budget_{p}_staff_value'] = given[f'kehillah_budget_{p}_payable_value'] = n
        given[f'kehillah_budget_{p}_rate_value'] = rate
        given[f'kehillah_budget_{p}_paid_value'] = got
    return Script(given)


class Budget(unittest.TestCase):
    def test_a_community_that_sets_nothing_pays_what_it_always_paid(self):
        for posts in ((0, 0, 0), (2, 4, 3), (9, 20, 14)):
            for poor in (0, 10, 200):
                s = community(posts=posts, poor=poor)
                self.assertAlmostEqual(s.number('kehillah_employment_wages_value'), sum(posts) * WAGE)
                self.assertAlmostEqual(s.number('kehillah_employment_wage_quarter_value'), 3 * sum(posts) * WAGE)
                self.assertAlmostEqual(s.number('kehillah_employment_giving_value'), max(0, poor * .012 - .05))
                self.assertEqual(s.number('kehillah_budget_promised_value'), 1)
                self.assertEqual(s.number('kehillah_in_prosperity_relief_value'), 0)
                self.assertEqual(s.number('kehillah_budget_learning_value'), 0)
                for p in PILLARS:
                    self.assertEqual(s.number(f'kehillah_budget_{p}_work_value'), 1)
                    self.assertEqual(s.number(f'kehillah_budget_{p}_zeal_value'), 1)

    def test_every_level_differs_and_costs_more_than_the_one_before(self):
        for posts in ((2, 4, 3), (9, 20, 14)):
            for poor in (0, 10, 200):
                s = community(posts=posts, poor=poor)
                for p in PILLARS:
                    self.assertEqual([s.number(f'kehillah_budget_{p}_at_{key}_value') for key in KEYS], [.5, 1, 2, 3])
                    costs = [s.number(f'kehillah_budget_{p}_cost_{key}_value') for key in KEYS]
                    self.assertEqual(costs, sorted(set(costs)), (p, costs))

    def test_a_raise_costs_a_wage_for_every_job_it_lifts(self):
        import kehillah_employment as jobs
        few, many = community(others=(0, 0, 0)), community(others=(40, 40, 40))
        for p in PILLARS:
            for key, _, rate in budget.LEVELS:
                extra = many.number(f'kehillah_budget_{p}_cost_{key}_value') - few.number(f'kehillah_budget_{p}_cost_{key}_value')
                self.assertAlmostEqual(extra, 40 * WAGE * max(0, rate - 1))
            own, other = ({q for q in re.findall(r'has_court_position = (\w+)', body(JOB_TRIGGERS, f'kehillah_budget_{p}_{who}_trigger'))}
                          for who in ('post', 'other'))
            self.assertFalse(own & other)
            self.assertEqual(own | other, {r['position'] for r in jobs.ROLES if jobs.brings(r, p)})

    def test_raised_pay_does_what_its_tooltip_says(self):
        loc = budget.localization()
        opinions = read('common/opinion_modifiers/kehillah_budget_opinions.txt')
        for key, _, rate in budget.LEVELS[2:]:
            s = community(rates=(rate,) * 3)
            name = 'handsome' if rate >= s.number('kehillah_budget_opinion_handsome') else 'well'
            self.assertGreaterEqual(rate, s.number(f'kehillah_budget_opinion_{name}'))
            self.assertIn(f'opinion = {budget.OPINION[key]}\n', body(opinions, f'kehillah_budget_{name}_opinion').replace('\r', ''))
            for p in PILLARS:
                tip = re.search(rf'kehillah_budget_{p}_{key}_tt:0 (.*)', loc)[1]
                more = round(100 * (s.number(f'kehillah_budget_{p}_zeal_value') - 1))
                self.assertIn(f'{p.title()} from every job: +{more}%#!', tip)
                self.assertIn(f'from those it pays: +{budget.OPINION[key]}#!', tip)
            relief = s.number('kehillah_in_prosperity_relief_value') / 40
            self.assertIn(f'less, by {round(100 * relief)}%', re.search(rf'kehillah_budget_affluence_{key}_tt:0 (.*)', loc)[1])

    def test_budgets_from_older_games_become_a_level_of_today(self):
        convert = body(EFFECTS, 'kehillah_budget_convert_effect')
        self.assertEqual(re.findall(r'_level = flag:(\w+)', convert), ['half', 'double', 'triple'])
        for p in PILLARS:
            self.assertIn(f'kehillah_budget_convert_effect = {{ PILLAR = {p} }}', body(EFFECTS, 'kehillah_budget_yearly_effect'))

    def test_the_cost_is_what_the_people_are_paid(self):
        for rates in ((1, 1, 1), (.5, .5, .5), (4, 1, 1), (1, 2.5, 4), (.2, 3, .7)):
            s = community(rates=rates)
            self.assertAlmostEqual(s.number('kehillah_budget_cost_value'),
                                   s.number('kehillah_employment_wages_value') + s.number('kehillah_employment_giving_value'))

    def test_better_pay_for_one_does_not_hide_worse_pay_for_another(self):
        self.assertAlmostEqual(community(rates=(4, .5, 4)).number('kehillah_budget_promised_value'), (2 + 2 + 3) / 9)
        self.assertEqual(community(posts=(0, 0, 0), rates=(.5, .5, .5)).number('kehillah_budget_promised_value'), 1)

    def test_pay_changes_the_work_within_bounds(self):
        for got, work, zeal in ((0, .5, 1), (.5, .75, 1), (1, 1, 1), (2, 1, 1.5), (3, 1, 2), (9, 1, 2)):
            s = community(rates=(got,) * 3)
            for p in PILLARS:
                self.assertAlmostEqual(s.number(f'kehillah_budget_{p}_work_value'), work)
                self.assertAlmostEqual(s.number(f'kehillah_budget_{p}_zeal_value'), zeal)
        # Promised three times the usual by an empty chest: nothing is gained.
        s = community(rates=(3, 3, 3), paid=(.1, .1, .1))
        self.assertEqual(s.number('kehillah_in_prosperity_relief_value'), 0)
        self.assertEqual(s.number('kehillah_budget_learning_value'), 0)
        self.assertEqual(s.number('kehillah_budget_stability_zeal_value'), 1)

    def test_relief_never_exceeds_the_hardship(self):
        for rate in (0, .5, 1, 2, 4):
            for hardship in (0, 40, 120):
                got = community(rates=(rate, 1, 1), hardship=hardship).number('kehillah_in_prosperity_relief_value')
                self.assertLessEqual(abs(got), hardship / 2)
                self.assertTrue(got <= 0 if rate < 1 else got >= 0)

    def test_every_salaried_post_is_paid_from_one_budget(self):
        import kehillah_employment as jobs
        salaried = re.findall(r'has_court_position = (\w+)', body(JOB_TRIGGERS, 'kehillah_employment_salaried_job_trigger'))
        paid = [q for p in PILLARS for q in re.findall(r'has_court_position = (\w+)', body(JOB_TRIGGERS, f'kehillah_budget_{p}_post_trigger'))]
        self.assertEqual(sorted(paid), sorted(salaried))
        self.assertEqual(len(paid), len(set(paid)))
        for role in jobs.ROLES:
            k = role['id']
            aptitude = body(JOBS, f'kehillah_employment_{k}_aptitude_value')
            if jobs.earns(role):
                self.assertNotIn('kehillah_budget', aptitude)
                continue
            p = budget.budget_of(role)
            self.assertIn(f'kehillah_budget_{p}_work_value', aptitude)

    def test_a_raised_budget_lifts_its_pillar_from_every_job_and_nothing_else(self):
        import kehillah_employment as jobs
        lifted = dict.fromkeys(PILLARS, 0)
        for role in jobs.ROLES:
            for term in ('gold', 'affluence', 'greatness', 'stability', 'care'):
                text = body(JOBS, f"kehillah_employment_{role['id']}_{term}_value")
                brings = term in PILLARS and bool(role[term] or (term == 'affluence' and jobs.earns(role)))
                self.assertEqual(re.findall(r'kehillah_budget_(\w+)_zeal_value', text), [term] * brings, (role['id'], term))
                if brings:
                    lifted[term] += 1
        self.assertGreater(lifted['affluence'], 90)
        self.assertGreater(min(lifted.values()), 20)

    def test_a_raised_budget_that_pays_nobody_lifts_nothing(self):
        posts = body(EFFECTS, 'kehillah_budget_pay_posts_effect')
        self.assertIn('kehillah_budget_$PILLAR$_people_value < 1', posts)
        self.assertLess(posts.index('set_variable = { name = ke_em_rate value = 1 }'), posts.index('_paid value ='))

    def test_what_leaves_the_chest_arrives_in_a_purse(self):
        posts = body(EFFECTS, 'kehillah_budget_pay_posts_effect')
        students = body(EFFECTS, 'kehillah_budget_pay_students_effect')
        poor = body(EFFECTS, 'kehillah_budget_pay_poor_effect')
        for text in (posts, students, body(EFFECTS, 'kehillah_budget_pay_raises_effect')):
            self.assertEqual(text.count('add_gold = scope:ke_employer.var:ke_em_person_pay'), 1)
            self.assertEqual(text.count('kehillah_spend_communal_funds_effect = { AMOUNT = var:ke_em_person_pay }'), 1)
        self.assertIn('value = var:ke_em_given divide = var:ke_em_poor', poor)
        self.assertEqual(poor.count('kehillah_spend_communal_funds_effect = { AMOUNT = var:ke_em_given }'), 1)
        self.assertIn('set_variable = { name = ke_em_given value = 0 }', poor)
        self.assertIn('NOT = { has_variable = kehillah_employment_paid_recently }', posts)
        for p in PILLARS:
            self.assertIn(f'kehillah_budget_pay_posts_effect = {{ PILLAR = {p} }}', QUARTER)
        # Only the upkeep is spent on nobody.
        self.assertEqual(re.findall(r'AMOUNT = var:(\w+)', QUARTER), ['ke_em_upkeep'])

    def test_a_short_chest_cuts_every_part_by_the_same_share(self):
        self.assertIn('change_variable = { name = ke_em_upkeep multiply = var:ke_em_share }', QUARTER)
        self.assertIn('value = var:ke_em_giving_due multiply = var:ke_em_share', QUARTER)
        self.assertIn('multiply = var:ke_em_share', body(EFFECTS, 'kehillah_budget_pay_posts_effect'))
        self.assertIn('multiply = var:ke_em_share', body(EFFECTS, 'kehillah_budget_pay_students_effect'))
        self.assertLess(QUARTER.index('name = ke_em_share value = {'), QUARTER.index('kehillah_spend_communal_funds_effect'))
        for name in ('wage_due', 'giving_due'):
            self.assertLess(QUARTER.index(f'name = ke_em_{name}'), QUARTER.index('kehillah_budget_pay_posts_effect'))

    def test_a_budget_is_set_once_a_year_unless_the_chest_falls_short(self):
        self.assertIn('_lock value = yes days = 365', body(EFFECTS, 'kehillah_budget_set_effect'))
        can = body(read('common/scripted_triggers/kehillah_budget_triggers.txt'), 'kehillah_budget_can_set_trigger')
        self.assertIn('kehillah_budget_short_trigger = yes', can)
        self.assertIn('kehillah_budget_$PILLAR$_at_$LEVEL$_value < kehillah_budget_$PILLAR$_rate_value', can)
        self.assertEqual(read('common/scripted_guis/kehillah_budget_gui.txt').count('kehillah_budget_can_set_trigger'),
                         len(PILLARS) * len(KEYS))

    def test_every_level_used_exists(self):
        for path in ('common/scripted_effects/kehillah_budget_effects.txt', 'events/kehillah_treasury_budget_events.txt',
                     'events/kehillah_budget_debug_events.txt', 'common/scripted_guis/kehillah_budget_gui.txt'):
            for level in re.findall(r'LEVEL = ([\w$]+)', re.sub(r'#.*', '', read(path))):
                self.assertIn(level, KEYS + ['$LEVEL$'], path)

    def test_no_flat_pillar_bonus_is_left(self):
        self.assertNotIn('budget', read('common/script_values/kehillah_script_values.txt'))
        self.assertNotIn('budget', read('common/script_values/kehillah_earnings_values.txt'))
        self.assertNotIn('kehillah_budget', read('common/script_values/kehillah_danger_values.txt'))
        self.assertNotIn('budget', read('common/script_values/kehillah_record_values.txt'))

    def test_no_vanilla_budget_law_is_set(self):
        for path in ('events/kehillah_treasury_budget_events.txt', 'common/scripted_effects/kehillah_budget_effects.txt'):
            self.assertNotIn('add_realm_law', read(path))
            self.assertNotIn('enact_treasury_budgets', read(path))
        self.assertNotIn('kehillah_budget.0003 days', read('common/scripted_effects/kehillah_sanhedrin_effects.txt'))

    def test_generated_files_are_current(self):
        for path, text in (('common/script_values/kehillah_budget_values.txt', budget.values()),
                           ('common/scripted_guis/kehillah_budget_gui.txt', budget.scripted_guis()),
                           ('gui/kehillah_budget.gui', budget.gui()),
                           ('localization/english/kehillah_budget_panel_l_english.yml', budget.localization())):
            self.assertEqual(read(path).replace('\r\n', '\n'), text, path)

    def test_the_budgets_are_set_in_the_treasury_budget_window(self):
        ours = read('gui/window_treasury_budget_change.gui')
        kehillah = "GetPlayer.GetGovernment.HasGovernmentFlag( 'government_is_kehillah' )"
        self.assertIn('kehillah_budget_window_body = {', ours)
        self.assertEqual((ours.count(f'visible = "[{kehillah}]"'), ours.count(f'visible = "[Not( {kehillah} )]"')), (1, 1))
        panel, window = read('gui/kehillah_budget.gui').split(' type kehillah_budget_window_body')
        self.assertNotIn('Execute', panel)
        self.assertIn("'treasury_budget_change'", panel)
        self.assertEqual(window.count('.Execute('), len(PILLARS) * len(KEYS))
        self.assertNotIn('DomicileWindow', window)
        self.assertIn('kehillah_budget.gui = kehillah_budget_window', read('gui/scripted_widgets/kehillah_scripted_widgets.txt'))

    def test_every_text_and_value_exists(self):
        loc = read('localization/english/kehillah_treasury_budget_l_english.yml') + read('localization/english/kehillah_budget_panel_l_english.yml')
        keys = re.findall(r'(?m)^ ([\w.]+):', loc)
        self.assertEqual(len(keys), len(set(keys)))
        used = set(re.findall(r'(?:desc|name|title|custom_tooltip) = (kehillah_budget\.[\w.]+)', read('events/kehillah_treasury_budget_events.txt')))
        used |= set(re.findall(r'(?:text|tooltip) = "(kehillah_budget_\w+)"', read('gui/kehillah_budget.gui')))
        used |= set(re.findall(r'\$(kehillah_budget_\w+)\$', loc))
        used |= set(re.findall(r'(?m)^(kehillah_budget_\w+) = \{', read('common/opinion_modifiers/kehillah_budget_opinions.txt')))
        self.assertEqual(sorted(used - set(keys)), [])
        self.assertGreater(len(used), 50)
        texts = (loc + read('events/kehillah_budget_debug_events.txt')
                 + read('localization/english/kehillah_employment_l_english.yml'))
        shown = set(re.findall(r"ScriptValue\('(kehillah_budget_\w+)'\)", texts))
        # The window reads kept figures, each named after its value (kehillah_economy_figures.py).
        shown |= {f'{v}_value' for v in re.findall(r"Var\('(kehillah_budget_\w+)_kept'\)", texts)}
        self.assertEqual(sorted(v for v in shown if not re.search(rf'(?m)^{v} = ', VALUES)), [])
        self.assertGreater(len(shown), 40)


if __name__ == '__main__':
    unittest.main()
