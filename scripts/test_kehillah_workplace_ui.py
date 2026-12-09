"""Source contracts for the workplace side panel and its generated numeric values."""
from decimal import Decimal
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import kehillah_employment as employment
from kehillah_workplace_ui import GROUPS, build, group_roles
import kehillah_workplace_ui as ui


class WorkplaceUI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ui = build(employment.ROLES)

    def test_all_jobs_have_exactly_one_real_workplace(self):
        groups = group_roles(employment.ROLES)
        ids = [r['id'] for members in groups.values() for r in members]
        self.assertEqual(len(ids), 93)  # 65 + 16 trades + 12 specialists (2026-12-01)
        self.assertEqual(len(set(ids)), 93)  # 65 + 16 trades + 12 specialists (2026-12-01)
        mapping = {r['id']: k for k, members in groups.items() for r in members}
        for role, group in [('sofer', 'study'), ('copyists', 'study'), ('shochet', 'market'),
                            ('dyers', 'craft'), ('chirographer', 'bankers'), ('gabbai_tzedakah', 'care')]:
            self.assertEqual(mapping[role], group)

    def test_one_fixed_row_per_job_in_building_order(self):
        text = self.ui['gui']
        # A row is never duplicated into vacant/occupied variants that re-sort.
        for role in employment.ROLES:
            self.assertEqual(text.count(f"'kehillah_employment_{role['id']}_visible'"), 1, role['id'])
        order = [text.index(f"'kehillah_wp_{key}_any'") for key in GROUPS]
        self.assertEqual(order, sorted(order))
        self.assertNotIn('_vacant\')', text)
        self.assertNotIn('kehillah_wp_selected', text)

    def test_native_controls_are_bounded_and_use_vanilla_round_buttons(self):
        text = self.ui['gui']
        self.assertEqual(text.count('size = { 66 56 }'), 93)
        self.assertEqual(text.count('[CourtPosition.OpenReplaceWindow]'), 93)
        self.assertEqual(text.count('[CourtPosition.OpenRevokeConfirmation]'), 93)
        self.assertEqual(text.count('.OpenAppointWindow('), 93)
        self.assertEqual(text.count('button_change = {'), 93)
        self.assertEqual(text.count('button_cancel = {'), 93)
        self.assertNotIn('add_gold', text)
        # The only gameplay action is the auto-staffing toggle (2026-12-01).
        self.assertEqual(text.count('.Execute('), text.count("GetScriptedGui('kehillah_employment_auto_staffing').Execute("))

    def test_equal_height_rows_show_each_input_with_market_status(self):
        text = self.ui['gui']
        loc = self.ui['loc']
        self.assertEqual(text.count('size = { 512 74 }'), len(employment.ROLES))
        self.assertEqual(loc['kehillah_wp_dyers_input_0'], 'Fabrics')
        self.assertEqual(loc['kehillah_wp_dyers_input_1'], 'Dyes')
        for color in ('#P', '#color_yellow', '#N'):
            self.assertIn(f'text = "kehillah_wp_dyers_input_1" using = Font_Size_Small default_format = "{color}"', text)
        self.assertIn('GetUnfulfilledNeedForCategory', loc['kehillah_wp_dyers_input_0_coverage'])
        self.assertIn('GetNetBalanceMagnitudeForGood', loc['kehillah_wp_dyers_input_1_coverage'])
        self.assertIn('units of total demand covered', loc['kehillah_wp_dyers_input_1_coverage'])
        self.assertIn('The workshop needs 5 units', loc['kehillah_wp_dyers_input_1_tt'])
        self.assertIn('GetSurplusForGood', loc['kehillah_wp_dyers_input_1_spare_partial'])
        self.assertIn('kehillah_wp_trade_good_dyes_spare_5', loc['kehillah_wp_dyers_input_1_tt'])
        self.assertIn("GetCharacterEmployedAs('kehillah_business_dyers_position').IsValid", loc['kehillah_wp_dyers_input_1_tt'])
        self.assertIn('kehillah_employment_dyers_supply_gold_pct_value', loc['kehillah_wp_dyers_input_gold_line'])
        self.assertNotIn('kehillah_wp_winery_input_0', loc)
        self.assertIn("GetBuildingType('kehillah_qd_ws_dyers_01').GetNeedsAtProvince", text)
        self.assertIn("GetBuildingType('kehillah_qd_ws_dyers_02').GetNeedsAtProvince", text)
        self.assertIn("GetBuildingType('kehillah_qd_market_02').GetNeedsAtProvince", text)
        self.assertIn('hbox = { position = { 114 0 } size = { 36 19 } ignoreinvisible = yes', text)
        self.assertIn('GUIBuildingNeedItem.GetCurrentlyConsumedAmount', text)
        self.assertIn('$BUILDING_NEED_AMOUNT$', loc['kehillah_wp_dyers_input_1_delivery_tt'])
        self.assertIn('kehillah_wp_dyers_input_gold_line', loc['kehillah_wp_dyers_input_1_delivery_tt'])
        self.assertIn('has_building = kehillah_qd_ws_dyers_02', self.ui['guis'])

    def test_experience_stage_has_its_own_xp_rate_and_gold_tooltip(self):
        text = self.ui['gui']
        tip = self.ui['loc']['kehillah_wp_dyers_experience']
        self.assertIn('text = "kehillah_wp_dyers_experience_stage"', text)
        self.assertIn('name = "kehillah_wp_aptitude_hover" position = { 45 31 } size = { 76 20 } alwaystransparent = no', text)
        self.assertIn('name = "kehillah_wp_experience_hover" position = { 125 31 } size = { 59 20 } alwaystransparent = no', text)
        self.assertIn('tooltip = "kehillah_wp_dyers_experience"', text)
        self.assertIn('dyers_experience_value', tip)
        self.assertIn('dyers_monthly_xp_value', tip)
        self.assertIn('dyers_experience_gold_pct_value', tip)
        self.assertNotIn('Gold from experience', self.ui['loc']['kehillah_wp_tutor_experience'])

    def test_rows_show_actual_contribution_when_staffed_and_a_forecast_when_vacant(self):
        loc = self.ui['loc']
        self.assertIn('kehillah_employment_market_gold_value', loc['kehillah_wp_market_now'])
        # 2026-12-02 (Daniel): pillars are icons with tooltips, not words; an
        # empty post's tax is a range because it depends on who takes it.
        self.assertIn('kehillah_employment_market_affluence_value', loc['kehillah_wp_market_affluence_now'])
        self.assertNotIn('Affluence', loc['kehillah_wp_market_now'])
        self.assertIn('kehillah_wp_market_tax_low_value', loc['kehillah_wp_market_open'])
        # The least the post brings in, a Terrible holder's share (Daniel, 2026-12-02).
        self.assertIn('(min)', loc['kehillah_wp_market_open'])
        # Zero-income businesses are communal posts, not trades: no +0.00 gold.
        self.assertEqual(loc['kehillah_wp_tutor_now'], '')
        self.assertNotIn('hbox = { position = { 46 31 }', self.ui['gui'])
        self.assertIn('kehillah_wp_market_tax_low_value = {\nvalue = kehillah_wp_market_base_income_value multiply = 0.5', self.ui['values'])
        self.assertNotIn('output_potential_value', loc['kehillah_wp_dyers_now'])
        self.assertNotIn('Would add', loc['kehillah_wp_dyers_open'])
        # Vanilla's coloured aptitude level (Terrible ... Excellent) and its tooltip.
        self.assertIn('CourtPosition.GetAptitudeText', loc['kehillah_wp_dyers_holder'])
        self.assertEqual(self.ui['gui'].count('court_position_aptitude_breakdown_tooltip'), 93)
        self.assertIn('tooltip = "kehillah_wp_adds_affluence"', self.ui['gui'])
        self.assertIn('Greatness', self.ui['loc'].get('kehillah_wp_study_tt', ''))
        self.assertNotIn('ScriptValue', loc['kehillah_wp_gatekeeper_open'].split('·')[-1])

    def test_buildings_and_community_show_money_and_pillar_totals(self):
        values, loc = self.ui['values'], self.ui['loc']
        for key in GROUPS:
            self.assertIn(f'kehillah_wp_{key}_gold_value = {{', values)
            self.assertIn(f'kehillah_wp_{key}_staffed_value', loc[f'kehillah_wp_{key}_heading'])
            self.assertIn(GROUPS[key][0], loc[f'kehillah_wp_{key}_tt'])
        self.assertIn('add = kehillah_employment_market_affluence_value', values)
        self.assertIn('gold_i', loc['kehillah_wp_wall_money'])  # A staffed strong-room keeper earns fees.
        self.assertIn('Stability', loc['kehillah_wp_wall_tt'])
        self.assertNotIn('Greatness', loc['kehillah_wp_wall_tt'])
        self.assertIn('kehillah_employment_retained_value', loc['kehillah_wp_net'])
        for term in ['gold', 'wages', 'needs', 'giving']:
            self.assertIn(f'kehillah_employment_{term}_value', loc['kehillah_wp_net_tt'])
        for term in ['affluence', 'greatness', 'stability']:
            self.assertIn(f'kehillah_employment_{term}_value', loc['kehillah_wp_pillar_'+term])

    def test_folds_are_local_ui_state_only(self):
        text = self.ui['gui']
        self.assertIn("GetVariableSystem.Toggle('kehillah_wp_fold_", text)
        self.assertNotIn('set_variable =', text)
        self.assertNotIn('trigger_event =', text)

    def test_experience_is_read_from_each_person_and_no_resident_roster(self):
        # Only the Without work window reads the resident roster (2026-12-02).
        self.assertEqual(self.ui['gui'].count("GetList('kehillah_employment_people')"), 0)
        window = (ROOT/'gui/window_domicile.gui').read_text(encoding='utf-8-sig')
        self.assertEqual(window.count("GetList('kehillah_employment_people')"), 1)
        self.assertIn('name = "kehillah_workplace_idle_window"', window)
        for role in employment.ROLES:
            k = role['id']
            self.assertIn('Character.MakeScope.ScriptValue', self.ui['loc']['kehillah_wp_'+k+'_experience'])
            self.assertIn(f'kehillah_wp_{k}_stage_novice', self.ui['custom'])
        self.assertIn('kehillah_wp_commitment', self.ui['custom'])

    def test_manager_is_a_vanilla_side_panel_gated_apart_from_the_legacy_pane(self):
        text = (ROOT/'gui/window_domicile.gui').read_text(encoding='utf-8-sig')
        panel = text[text.index('name = "kehillah_workplace_window"'):]
        panel = panel[:panel.index('kehillah_employment_body')]
        self.assertIn('size = { 600 690 }', panel)
        self.assertIn('parentanchor = left', panel)
        self.assertIn('header_pattern', panel)
        self.assertNotIn('1120', text)
        old = text[text.index('name = "kehillah_domicile_households"'):text.index('name = "kehillah_workplace_window"')]
        self.assertIn("Not(GetScriptedGui('kehillah_employment_visible')", old)

    def test_overview_and_rows_share_one_column_beside_the_scrollbar(self):
        text = self.ui['gui']
        self.assertIn('scrollbox = { size = { 536 330 }', text)
        # 2026-12-02: no picture; counts, the balance bar and three pillar cards.
        self.assertNotIn('gdp_artisans_street', text)
        self.assertIn('size = { 248 89 } background = { using = Background_Area }', text)
        self.assertIn('kehillah_wp_expenses_value', self.ui['loc']['kehillah_wp_ledger_expenses_amount'])
        self.assertIn('subtract = kehillah_employment_retained_value', self.ui['values'])
        for term in ('wages', 'needs', 'giving'):
            self.assertIn(f'kehillah_employment_{term}_value', self.ui['loc']['kehillah_wp_expenses_tt'])
        self.assertIn('kehillah_institutional_upkeep_value', self.ui['loc']['kehillah_wp_expenses_tt'])
        self.assertIn('kehillah_employment_leader_work_salary_value', self.ui['loc']['kehillah_wp_expenses_tt'])
        self.assertIn('add = kehillah_employment_leader_work_salary_value multiply = 100', self.ui['values'])
        self.assertNotIn('kehillah_wp_ledger_relief_amount', text)
        self.assertIn('widget = { position = { 0 37 } size = { 248 89 }', text)
        self.assertIn('widget = { position = { 264 37 } size = { 248 89 }', text)
        self.assertIn('blockoverride "scrollbox_margins" { margin = { 0 3 } margin_right = 12 }', text)
        self.assertNotIn('layoutstretchfactor_horizontal', text)
        # The three pillar cards, then one per pillar icon on a filled row.
        icons = sum(len(ui.moves(r)) for r in employment.ROLES)
        self.assertEqual(text.count('widget_value_breakdown_tooltip'), 4 + icons)
        for term, label in ui.PILLARS:
            heading = f'kehillah_wp_{term}_breakdown_heading'
            self.assertIn(f'blockoverride "header_text" {{ text = "{heading}" }}', text)
            self.assertEqual(self.ui['loc'][heading], f'#{ui.COLOURS[term]} {label}#!')
        self.assertEqual(text.count('button = { size = { 512 34 }'), len(GROUPS))
        self.assertEqual(text.count('gfx/interface/icons/kehillah_workplaces/kehillah_wp_'), len(GROUPS))
        self.assertIn('RepeatedItem(', text)
        self.assertIn('[DomicileWindow.GetCharacter.GetTradeRoutes]', text)
        self.assertIn('using = trade_route_tooltip', text)
        self.assertIn("GetList('kehillah_yeshiva_students')", text)

    def test_students_and_traders_are_occupied_not_without_work(self):
        self.assertIn('kehillah_employment_occupied_trigger', self.ui['guis'])
        self.assertIn('subtract = kehillah_employment_occupied_value', self.ui['values'])
        self.assertIn('kehillah_employment_occupied_value', self.ui['loc']['kehillah_wp_stat_working'])
        values = (ROOT/'common/script_values/kehillah_employment_values.txt').read_text(encoding='utf-8-sig')
        self.assertIn('value = kehillah_employment_adults_value subtract = kehillah_employment_occupied_value', values)
        effects = (ROOT/'common/scripted_effects/kehillah_employment_effects.txt').read_text(encoding='utf-8-sig')
        self.assertIn('NOT = { kehillah_employment_studying_or_trading_trigger = yes }', effects)
        self.assertEqual(self.ui['loc']['kehillah_wp_title'], 'Community Economy')
        self.assertIn('kehillah_wp_staffed_share_value', self.ui['values'])

    def test_rows_fit_the_panel(self):
        text = self.ui['gui']
        widths = [int(w) for w in re.findall(r'size = \{ (\d+) \d+ \}', text)]
        self.assertLessEqual(max(widths), 560)
        self.assertNotIn('kehillah_workplace_finance', text)

    def test_numeric_output_cannot_repeat_the_runtime_parse_failure(self):
        text = (ROOT/'common/script_values/kehillah_employment_values.txt').read_text(encoding='utf-8-sig')
        self.assertFalse(re.search(r'\d+\.\d{7,}', text))
        craft = employment.span(text, 'kehillah_employment_supply_craft_value')
        penalties = re.findall(r'subtract = ([\d.]+)', text[craft[1]:craft[2]])
        self.assertEqual(sum(map(Decimal, penalties)), Decimal('0.5'))
        self.assertNotIn('0.15000000000000002', text)

if __name__ == '__main__':
    unittest.main()
