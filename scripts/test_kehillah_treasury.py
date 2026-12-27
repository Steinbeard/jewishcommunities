"""Public/private-account boundaries and Treasury migration invariants."""
import re
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def read(path): return (ROOT/path).read_text(encoding="utf-8-sig")
class Treasury(unittest.TestCase):
    def test_native_split_conserves_income_without_second_salary_payment(self):
        government = read("common/governments/kehillah_government.txt")
        self.assertIn("treasury = yes",government)
        self.assertIn("government_has_treasury",government)
        ratio=float(re.search(r"monthly_treasury_from_non_vassals = ([.0-9]+)",government)[1])
        values=read("common/script_values/kehillah_treasury_values.txt")
        salary=float(re.search(r"kehillah_leader_salary_share = ([.0-9]+)",values)[1])
        public=float(re.search(r"kehillah_treasury_share = ([.0-9]+)",values)[1])
        self.assertEqual(ratio,public)
        self.assertAlmostEqual(public+salary,1)
        for gross in [0,.001,.1,1,10,1000]:
            self.assertAlmostEqual(gross*public+gross*salary,gross)
        self.assertNotIn("government_uses_salary_budget",government)
    def test_payroll_and_relief_select_treasury_not_private_gold(self):
        values=read("scripts/templates/kehillah_employment_values.txt")
        self.assertIn("kehillah_employment_available_cash_value = { value = kehillah_communal_funds_value }",values)
        helper=read("common/scripted_effects/kehillah_treasury_effects.txt")
        self.assertIn("has_treasury = yes } remove_treasury = $AMOUNT$",helper)
        self.assertIn("else = { remove_short_term_gold = $AMOUNT$ }",helper)
        self.assertIn("limit = { $AMOUNT$ > 0 }",helper)
        for cash in [0,.001,.05,1,100]:
            for upkeep,wages,relief in [(0,0,0),(.1,.4,.2),(1,2,5)]:
                # 2026-12-27: all bills are cut by one share (pillar budgets).
                total=upkeep+wages+relief
                share=min(1,cash/total) if total>cash else 1
                paid=[due*share for due in [upkeep,wages,relief]]
                rest=cash-sum(paid)
                self.assertGreaterEqual(rest,-1e-10)
                self.assertAlmostEqual(rest+sum(paid),cash)
    def test_quarter_buildings_and_community_costs_use_public_currency(self):
        for path in (ROOT/"common/domiciles/buildings").glob("kehillah*.txt"):
            self.assertNotRegex(path.read_text(encoding="utf-8-sig"),r"(?m)^\s*gold = ")
        tribute=read("common/script_values/kehillah_tribute_values.txt")
        self.assertIn("value = monthly_character_treasury_income",tribute)
        self.assertIn("kehillah_communal_funds_value < kehillah_tribute_quarter_due_value",tribute)
    def test_start_budget_preserves_total_and_never_sweeps_existing_gold(self):
        helper=read("common/scripted_effects/kehillah_treasury_effects.txt")
        self.assertIn("value = $AMOUNT$ max = 25",helper)
        self.assertIn("value = $AMOUNT$ subtract = 25",helper)
        self.assertNotIn("pay_gold_to_treasury",helper.split("kehillah_starting_communal_funds_effect = {",1)[1].split("kehillah_pay_communal_funds_effect = {",1)[0])
        for start in [0,5,25,30,60,120,130]:
            self.assertEqual(min(start,25)+max(start-25,0),start)
    def test_income_refresh_follows_title_without_settling_twice(self):
        hooks=read("common/on_action/kehillah_treasury_on_actions.txt")
        self.assertIn("on_title_gain",hooks)
        self.assertIn("scope:title = { is_kehillah_title_trigger = yes }",hooks)
        self.assertNotIn("on_game_start",hooks)
        self.assertEqual(hooks.count("id = kehillah_treasury.1 days = 2"),1)
        event=read("events/kehillah_treasury_events.txt")
        self.assertIn("kehillah_business_refresh_effect = yes",event)
        for effect in ["add_gold =", "add_treasury =", "kehillah_employment_quarter_effect =", "kehillah_employment_practice_effect ="]:
            self.assertNotIn(effect,event)
    def test_trade_worker_earnings_stay_private(self):
        effects=read("common/scripted_effects/kehillah_employment_effects.txt")
        self.assertIn("add_gold = { value = scope:ke_employer.kehillah_employment_market_household_value multiply = 3 }",effects)
    def test_new_public_institutions_keep_gates_payments_and_refunds_in_one_account(self):
        dues=read("common/script_values/kehillah_exilarch_values.txt").split("kehillah_exilarch_dues_value = {",1)[1].split("# Stability",1)[0]
        self.assertIn("value = kehillah_communal_native_income_value",dues)
        self.assertGreater(dues.index("max = kehillah_communal_funds_value"),dues.index("round = yes"))
        effects=read("common/scripted_effects/kehillah_exilarch_effects.txt")
        self.assertIn("TARGET = scope:kehillah_exilarch_lord AMOUNT = scope:kehillah_exilarch_these_dues",effects)
        self.assertIn("kehillah_receive_communal_funds_effect = { AMOUNT = var:kehillah_exilarch_restore_paid }",effects)
        events=read("events/kehillah_exilarch_events.txt")
        self.assertNotIn("add_gold = var:kehillah_exilarch_restore_paid",events)
        self.assertIn("kehillah_communal_funds_value >= kehillah_exilarch_installation_gold_value",events)
        self.assertIn("kehillah_spend_communal_funds_effect = { AMOUNT = kehillah_exilarch_installation_gold_value }",events)
        # 2026-12-15: Proclaim and Restore a Gaonate retired (learning
        # journeys 14.11); a Gaonate is recognised by name, with no price.
        academy=read("common/decisions/kehillah_academy_decisions.txt")
        self.assertNotIn("kehillah_create_gaonate_decision = {",academy)
        self.assertNotIn("kehillah_restore_gaonate_decision = {",academy)
        kallah=read("common/activities/activity_types/kehillah_kallah.txt")
        self.assertIn("treasury_or_gold = {",kallah)
        self.assertIn("treasury_or_gold = kehillah_kallah_gold_cost_value",kallah)
        # 2026-12-24: an AI Gaon gives what the community has, up to the price;
        # no AI community ever saved the whole of it. A player still pays in full.
        effects=read("common/scripted_effects/kehillah_kallah_effects.txt")
        self.assertIn("kehillah_spend_communal_funds_effect = { AMOUNT = kehillah_kallah_ai_pays_value }",effects)
        self.assertNotIn("AMOUNT = kehillah_kallah_gold_cost_value",effects)
        self.assertIn("max = kehillah_communal_funds_value",read("common/script_values/kehillah_kallah_values.txt"))
if __name__ == "__main__": unittest.main()
