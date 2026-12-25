"""Execute the production financial effects with native currency operations stubbed.

This checks script arithmetic and closure ordering, not CK3's contract/travel engine.
"""
import itertools
import re
import sys
import unittest
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from kehillah_employment import span


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def body(text, key):
    found = span(text, key)
    assert found, key
    return text[found[1]:found[2]]


def parse(text):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|#[^\n]*|\?=|>=|<=|[{}=<>]|[^\s{}=<>]+', text)
    tokens = [t for t in tokens if not t.startswith('#')]
    index = 0

    def block():
        nonlocal index
        result = []
        while index < len(tokens) and tokens[index] != '}':
            key, op = tokens[index:index + 2]
            index += 2
            value = tokens[index]
            index += 1
            if value == '{':
                value = block()
                assert tokens[index] == '}'
                index += 1
            elif value.startswith('"'):
                value = value[1:-1]
            result.append((key, op, value))
        return result

    return block()


@dataclass(eq=False)
class Object:
    wallet: float = 0
    variables: dict = field(default_factory=dict)
    holder: object = None
    is_alive: bool = True


class Finance:
    def __init__(self):
        self.env = {}
        self.price = 0
        self.invalidations = 0
        self.functions = {}
        effects = read('common/scripted_effects/kehillah_book_contract_effects.txt')
        stock = read('common/scripted_effects/kehillah_book_contract_stock_effects.txt')
        for key in ['kehillah_bc_refund_close_effect', 'kehillah_bc_clear_job_effect', 'kehillah_bc_settle_visit_effect']:
            self.functions[key] = parse(body(effects, key))
        self.functions['kehillah_bc_pay_effect'] = parse(body(stock, 'kehillah_bc_pay_effect').replace('$N$', '1'))
        values = read('common/script_values/kehillah_book_contract_values.txt')
        self.values = {'kehillah_bc_finders_fee': parse(body(values, 'kehillah_bc_finders_fee'))}
        buy = body(read('common/scripted_effects/kehillah_book_merchant_effects.txt'), 'kehillah_bm_buy_effect')
        self.seller_credit = parse(body(body(buy, 'hidden_effect'), 'scope:kehillah_bm_dealer'))

    def value(self, value, current, previous=None):
        if isinstance(value, list):
            result = 0
            for key, _, arg in value:
                v = self.value(arg, current, previous)
                if key == 'value': result = v
                elif key == 'add': result += v
                elif key == 'subtract': result -= v
                elif key == 'multiply': result *= v
                elif key == 'max': result = min(result, v)
                elif key == 'min': result = max(result, v)
                elif key == 'round': result = round(result)
                else: raise AssertionError(key)
            return result
        if value in ['yes', 'no']: return value == 'yes'
        try: return float(value)
        except (TypeError, ValueError): pass
        if value == 'this': return current
        if value == 'prev': return previous
        if value in self.values: return self.value(self.values[value], current, previous)
        if value.startswith('kehillah_bm_price_'): return self.price
        parts = value.split('.')
        target = current
        for part in parts:
            if part.startswith('var:'): target = target.variables.get(part[4:]) if target else None
            elif part.startswith('scope:'): target = self.env.get(part[6:])
            elif part == 'prev': target = previous
            else: target = getattr(target, part, None)
        return target

    def condition(self, block, current, previous=None):
        checks = []
        for key, op, value in block:
            if key == 'NOT': result = not self.condition(value, current, previous)
            elif key == 'OR': result = any(self.condition([item], current, previous) for item in value)
            elif key == 'AND': result = self.condition(value, current, previous)
            elif key == 'has_variable': result = value in current.variables
            elif key == 'exists': result = self.value(value, current, previous) is not None
            elif isinstance(value, list):
                target = self.value(key, current, previous)
                result = target is not None and self.condition(value, target, current)
            else:
                left, right = self.value(key, current, previous), self.value(value, current, previous)
                result = {'=': lambda: left == right, '>': lambda: left > right,
                          '>=': lambda: left >= right, '<=': lambda: left <= right,
                          '?=': lambda: left is not None and left == right}[op]()
            checks.append(result)
        return all(checks)

    def run(self, block, current, previous=None):
        matched = False
        for key, op, arg in block:
            if key in ['if', 'else_if', 'else']:
                limit = next((value for name, _, value in arg if name == 'limit'), [])
                eligible = key == 'if' or not matched
                if key == 'if': matched = False
                if eligible and self.condition(limit, current, previous):
                    self.run([v for v in arg if v[0] != 'limit'], current, previous)
                    matched = True
            elif key == 'save_scope_as': self.env[arg] = current
            elif key == 'clear_saved_scope': self.env.pop(arg, None)
            elif key == 'save_scope_value_as':
                args = {k: v for k, _, v in arg}
                self.env[args['name']] = self.value(args['value'], current, previous)
            elif key in ['set_variable', 'change_variable']:
                if isinstance(arg, str): current.variables[arg] = True; continue
                args = {k: v for k, _, v in arg}
                if 'value' in args: current.variables[args['name']] = self.value(args['value'], current, previous)
                elif 'subtract' in args: current.variables[args['name']] -= self.value(args['subtract'], current, previous)
                elif 'add' in args: current.variables[args['name']] += self.value(args['add'], current, previous)
            elif key == 'remove_variable': current.variables.pop(arg, None)
            elif key == 'clear_variable_list': current.variables[arg] = []
            elif key == 'every_in_list':
                args = {k: v for k, _, v in arg}
                for item in list(current.variables.get(args['variable'], [])):
                    self.run([v for v in arg if v[0] != 'variable'], item, current)
            elif key == 'hidden_effect': self.run(arg, current, previous)
            elif key in self.functions: self.run(self.functions[key], current, previous)
            elif key in ['kehillah_spend_communal_funds_effect', 'kehillah_receive_communal_funds_effect']:
                amount = self.value(dict((k, v) for k, _, v in arg)['AMOUNT'], current, previous)
                current.wallet += amount * (-1 if key.startswith('kehillah_spend') else 1)
            elif key == 'add_gold': current.wallet += self.value(arg, current, previous)
            elif key == 'invalidate_contract':
                # Cancellation callbacks must see closure before running.
                assert not self.library.variables.get('kehillah_bm_request_pending')
                self.invalidations += 1
            elif key in ['custom_tooltip', 'remove_list_global_variable', 'complete_task_contract']:
                pass  # Native interface/contract boundaries do not move currency here.
            elif key.startswith(('scope:', 'var:')) or key == 'holder':
                target = self.value(key, current, previous)
                if target is not None: self.run(arg, target, current)
            else: raise AssertionError(key)


class BookContractFinance(unittest.TestCase):
    def setup_case(self, public=100, escrow=100, budget=100):
        f = Finance()
        buyer, seller, contract = Object(public), Object(10), Object()
        library = Object(variables={
            'kehillah_bm_request_pending': True, 'kehillah_bc_phase': 3,
            'kehillah_bc_escrow': escrow, 'kehillah_bc_budget': budget, 'kehillah_bc_spent': 0,
            'kehillah_bc_taker': seller, 'kehillah_bc_contract': contract,
            'kehillah_bc_inspector': buyer, 'kehillah_bc_offers': [],
        }, holder=buyer)
        buyer.variables.update({'kehillah_bc_delivery': True, 'kehillah_bm_library': library})
        f.env['kehillah_bm_dealer'] = seller
        f.library = library
        return f, buyer, seller, library

    def test_fee_search_refusal_has_no_second_fee(self):
        f, buyer, seller, lib = self.setup_case(public=95, escrow=0, budget=5)
        lib.variables['kehillah_bc_fee_search'] = True
        f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
        self.assertEqual(buyer.wallet, 95)
        self.assertEqual(seller.wallet, 10)

    def test_real_payment_script_conserves_funds_across_escrow_and_extra(self):
        for public, escrow, price in itertools.product([0, 20, 1000], [0, 1, 40, 100], [1, 25, 100, 175]):
            if price > public + escrow: continue
            with self.subTest(public=public, escrow=escrow, price=price):
                f, buyer, seller, lib = self.setup_case(public, escrow)
                before = buyer.wallet + seller.wallet + escrow
                f.price = price
                f.env['kehillah_bm_bought_price'] = price
                f.run(f.functions['kehillah_bc_pay_effect'], buyer)
                f.run(f.seller_credit, seller)
                self.assertGreaterEqual(buyer.wallet, 0)
                self.assertGreaterEqual(lib.variables['kehillah_bc_escrow'], 0)
                self.assertEqual(buyer.wallet + seller.wallet + lib.variables['kehillah_bc_escrow'], before)
                f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
                self.assertEqual(buyer.wallet + seller.wallet, before)
                self.assertEqual(buyer.wallet, public + escrow - price)
                f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
                self.assertEqual(buyer.wallet + seller.wallet, before)

    def test_declining_delivery_pays_fee_once_but_fallback_refunds_in_full(self):
        for fallback in [False, True]:
            f, buyer, seller, lib = self.setup_case()
            if fallback: lib.variables['kehillah_bc_fallback'] = True
            f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
            self.assertEqual(seller.wallet, 10 if fallback else 15)
            self.assertEqual(buyer.wallet, 200 if fallback else 195)
            f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
            self.assertEqual(buyer.wallet + seller.wallet, 210)

    def test_cancellation_refunds_current_owner_before_invalidation(self):
        f, buyer, seller, lib = self.setup_case()
        successor = Object(7)
        lib.holder = successor
        lib.variables['kehillah_bc_offers'] = [Object(), Object()]
        f.run(f.functions['kehillah_bc_refund_close_effect'], lib)
        self.assertEqual(successor.wallet, 107)
        self.assertEqual(buyer.wallet, 100)
        self.assertEqual(f.invalidations, 3)
        f.run(f.functions['kehillah_bc_refund_close_effect'], lib)
        self.assertEqual(successor.wallet, 107)

    def test_dead_seller_and_empty_supply_do_not_consume_a_finders_fee(self):
        for empty in [False, True]:
            f, buyer, seller, lib = self.setup_case()
            if empty:
                lib.variables['kehillah_bc_no_finders_fee'] = True
            else:
                seller.is_alive = False
            f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
            self.assertEqual(seller.wallet, 10)
            self.assertEqual(buyer.wallet, 200)

    def test_generated_contracts_and_async_identity_guards_are_complete(self):
        import kehillah_book_contracts as generator
        from kehillah_open_book import other_rules
        from unittest.mock import patch
        written = {}
        with patch.object(generator, 'write', side_effect=lambda path, text: written.update({path: '\n'.join(line.rstrip() for line in text.strip().splitlines()) + '\n'})):
            generator.generate()
        for path, text in written.items():
            self.assertEqual(*other_rules(text, read(path), path), path)
        triggers = read('common/scripted_triggers/kehillah_book_contract_triggers.txt')
        guard = body(triggers, 'kehillah_bc_job_callback_current_trigger')
        self.assertIn('var:kehillah_bc_job_library = scope:kehillah_bc_job_event_library', guard)
        self.assertIn('var:kehillah_bc_job_serial = scope:kehillah_bc_job_event_serial', guard)
        events = read('events/kehillah_book_contract_events.txt')
        for number in [100, 101, 105, 106, 107]:
            self.assertIn('kehillah_bc_job_callback_current_trigger = yes', body(events, 'kehillah_book_contract.' + str(number)))
        contract = read('common/task_contracts/kehillah_book_contracts.txt')
        self.assertIn('travel = yes', contract)
        self.assertIn('weight = { value = 0 }', contract)
        self.assertNotIn('add_gold', contract)  # payment is made by actual purchases, never a second native reward
        values = read('common/script_values/kehillah_book_merchant_generated_values.txt')
        loc = read('common/customizable_localization/kehillah_book_merchant_custom_loc.txt')
        for number in range(1, 5):
            self.assertIn('kehillah_bm_price_' + str(number) + '_value = {', values)
            self.assertIn('KehillahBmWorkName' + str(number) + ' = {', loc)

    def test_options_never_post_a_search_themselves(self):
        # An option's tooltip runs the whole option every frame; posting there floods error.log.
        for path, key, leanings in [('events/kehillah_book_contract_events.txt', 'kehillah_book_contract.11', [0, 1, 3]),
                                    ('events/kehillah_study_guidance_events.txt', 'kehillah_study_guidance.0002', [4])]:
            event = body(read(path), key)
            self.assertNotIn('kehillah_bc_post_effect', event)
            self.assertEqual(event.count('trigger_event = kehillah_book_contract.13'), len(leanings))
            for leaning in leanings:
                self.assertIn(f'name = kehillah_bc_chosen_leaning value = {leaning} }}', event)
        # The named book is a flag, which save_scope_value_as turns into a number.
        self.assertIn('var:kehillah_study_guidance_confirm_work = { save_scope_as = kehillah_bc_requested_work }', event)
        post = body(read('events/kehillah_book_contract_events.txt'), 'kehillah_book_contract.13')
        self.assertIn('hidden = yes', post)
        self.assertIn('LEANING = scope:kehillah_bc_chosen_leaning', post)

    def test_unclaimed_refund_is_retained_and_dead_taker_is_not_paid(self):
        f, buyer, seller, lib = self.setup_case()
        lib.holder = None
        f.run(f.functions['kehillah_bc_refund_close_effect'], lib)
        self.assertEqual(lib.variables['kehillah_bc_escrow'], 100)
        self.assertEqual(lib.variables['kehillah_bc_phase'], 5)
        lib.holder = buyer
        seller.is_alive = False
        f.run(f.functions['kehillah_bc_settle_visit_effect'], buyer)
        self.assertEqual(seller.wallet, 10)
        f.run(f.functions['kehillah_bc_refund_close_effect'], lib)
        self.assertEqual(buyer.wallet, 200)


if __name__ == '__main__':
    unittest.main()
