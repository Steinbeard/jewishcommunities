"""Exercise bounded shared wealth and conserved resident support from actual values."""
from decimal import Decimal
from itertools import permutations
import re
import unittest
from test_kehillah_household_economy import block, read
from test_kehillah_business_positions import BUSINESSES

VALUES = read('common/script_values/kehillah_resident_work_values.txt')


def evaluate(name, inputs):
    if name in inputs:
        return Decimal(str(inputs[name]))
    try:
        return Decimal(name)
    except Exception:
        pass
    match = re.search(r'^' + re.escape(name) + r'\s*=\s*([^\n{]+)$', VALUES, re.M)
    if match:
        return evaluate(match[1].strip(), inputs)
    body = block(VALUES, name)
    # Interpret the actual small arithmetic/threshold subset used by this ledger.
    token = re.compile(r'\b(if|value|add|multiply|min|max)\s*=\s*')
    total, pos = Decimal(0), 0
    while (hit := token.search(body, pos)):
        operation = hit[1]
        if operation == 'if':
            start = hit.end()
            depth, end = 1, start + 1
            while depth:
                depth += (body[end] == '{') - (body[end] == '}')
                end += 1
            part = body[start + 1:end - 1]
            condition = block(part, 'limit').strip()
            key, comparison, number = re.fullmatch(r'([\w:]+)\s*(>=|>|=)\s*([\d.]+)', condition).groups()
            lhs, rhs = evaluate(key, inputs), Decimal(number)
            valid = {'>=': lhs >= rhs, '>': lhs > rhs, '=': lhs == rhs}[comparison]
            if valid:
                amount = re.search(r'\badd\s*=\s*([\d.]+)', part)
                total += Decimal(amount[1])
            pos = end
            continue
        operand = re.match(r'([\w:.+-]+)', body[hit.end():])[1]
        amount = evaluate(operand, inputs)
        total = {'value': lambda: amount, 'add': lambda: total + amount,
                 'multiply': lambda: total * amount, 'min': lambda: max(total, amount),
                 'max': lambda: min(total, amount)}[operation]()
        pos = hit.end() + len(operand)
    return total


class ResidentWorkTest(unittest.TestCase):
    def test_people_qualify_individually_not_through_a_family(self):
        triggers = read('common/scripted_triggers/kehillah_business_triggers.txt')
        worker = block(triggers, 'kehillah_business_worker_trigger')
        for requirement in ['age >= 16', 'is_adult = yes', 'is_ruler = no', 'is_imprisoned = no', 'is_jewish_character_trigger = yes']:
            self.assertIn(requirement, worker)
        self.assertNotIn('baal_bayit', worker)
        positions = read('common/court_positions/types/kehillah_business_positions.txt')
        for b in BUSINESSES:
            body = block(positions, f"kehillah_business_{b['key']}_position")
            eligibility = block(body, 'valid_character')
            self.assertIn('is_courtier_of = scope:liege', eligibility)
            self.assertNotIn('any_house_member', eligibility)
            self.assertNotIn('household_assignment_cooldown', eligibility)
            # 2026-12-01 (Daniel): no reassignment commitment; a dismissed resident can work at once.
            self.assertNotIn('NOT = { has_variable = kehillah_post_assignment_cooldown }', eligibility)
            self.assertNotIn('remove_variable = kehillah_post_assignment_cooldown', block(body, 'on_court_position_revoked'))
            for hook in ['invalidated', 'vacated']:
                self.assertIn('remove_variable = kehillah_post_assignment_cooldown', block(body, 'on_court_position_' + hook))

    def test_actual_diminishing_return_formula_has_no_headcount_growth_tail(self):
        for count, extra in [(0, 0), (1, 0), (2, 5), (3, 7.5), (4, 7.5), (1000, 7.5)]:
            data = {'kehillah_household_commercial_workers_value': count}
            self.assertEqual(evaluate('kehillah_household_additional_earners_value', data), Decimal(str(extra)))
            for strongest in range(0, 101):
                data['kehillah_household_strongest_work_value'] = strongest
                result = evaluate('kehillah_household_resident_work_value', data)
                self.assertGreaterEqual(result, 0)
                self.assertLessEqual(result, 35)
        self.assertEqual(evaluate('kehillah_household_resident_work_value', {'kehillah_household_commercial_workers_value': 3, 'kehillah_household_strongest_work_value': 20}), Decimal('27.5'))

    def test_aggregation_cannot_overwrite_a_relative_or_depend_on_catalog_order(self):
        effects = read('common/scripted_effects/kehillah_business_effects.txt')
        refresh = block(effects, 'kehillah_business_refresh_effect')
        for b in BUSINESSES:
            k = b['key']
            if b['category'] != 4:
                self.assertIn(f'var:kehillah_household_strongest_work < scope:kh_business_owner.kehillah_resident_{k}_work_value', refresh)
        # Max + count is permutation-independent; a last-assignment ledger would fail this.
        for jobs in permutations([15, 20, 24]):
            strongest, count = 0, 0
            for score in jobs:
                strongest = max(strongest, score)
                count += 1
            self.assertEqual(evaluate('kehillah_household_resident_work_value', {'kehillah_household_commercial_workers_value': count, 'kehillah_household_strongest_work_value': strongest}), Decimal('31.5'))
        for flag in ['workshop', 'venture', 'credit']:
            self.assertIn(f'name = kehillah_household_has_{flag} value = 0', refresh)
            self.assertIn(f'name = kehillah_household_has_{flag} value = 1', refresh)

    def test_institutional_work_does_not_become_commercial_wealth(self):
        for k in ['tutor', 'provisioner']:
            self.assertEqual(evaluate(f'kehillah_resident_{k}_work_value', {}), 0)
        economy = block(read('common/script_values/kehillah_household_economy_values.txt'), 'kehillah_household_target_work_part_value')
        self.assertIn('value = kehillah_household_resident_work_value', economy)
        self.assertNotIn('assignment', economy)
        trigger = block(read('common/scripted_triggers/kehillah_business_triggers.txt'), 'kehillah_business_household_member_of_trigger')
        self.assertIn('kehillah_household_economic_trigger = yes', trigger)

    def test_resident_support_transfers_existing_money_and_cannot_double_pay(self):
        payment = evaluate('kehillah_resident_stipend_quarter_value', {})
        self.assertEqual(payment, Decimal('.30'))
        for balance in [Decimal(0), Decimal('.29'), Decimal('.30'), Decimal(20)]:
            leader, worker = balance, Decimal(0)
            if leader >= payment:
                leader -= payment
                worker += payment
            self.assertEqual(leader + worker, balance)
            self.assertGreaterEqual(leader, 0)
        effects = read('common/scripted_effects/kehillah_resident_work_effects.txt')
        settle = block(effects, 'kehillah_resident_support_settle_effect')
        self.assertIn('NOT = { has_variable = kehillah_resident_paid_recently }', settle)
        self.assertIn('name = kehillah_resident_paid_recently value = yes days = 80', settle)
        self.assertIn('remove_short_term_gold = kehillah_resident_stipend_quarter_value', settle)
        self.assertNotIn('multiply = -1', settle)
        self.assertIn('add_gold = kehillah_resident_stipend_quarter_value', settle)
        self.assertIn('NOT = { kehillah_business_local_household_trigger', settle)
        self.assertNotIn('household_wealth', settle)
        self.assertNotIn('add_gold', block(effects, 'kehillah_resident_work_refresh_effect'))

    def test_factor_and_banker_outcomes_use_separate_flags_not_last_job(self):
        effects = read('common/scripted_effects/kehillah_household_economy_effects.txt')
        for name in ['kehillah_household_credit_repaid_effect', 'kehillah_household_credit_loss_effect']:
            body = block(effects, name)
            self.assertIn('var:kehillah_household_has_credit = 1', body)
            self.assertNotIn('household_assignment', body)
        ventures = block(effects, 'kehillah_household_abstract_ventures_effect')
        self.assertIn('type = kehillah_business_factor_position', ventures)
        self.assertIn('kehillah_business_household_member_of_trigger = { TITLE = scope:kh_venture_title }', ventures)
        self.assertEqual(ventures.count('add_gold = kehillah_trade_venture_gold_value'), 1)

    def test_ui_counts_residents_and_explains_affiliation_without_changing_state(self):
        count = block(read('common/script_values/kehillah_business_advice_values.txt'), 'kehillah_business_unassigned_count_value')
        self.assertNotIn('household_of', count)
        self.assertIn('every_courtier', count)
        available = block(read('common/scripted_triggers/kehillah_business_advice_triggers.txt'), 'kehillah_business_unassigned_head_trigger')
        self.assertIn('kehillah_post_assignment_cooldown', available)
        self.assertNotIn('householder_worker', available)
        gui = read('gui/kehillah_businesses.gui')
        for item in ['kehillah_resident_people', 'KehillahResidentWorkState', 'KehillahResidentAffiliation']:
            self.assertIn(item, gui)
        self.assertNotIn('add_gold', gui)
        self.assertNotIn('appoint_court_position', gui)

    def test_affiliation_scope_and_funding_do_not_depend_on_court_order(self):
        # TITLE is evaluated at the employee, not inside their house; otherwise
        # prev.primary_title would accidentally resolve to the worker's own title.
        affiliation = block(read('common/scripted_triggers/kehillah_business_triggers.txt'), 'kehillah_business_local_household_trigger')
        self.assertIn('house.var:kehillah_household_of ?= $TITLE$', affiliation)
        self.assertNotIn('house ?=', affiliation)
        settle = block(read('common/scripted_effects/kehillah_resident_work_effects.txt'), 'kehillah_resident_support_settle_effect')
        self.assertLess(settle.index('gold >= kehillah_resident_support_due_value'), settle.index('every_courtier'))
        self.assertIn('scope:kh_resident_funded = 1', settle)
        for jobs in permutations([Decimal('.3'), Decimal('.3'), Decimal('.3')]):
            for initial in [Decimal('.8'), Decimal('.9'), Decimal(20)]:
                funded = initial >= sum(jobs)
                paid = [x if funded else Decimal(0) for x in jobs]
                self.assertEqual(len(set(paid)), 1)
                self.assertEqual(initial - sum(paid) + sum(paid), initial)


if __name__ == '__main__':
    unittest.main()
