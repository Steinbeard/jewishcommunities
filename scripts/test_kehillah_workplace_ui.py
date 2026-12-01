"""Source contracts for the workplace manager and its generated numeric values."""
from decimal import Decimal
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import kehillah_employment as employment
from kehillah_workplace_ui import build, group_roles


class WorkplaceUI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ui = build(employment.ROLES)

    def test_all_jobs_have_exactly_one_real_workplace(self):
        groups = group_roles(employment.ROLES)
        ids = [r['id'] for members in groups.values() for r in members]
        self.assertEqual(len(ids),65)
        self.assertEqual(len(set(ids)),65)
        mapping = {r['id']: k for k, members in groups.items() for r in members}
        for role, group in [('sofer','study'),('copyists','study'),('shochet','market'),
                            ('dyers','craft'),('chirographer','bankers'),('gabbai_tzedakah','care')]:
            self.assertEqual(mapping[role],group)

    def test_native_occupied_controls_are_bounded_and_not_replaced_with_custom_money_effects(self):
        text = self.ui['gui']
        self.assertEqual(text.count('size = { 346 38 }'),65)
        self.assertEqual(text.count('[CourtPosition.OpenReplaceWindow]'),65)
        self.assertEqual(text.count('[CourtPosition.OpenRevokeConfirmation]'),65)
        self.assertEqual(text.count('.OpenAppointWindow('),65)
        self.assertNotIn('add_gold',text)
        self.assertNotIn('.Execute(',text)

    def test_vacant_output_is_a_potential_return_not_zero_staffed_income(self):
        loc = self.ui['loc']
        self.assertIn('output_potential_value',loc['kehillah_wp_dyers_return'])
        self.assertIn('before aptitude and supplies',loc['kehillah_wp_market_base_income'])
        self.assertIn('kehillah_wp_market_base_income_value',loc['kehillah_wp_market_base_income'])
        self.assertIn('kehillah_employment_market_gold_value',loc['kehillah_wp_market_actual_income'])
        self.assertEqual(loc['kehillah_wp_tutor_return'],'Learning & Greatness')
        self.assertEqual(loc['kehillah_wp_provisioner_return'],'Care & Stability')

    def test_selection_folds_and_navigation_do_not_change_the_save_economy(self):
        text = self.ui['gui']
        self.assertIn("GetVariableSystem.Set('kehillah_wp_selected'",text)
        self.assertIn("GetVariableSystem.Toggle('kehillah_wp_fold_",text)
        self.assertNotIn('set_variable =',text)
        self.assertNotIn('trigger_event =',text)
        self.assertIn("GetVariableSystem.Clear('kehillah_households_panel_open')",text)

    def test_vacant_groups_precede_fully_staffed_groups_and_rows(self):
        text = self.ui['gui']
        self.assertLess(text.index("kehillah_wp_market_vacant'"),text.index("kehillah_wp_market_staffed'"))
        self.assertIn('kehillah_wp_market_vacancies_value > 0',self.ui['guis'])
        self.assertIn('kehillah_wp_market_vacancies_value = 0',self.ui['guis'])

    def test_experience_is_read_from_the_selected_person(self):
        for role in employment.ROLES:
            k = role['id']
            self.assertIn('Character.MakeScope.ScriptValue',self.ui['loc']['kehillah_wp_'+k+'_experience'])
            self.assertIn('kehillah_employment_'+k+'_experience_value',self.ui['custom'])
        self.assertIn('kehillah_wp_commitment',self.ui['custom'])
        self.assertNotIn('KehillahResidentAffiliation',self.ui['gui'])

    def test_wide_manager_is_gated_separately_from_legacy_window(self):
        text = (ROOT/'gui/window_domicile.gui').read_text(encoding='utf-8-sig')
        wide = text[text.index('name = "kehillah_workplace_window"'):]
        self.assertIn('size = { 1120 690 }',wide)
        self.assertIn('kehillah_employment_visible',wide.split('parentanchor')[0])
        old = text[text.index('name = "kehillah_domicile_households"'):text.index('name = "kehillah_workplace_window"')]
        self.assertIn("Not(GetScriptedGui('kehillah_employment_visible')",old)
        self.assertIn('size = { 600 690 }',old)

    def test_numeric_output_cannot_repeat_the_runtime_parse_failure(self):
        text = (ROOT/'common/script_values/kehillah_employment_values.txt').read_text(encoding='utf-8-sig')
        self.assertFalse(re.search(r'\d+\.\d{7,}',text))
        craft = employment.span(text,'kehillah_employment_supply_craft_value')
        penalties = re.findall(r'subtract = ([\d.]+)',text[craft[1]:craft[2]])
        self.assertEqual(sum(map(Decimal,penalties)),Decimal('0.5'))
        self.assertNotIn('0.15000000000000002',text)

    def test_plan_headers_do_not_collide_with_occupation_descriptions(self):
        loc = self.ui['loc']
        for group in group_roles(employment.ROLES):
            self.assertIn('potential jobs',loc['kehillah_wp_group_'+group+'_plan'])
            self.assertNotIn('Opens:',loc['kehillah_wp_group_'+group+'_plan'])
        for role in employment.ROLES:
            plan = loc['kehillah_wp_'+role['id']+'_plan']
            self.assertIn('Opens:',plan)
            self.assertNotIn('output_potential_value',plan)
        self.assertIn('Silk production',loc['kehillah_wp_silk_weavers_plan'])

    def test_financial_disclosure_has_bounded_rows_and_bottom_padding(self):
        gui = self.ui['gui']
        self.assertIn('size = { 484 356 }',gui)
        self.assertIn('background = { using = Background_Area_Solid }',gui)
        self.assertIn('position = { 20 278 } size = { 438 48 }',gui)
        for line in ['income','wages','upkeep','giving','retained','last','note']:
            self.assertIn('kehillah_wp_money_'+line,gui)
        # Final text ends at326, leaving30 native pixels before the border.
        self.assertLessEqual(278+48+24,356)


if __name__ == '__main__':
    unittest.main()
