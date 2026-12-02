"""Contract and accounting checks for the generated experimental employment path.
Run: python -X utf8 -m unittest scripts/test_kehillah_employment.py
"""
import hashlib
import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import kehillah_employment as gen


def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')


def body(text, key):
    f = gen.span(text, key)
    assert f, key
    return text[f[1]:f[2]]


def settle(cash, workers, adults, gross, care=0):
    """Independent ledger oracle using the actual runtime constants."""
    wage = .04 * workers * 3
    upkeep = min(max(cash, 0), .01 * adults * 3)
    cash -= upkeep
    funding = min(1, max(cash, 0) / wage) if wage else 1
    paid = wage * funding
    cash -= paid
    need = .02 * (adults - workers + workers * (1 - funding)) * (1 - min(.5, care / 200))
    giving_due = max(need, .1 * max(0, gross - paid / 3 - .01 * adults)) * 3
    giving = min(giving_due, max(cash, 0))
    cash -= giving
    return cash, paid, upkeep, giving, funding


class EmploymentContracts(unittest.TestCase):
    def test_catalog_is_all_existing_building_jobs_without_bridges(self):
        self.assertEqual(len(gen.ROLES), 93)  # 65 + 16 trades + 12 specialists (2026-12-01)
        self.assertEqual(len({r['position'] for r in gen.ROLES}), 93)  # 65 + 16 trades + 12 specialists (2026-12-01)
        self.assertEqual(sum(r['kind'] == 'business' for r in gen.ROLES), 42)
        self.assertEqual(sum(r['kind'] == 'office' for r in gen.ROLES), 46)
        self.assertNotIn('treasurer_kehillah_position', {r['position'] for r in gen.ROLES})

    def test_employment_economy_is_always_on(self):
        # 2026-12-01 (Daniel): the experimental game rule is removed.
        self.assertFalse((ROOT/'common/game_rules/kehillah_employment_game_rules.txt').exists())
        self.assertIn('kehillah_employment_enabled_trigger = { always = yes }', read('common/scripted_triggers/kehillah_employment_triggers.txt'))

    def test_every_native_role_has_complete_one_job_limit_and_legacy_aptitude(self):
        text = '\n'.join(p.read_text(encoding='utf-8-sig') for p in (ROOT/'common/court_positions/types').glob('*.txt'))
        for role in gen.ROLES:
            pos = body(text, role['position'])
            valid = body(pos, 'valid_character')
            for other in gen.ROLES:
                if other != role:
                    self.assertIn('has_court_position = '+other['position'], valid)
            aptitude = body(pos, 'aptitude')
            self.assertIn('# KE_EMP_BRANCH', aptitude)
            self.assertIn('else = {', aptitude)
            self.assertIn('employer.kehillah_employment_productivity_value', aptitude)
            self.assertNotIn('scope:liege.kehillah_employment', aptitude)

    def test_old_salary_and_money_loops_are_guarded_together(self):
        text = read('common/scripted_effects/kehillah_household_economy_effects.txt')
        q = body(text, 'kehillah_household_economy_quarter_effect')
        enabled = body(q, 'if')
        self.assertIn('kehillah_employment_quarter_effect = yes', enabled)
        self.assertNotIn('add_gold', enabled)
        self.assertIn('kehillah_resident_support_settle_effect', body(q, 'else'))
        self.assertNotIn('add_gold', body(body(text, 'kehillah_household_abstract_ventures_effect'), 'if'))

    def test_refresh_has_no_settlement_or_practice(self):
        text = read('common/scripted_effects/kehillah_employment_effects.txt')
        refresh = body(text, 'kehillah_employment_refresh_effect')
        self.assertNotIn('add_gold', refresh)
        self.assertNotIn('practice_effect', refresh)
        q = body(text, 'kehillah_employment_quarter_effect')
        self.assertIn('days = 80', q)
        self.assertIn('kehillah_employment_paid_recently', q)
        self.assertIn('kehillah_employment_practice_effect', q)
        self.assertNotIn('add_gold = kehillah_employment_gold_value', q)

    def test_legacy_character_qualifications_survive(self):
        pos = body(read('common/court_positions/types/kehillah_officers.txt'), 'rosh_yeshiva_kehillah_position')
        self.assertIn('kehillah_ordained_or_karaite_trigger', pos)
        self.assertIn('always = no', body(read('common/court_positions/types/kehillah_officers.txt'), 'treasurer_kehillah_position'))

    def test_every_job_has_one_informational_badge_per_grade_and_own_xp(self):
        mods = read('common/modifiers/kehillah_employment_modifiers.txt')
        vals = read('common/script_values/kehillah_employment_values.txt')
        for r in gen.ROLES:
            for grade in ['novice','experienced','master']:
                badge = body(mods, f'kehillah_employment_{r["id"]}_{grade}')
                self.assertNotIn('gold', badge)
                self.assertNotIn('aptitude', badge)
            self.assertIn(f'kehillah_employment_{r["id"]}_experience_value', vals)
        self.assertNotIn('merchant', mods)

    def test_basis_is_jobs_and_hardship_without_assets_or_duplicated_buildings(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        baseline = body(values, 'kehillah_employment_baseline_value')
        self.assertIn('value = 150', baseline)
        self.assertIn('kehillah_employment_hardship_value', baseline)
        self.assertNotIn('household', baseline)
        self.assertNotIn('building', baseline)
        old = body(read('common/script_values/kehillah_script_values.txt'), 'kehillah_prosperity_baseline_value')
        self.assertEqual(body(old, 'if').count('value = kehillah_employment_baseline_value'), 1)

    def test_people_has_no_household_badge_or_wage_discrimination(self):
        effects = body(read('common/scripted_effects/kehillah_employment_effects.txt'), 'kehillah_employment_refresh_effect')
        self.assertIn('is_adult = yes is_jewish_character_trigger = yes', effects)
        # 2026-12-02 (Daniel): no settling-in grace; old timers are cleared.
        self.assertNotIn('set_variable = { name = kehillah_employment_arrival_grace', effects)
        self.assertNotIn('kehillah_is_baal_bayit', effects)
        pane = read('gui/kehillah_employment.gui')
        # 2026-12-01 side panel: no resident roster; the native picker lists people.
        # 2026-12-02: the Without work list is its own window in window_domicile.gui.
        self.assertEqual(pane.count("GetList('kehillah_employment_people')"), 0)
        self.assertNotIn('KehillahResidentAffiliation', pane)
        for r in gen.ROLES:
            self.assertIn("GetCourtPositionType('"+r['position']+"').OpenAppointWindow", pane)

    def test_scribes_move_without_deleting_original_ids(self):
        new = read('common/domiciles/buildings/kehillah_employment_buildings.txt')
        self.assertIn('previous_building = kehillah_beit_midrash_01', new)
        self.assertIn('previous_building = kehillah_study_sofer_01', new)
        original = read('common/domiciles/buildings/kehillah_domicile_buildings.txt')
        self.assertIn('kehillah_sofer_workshop_01 = {', original)
        self.assertIn('kehillah_copyists_01 = {', original)
        self.assertIn('kehillah_study_sofer_02', body(read('common/scripted_triggers/kehillah_business_triggers.txt'), 'kehillah_business_copyists_built_trigger'))

    def test_first_market_and_study_have_no_affluence_bootstrap_gate(self):
        buildings = read('common/domiciles/buildings/kehillah_domicile_buildings.txt')
        for k in ['kehillah_market_stalls_01', 'kehillah_workshops_01', 'kehillah_beit_midrash_01']:
            self.assertNotIn('kehillah_var_prosperity', body(body(buildings,k), 'can_construct'))

    def test_giving_has_no_affluence_band_and_costs_only_real_cash(self):
        vals = read('common/script_values/kehillah_employment_values.txt')
        for k in ['giving','relief','aid_budget']:
            self.assertNotIn('band_',body(vals,'kehillah_employment_'+k+'_value'))
        effect = body(read('common/scripted_effects/kehillah_employment_effects.txt'),'kehillah_employment_quarter_effect')
        self.assertIn('max = kehillah_employment_available_cash_value',effect)
        # 2026-12-01: ma'aser meets relief first; the treasury covers only the rest.
        self.assertIn('kehillah_employment_giving_value multiply = 3', effect)
        self.assertIn('subtract = kehillah_employment_maaser_value', body(vals, 'kehillah_employment_giving_value'))

    def test_signed_native_income_reconciliation_cannot_apply_both_signs(self):
        text = body(read('common/scripted_effects/kehillah_employment_effects.txt'),'kehillah_employment_income_effect')
        self.assertIn('subtract = kehillah_employment_native_gold_value',text)
        negative, positive = body(text,'if'), body(text,'else')
        self.assertIn('income_minus_1',negative)
        self.assertNotIn('income_plus_',negative)
        self.assertIn('income_plus_1',positive)
        for amount in [-2.345,-.001,0,.001,.245,12.345]:
            remain = int(abs(amount)*1000 + 1e-7)
            reconstructed = 0
            for bit in reversed(gen.BITS):
                if remain >= bit:
                    reconstructed += bit
                    remain -= bit
            self.assertAlmostEqual(math.copysign(reconstructed/1000,amount),amount,places=3)

    def test_accounting_conservation_across_insolvency_and_population(self):
        for cash in [0,.001,.1,1,10,100]:
            for adults in [0,1,5,40]:
                for workers in range(adults+1):
                    end, pay, upkeep, giving, funding = settle(cash,workers,adults,.15*workers)
                    self.assertGreaterEqual(end,-1e-10)
                    # Sum of leader and recipients loses only explicit support sinks.
                    self.assertAlmostEqual(end+pay, cash-upkeep-giving)
                    self.assertLessEqual(funding,1)
                    self.assertGreaterEqual(funding,0)

    def test_improving_productivity_never_reduces_retained_cash_to_escape_giving(self):
        prior = -math.inf
        for gross in [i/100 for i in range(501)]:
            end, *_ = settle(100,20,22,gross)
            # Cash payments cannot fall/rise counterproductively at Affluence thresholds.
            retained = gross*3 - (100-end)
            self.assertGreaterEqual(retained+1e-9,prior)
            prior = retained

    def test_generated_localization_uses_real_ck3_line_break_escape(self):
        text = read('localization/english/kehillah_employment_l_english.yml')
        self.assertNotIn(r'\\n',text)
        self.assertIn(r'\n',text)
        self.assertNotIn('Master Master ',text)

    def test_regeneration_is_idempotent_including_shared_hooks(self):
        paths = [p for p in (ROOT/'common').rglob('*.txt') if 'kehillah' in p.name]
        paths += [ROOT/'gui/kehillah_employment.gui',ROOT/'gui/window_domicile.gui']
        paths += list((ROOT/'localization/english').glob('kehillah*.yml'))
        before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
        gen.generate()
        self.assertEqual([], [str(p.relative_to(ROOT)) for p in paths if before[p] != hashlib.sha256(p.read_bytes()).hexdigest()])

if __name__ == '__main__':
    unittest.main()
