"""Focused source regressions for the leadership prototype; no engine simulation."""
from pathlib import Path
import re
import unittest
ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return (ROOT / name).read_text(encoding='utf-8-sig')
class LeadershipStyles(unittest.TestCase):
    def test_specialists_win_their_skill_component(self):
        source = read('common/script_values/kehillah_leadership_style_values.txt')
        skills = ['learning', 'stewardship', 'diplomacy']
        styles = ['scholarly', 'commercial', 'political']
        specialists = [[20, 8, 8], [8, 20, 8], [8, 8, 20]]
        matrix = {}
        for skill in skills:
            block = source.split(f'kehillah_leadership_{skill}_weight = {{', 1)[1].split('\n}\n', 1)[0]
            matrix[skill] = [float(v) for v in re.findall(r'\bvalue = ([0-9.]+)', block)]
            self.assertIn('scope:title =', block)
        # Source order is scholarly, political, commercial.
        for expected, index in [(0, 0), (1, 2), (2, 1)]:
            scores = [sum(candidate[k] * matrix[skill][index] for k, skill in enumerate(skills)) for candidate in specialists]
            self.assertEqual(scores.index(max(scores)), expected)
        self.assertEqual([matrix[k][0] for k in skills], [3, 2, 0.5])
    def test_mutation_is_guarded_and_seat_owned(self):
        source = read('common/scripted_effects/kehillah_leadership_style_effects.txt')
        # 2026-12-25: one shared effect, three callers.
        self.assertEqual(source.count('kehillah_leadership_style_available_trigger = yes'), 1)
        self.assertEqual(source.count('kehillah_leadership_can_pay_trigger = yes'), 1)
        for number, style in enumerate(['scholarly', 'political', 'commercial'], 1):
            self.assertIn(f'kehillah_leadership_choose_{style}_effect = {{ kehillah_leadership_choose_style_effect = {{ STYLE = {number} }} }}', source)
        self.assertIn('name = kehillah_leadership_style_lock value = yes years = kehillah_leadership_change_wait_years', source)
        self.assertIn('has_variable = kehillah_leadership_style var:kehillah_leadership_style = $STYLE$', source)
        self.assertNotRegex(source, r'add_gold|change_title_holder|change_variable.*kehillah_var_')
    def test_change_costs_prestige_and_first_choice_is_free(self):
        values = read('common/script_values/kehillah_leadership_style_values.txt')
        self.assertIn('kehillah_leadership_change_prestige_cost = 300', values)
        self.assertIn('kehillah_leadership_change_wait_years = 5', values)
        source = read('common/scripted_effects/kehillah_leadership_style_effects.txt')
        choose = source.split('kehillah_leadership_choose_style_effect = {', 1)[1].split('\n}\n', 1)[0]
        # Paid only when a style is already there, and before the new one is set.
        self.assertRegex(choose, r'limit = \{ primary_title = \{ has_variable = kehillah_leadership_style \} \}\s+add_prestige = \{ value = kehillah_leadership_change_prestige_cost multiply = -1 \}')
        self.assertLess(choose.index('add_prestige'), choose.index('set_variable'))
        triggers = read('common/scripted_triggers/kehillah_leadership_style_triggers.txt')
        self.assertIn('prestige >= kehillah_leadership_change_prestige_cost', triggers)
        gui = read('common/scripted_guis/kehillah_leadership_style_gui.txt')
        self.assertEqual(gui.count('kehillah_leadership_can_pay_trigger = yes'), 3)
    def test_new_leader_does_not_wait_for_his_predecessor(self):
        gain = read('common/on_action/kehillah_on_actions.txt')
        self.assertIn('scope:title = { kehillah_leadership_new_leader_effect = yes }', gain)
    def test_tiles_ask_before_they_change_anything(self):
        panel = read('gui/kehillah_leadership_style.gui')
        realm = read('gui/window_my_realm.gui')
        tiles, confirm = panel.split('type kehillah_leadership_confirm_window', 1)
        self.assertNotIn('.Execute(', tiles)
        self.assertEqual(confirm.count('.Execute('), 3)
        for style in ['scholarly', 'political', 'commercial']:
            self.assertIn(f"GetVariableSystem.Set('kehillah_leadership_pending', '{style}')", tiles)
            self.assertIn(f"GetVariableSystem.HasValue('kehillah_leadership_pending', '{style}')", confirm)
            self.assertEqual(realm.count(f'kehillah_leadership_confirm_{style} = {{}}'), 1)
    def test_ai_keeps_its_style_unless_in_danger(self):
        ai = read('common/on_action/kehillah_leadership_style_on_actions.txt')
        self.assertEqual(ai.count('primary_title = { NOT = { has_variable = kehillah_leadership_style } }'), 3)
        self.assertEqual(ai.count('kehillah_leadership_choose_'), 4)
    def test_ui_and_ai_use_same_guarded_effects(self):
        gui = read('common/scripted_guis/kehillah_leadership_style_gui.txt')
        ai = read('common/on_action/kehillah_leadership_style_on_actions.txt')
        panel = read('gui/kehillah_leadership_style.gui')
        for style in ['scholarly', 'political', 'commercial']:
            effect = f'kehillah_leadership_choose_{style}_effect = yes'
            self.assertIn(effect, gui)
            self.assertIn(effect, ai)
            self.assertIn(f"kehillah_leadership_choose_{style}').IsValid", panel)
            self.assertIn(f"kehillah_leadership_active_{style}').IsShown", panel)
        self.assertIn('kehillah_leadership_style_available_trigger = yes', ai)
    def test_default_and_localization_scopes(self):
        triggers = read('common/scripted_triggers/kehillah_leadership_style_triggers.txt')
        self.assertIn('NOT = { has_variable = kehillah_leadership_style }', triggers)
        loc = read('localization/english/kehillah_leadership_style_l_english.yml')
        self.assertNotIn('CHARACTER.', loc)
        self.assertIn("ROOT.Title.MakeScope.Var('kehillah_leadership_style_until')", loc)
        self.assertIn('is_imprisoned = no', triggers)
        self.assertIn('is_incapable = no', triggers)
    def test_initial_scholarly_choice_is_not_blocked_by_legacy_fallback(self):
        effects = read('common/scripted_effects/kehillah_leadership_style_effects.txt')
        gui = read('common/scripted_guis/kehillah_leadership_style_gui.txt')
        explicit = 'has_variable = kehillah_leadership_style kehillah_leadership_is_scholarly_trigger = yes'
        self.assertIn('has_variable = kehillah_leadership_style var:kehillah_leadership_style = $STYLE$', effects)
        self.assertIn(explicit, gui)
        action = read('common/important_actions/kehillah_leadership_style_actions.txt')
        self.assertIn('NOT = { has_variable = kehillah_leadership_style }', action)
        self.assertIn('view = my_realm data = flag:bookmark_laws', action)
    def test_current_effects_and_selection_are_visible_without_hover(self):
        panel = read('gui/kehillah_leadership_style.gui')
        self.assertIn("Custom('KehillahLeadershipStyleSummary')", panel)
        self.assertIn("Custom('KehillahLeadershipStyleTooltip')", panel)
        self.assertNotIn('text = "kehillah_leadership_active"', panel)
        self.assertIn("kehillah_leadership_unselected').IsShown", panel)
        # Three tiles, and a glow around the chosen one (restyled 2026-11-16).
        self.assertEqual(panel.count('kehillah_leadership_style_tile = {'), 3)
        self.assertIn('selection_glow = {', panel)
        self.assertEqual(panel.count('enabled = "[Or('), 3)
    def test_each_style_gives_one_thing_of_its_own(self):
        # 2026-12-24: a second learning scheme, a second personal scheme, a Profit Route.
        source = read('common/modifiers/kehillah_leadership_style_modifiers.txt')
        lines = [l.split('#')[0].strip() for l in source.splitlines()]
        gives = [l for l in lines if ' = ' in l and not l.endswith('{') and not l.startswith('icon')]
        self.assertEqual(sorted(gives), ['max_personal_schemes_add = 1', 'max_political_schemes_add = 1', 'max_trade_routes = 1'])
        for scheme in ['kehillah_study_torah_scheme', 'kehillah_writing_scheme']:
            self.assertRegex(read(f'common/schemes/scheme_types/{scheme}.txt'), r'(?m)^\tcategory = political')
if __name__ == '__main__':
    unittest.main()
