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
        self.assertEqual(len(gen.ROLES), 96)  # 65 + 16 trades + 12 specialists (2026-12-01) + 3 second-tier jobs (2026-12-07)
        self.assertEqual(len({r['position'] for r in gen.ROLES}), 96)  # 65 + 16 trades + 12 specialists (2026-12-01) + 3 second-tier jobs (2026-12-07)
        self.assertEqual(sum(r['kind'] == 'business' for r in gen.ROLES), 45)  # + 3 second-tier jobs (2026-12-07)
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
            self.assertIn(f"value = kehillah_employment_{role['id']}_personal_aptitude_value", aptitude)
            self.assertNotIn('kehillah_employment_productivity_value', aptitude)
            self.assertNotIn('kehillah_employment_supply_', aptitude)
            self.assertNotIn('scope:liege.kehillah_employment', aptitude)

    def test_one_settlement_a_quarter(self):
        # 2026-12-24 (pillars step 2): the old household settlement is gone, not guarded.
        text = read('common/scripted_effects/kehillah_household_economy_effects.txt')
        self.assertIn('kehillah_employment_quarter_effect = yes', body(text, 'kehillah_household_economy_quarter_effect'))
        self.assertNotIn('add_gold', text)
        self.assertNotIn('ventures_effect', text)

    def test_every_trade_reads_the_times_and_its_own_boon(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        effects = read('common/scripted_effects/kehillah_employment_effects.txt')
        pick = body(effects, 'kehillah_trade_boon_pick_effect')
        for role in gen.ROLES:
            k = role['id']
            gold = body(values, f'kehillah_employment_{k}_gold_value')
            if gen.earns(role):
                self.assertEqual(gold.count('value = kehillah_earnings_mult_value'), 1)
                self.assertIn(f'var:kehillah_boon_fair = flag:{k} ', gold)
                self.assertIn(f'var:kehillah_boon_work = flag:{k} ', gold)
                self.assertIn(f'value = flag:{k} years = 5', pick)
                self.assertNotIn('max = 60', body(values, f'kehillah_employment_{k}_affluence_value'))
            else:
                self.assertNotIn('kehillah_earnings_mult_value', gold)
                self.assertNotIn(f'flag:{k} years', pick)

    def test_refresh_has_no_settlement_or_practice(self):
        text = read('common/scripted_effects/kehillah_employment_effects.txt')
        refresh = body(text, 'kehillah_employment_refresh_effect')
        self.assertNotIn('add_gold', refresh)
        self.assertNotIn('practice_effect', refresh)
        q = body(text, 'kehillah_employment_quarter_effect')
        self.assertIn('days = 80', q)
        # 2026-12-27: each budget pays its own posts (kehillah_budget_effects.txt).
        self.assertEqual(q.count('kehillah_budget_pay_posts_effect = { PILLAR = '), 3)
        self.assertIn('NOT = { has_variable = kehillah_employment_paid_recently }',
                      body(read('common/scripted_effects/kehillah_budget_effects.txt'), 'kehillah_budget_pay_posts_effect'))
        self.assertIn('kehillah_employment_practice_effect', q)
        self.assertNotIn('add_gold = kehillah_employment_gold_value', q)

    def test_startup_staffing_runs_after_bookmark_setup_for_players_and_ai(self):
        startup = body(read('common/on_action/kehillah_on_actions.txt'), 'kehillah_on_game_start')
        self.assertLess(startup.index('kehillah_quarter_district_game_start_effect = yes'),
                        startup.index('kehillah_employment_auto_staff_effect = yes'))
        self.assertIn('kehillah_employment_manual_staffing', startup)
        self.assertIn('set_global_variable = { name = kehillah_start_staffing_deferred', startup)
        self.assertIn('remove_global_variable = kehillah_start_staffing_deferred', startup)
        refresh = body(read('common/scripted_effects/kehillah_employment_effects.txt'), 'kehillah_employment_refresh_effect')
        self.assertIn('NOT = { has_global_variable = kehillah_start_staffing_deferred }', refresh)
        self.assertNotIn('id = kehillah_employment.2 days = 1', startup)

    def test_working_conditions_affect_output_and_native_gold_tracks_personal_aptitude(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        personal = body(values, 'kehillah_employment_dyers_personal_aptitude_value')
        working = body(values, 'kehillah_employment_dyers_aptitude_value')
        self.assertIn('kehillah_employment_dyers_experience_value', personal)
        self.assertNotIn('supply_', personal)
        self.assertIn('kehillah_employment_supply_workshop_dyers_value', working)
        self.assertIn('kehillah_employment_productivity_value', working)
        native_gold = body(values, 'kehillah_employment_shochet_native_gold_value')
        self.assertIn('kehillah_employment_shochet_holder_aptitude_value', native_gold)
        self.assertIn('kehillah_employment_shochet_personal_aptitude_value',
                      body(values, 'kehillah_employment_shochet_holder_aptitude_value'))

    def test_income_tooltips_attribute_actual_output_band_changes(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        prefix = 'kehillah_employment_dyers_'
        comparisons = {
            'aptitude': ('personal_output', '1'),
            'premises': ('premises_output', prefix + 'personal_output_value'),
            'funding': ('funded_output', prefix + 'premises_output_value'),
            'supply': ('quality', prefix + 'funded_output_value'),
            'experience': ('quality', prefix + 'untrained_output_value'),
        }
        for key, (current, previous) in comparisons.items():
            factor = body(values, prefix + key + '_gold_pct_value')
            self.assertIn(f'value = {prefix}{current}_value', factor)
            self.assertIn(f'subtract = {previous}', factor)
        self.assertNotIn('dyers_experience_value', body(values, prefix + 'untrained_output_score'))
        self.assertIn('divide = 3', body(values, prefix + 'monthly_xp_value'))
        loc = read('localization/english/kehillah_employment_l_english.yml')
        tip = next(line for line in loc.splitlines() if line.startswith(' kehillah_employment_dyers_tt:'))
        # 2026-12-24: a tooltip's text is the leader's Custom() text, where ROOT is the leader.
        self.assertIn("ROOT.Char.MakeScope.ScriptValue('kehillah_employment_dyers_gold_value')", tip)
        self.assertNotIn('DomicileWindow', tip)
        self.assertIn('kehillah_employment_dyers_tt_filled:0 "$kehillah_employment_dyers_tt$$kehillah_employment_dyers_gold_factors$"', loc)
        tips = body(read('common/customizable_localization/kehillah_employment_custom_loc.txt'), 'KehillahJobTip_dyers')
        self.assertIn('employs_court_position = kehillah_business_dyers_position', tips)
        factors = next(line for line in loc.splitlines() if line.startswith(' kehillah_employment_dyers_gold_factors:'))
        self.assertIn('Missing inputs', factors)
        self.assertNotIn('Effectiveness: x', tip)

    def test_staffing_uses_native_eligibility_and_respects_dismissed_posts(self):
        effects = read('common/scripted_effects/kehillah_employment_effects.txt')
        auto_staff = body(effects, 'kehillah_employment_auto_staff_effect')
        shared_helpers = effects[effects.index('\nkehillah_employment_hold_vacancy_effect = {'):]
        vacancy = body(shared_helpers, 'kehillah_employment_fill_vacancy_effect')
        candidate = body(vacancy, 'ordered_court_position_candidate')
        self.assertIn('court_position_type:$POSITION$ = { save_scope_as = ke_job_position_type }', vacancy)
        self.assertIn('court_position_type = scope:ke_job_position_type', candidate)
        self.assertIn('order_by = aptitude_score:$POSITION$', candidate)
        self.assertIn('NOT = { kehillah_employment_studying_or_trading_trigger = yes }', candidate)
        self.assertIn('NOT = { employs_court_position = $POSITION$ }', vacancy)
        self.assertIn('NOT = { has_variable = $HELD_VACANCY$ }', vacancy)
        self.assertLess(vacancy.index('clear_saved_scope'), vacancy.index('ordered_court_position_candidate'))
        hold = body(shared_helpers, 'kehillah_employment_hold_vacancy_effect')
        self.assertIn('NOT = { has_variable = kehillah_business_refreshing }', hold)
        self.assertIn('NOT = { has_character_flag = kehillah_household_migrating }', hold)
        migration = body(read('common/scripted_effects/kehillah_household_effects.txt'), 'kehillah_household_migrate_effect')
        self.assertLess(migration.index('add_character_flag = kehillah_household_migrating'),
                        migration.index('kehillah_business_revoke_all_effect'))
        self.assertLess(migration.index('kehillah_business_revoke_all_effect'),
                        migration.index('remove_character_flag = kehillah_household_migrating'))

        positions = '\n'.join(p.read_text(encoding='utf-8-sig') for p in (ROOT / 'common/court_positions/types').glob('kehillah_*.txt'))
        for role in gen.ROLES:
            post = role['position']
            held = f'kehillah_employment_{role["id"]}_held_vacancy'
            position = body(positions, post)
            self.assertIn(f'POSITION = {post} HELD_VACANCY = {held}', auto_staff)
            self.assertIn(f'hold_vacancy_effect = {{ HELD_VACANCY = {held} }}', body(position, 'on_court_position_revoked'))
            for hook in ('received', 'vacated'):
                self.assertIn(f'release_vacancy_effect = {{ HELD_VACANCY = {held} }}', body(position, f'on_court_position_{hook}'))

    def test_legacy_character_qualifications_survive(self):
        pos = body(read('common/court_positions/types/kehillah_officers.txt'), 'rosh_yeshiva_kehillah_position')
        self.assertIn('kehillah_ordained_or_karaite_trigger', pos)
        self.assertIn('always = no', body(read('common/court_positions/types/kehillah_officers.txt'), 'treasurer_kehillah_position'))

    def test_gender_requirements_are_limited_to_designated_religious_posts(self):
        prefix = 'common/court_positions/types/'
        clergy_gate = 'kehillah_officer_clergy_gender_trigger = yes'
        offices = read(prefix + 'kehillah_communal_offices.txt')
        from kehillah_communal_offices import OFFICES, pos, position_block
        clerical = {'shammash', 'synagogue_gabbai', 'bet_din_shamash', 'chazzan', 'darshan', 'maggid', 'resh_kallah', 'resh_sidra', 'kollel_head'}
        for office in OFFICES:
            eligible_by_doctrine = office['key'] in clerical
            self.assertEqual(eligible_by_doctrine, clergy_gate in body(body(offices, pos(office)), 'valid_character'))
            self.assertEqual(eligible_by_doctrine, clergy_gate in body(position_block(office), 'valid_character'))

        minor = read(prefix + 'kehillah_minor_positions.txt')
        self.assertIn('scope:employee = { is_female = yes }', body(body(minor, 'mikvah_attendant_kehillah_position'), 'valid_character'))
        self.assertIn(clergy_gate, body(body(minor, 'sofer_kehillah_position'), 'valid_character'))
        for filename, position in (('kehillah_officers.txt', 'rosh_yeshiva_kehillah_position'),
                                   ('kehillah_adventurer_dayyan.txt', 'kehillah_adventurer_dayyan_position')):
            self.assertIn(clergy_gate, body(body(read(prefix + filename), position), 'valid_character'))
        for position in ('shochet_kehillah_position', 'gabbai_tzedakah_kehillah_position'):
            self.assertNotIn(clergy_gate, body(body(minor, position), 'valid_character'))
        businesses = read(prefix + 'kehillah_business_positions.txt')
        self.assertIn(clergy_gate, body(body(businesses, 'kehillah_business_tutor_position'), 'valid_character'))
        self.assertNotIn(clergy_gate, body(body(businesses, 'kehillah_business_copyists_position'), 'valid_character'))
        self.assertIn('scope:liege.rite = { rite_has_allowed_gender_for_clergy = scope:employee }',
                      body(read('common/scripted_triggers/kehillah_faith_practice_triggers.txt'), 'kehillah_officer_clergy_gender_trigger'))
        search = body(read('common/scripted_triggers/kehillah_scripted_triggers.txt'), 'kehillah_rabbi_search_candidate_trigger')
        self.assertIn('scope:kehillah_rabbi_seeker.rite = { rite_has_allowed_gender_for_clergy', search)
        self.assertNotIn('kehillah_leadership_gender_eligible_trigger', search)

    def test_every_job_has_one_informational_badge_per_grade_and_own_xp(self):
        mods = read('common/modifiers/kehillah_employment_modifiers.txt')
        vals = read('common/script_values/kehillah_employment_values.txt')
        for r in gen.ROLES:
            for grade in ['novice','experienced','master']:
                badge = body(mods, f'kehillah_employment_{r["id"]}_{grade}')
                self.assertNotIn('gold', badge)
                self.assertNotIn('aptitude', badge)
            self.assertIn(f'kehillah_employment_{r["id"]}_experience_value', vals)
        # No merchant badge; the oil merchants' own job name is fine (2026-12-07).
        self.assertNotRegex(mods, r'\bmerchant')

    def test_basis_is_jobs_and_hardship_without_assets_or_duplicated_buildings(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        baseline = body(values, 'kehillah_employment_baseline_value')
        self.assertIn('value = kehillah_prosperity_baseline_floor_value', baseline)
        self.assertIn('kehillah_employment_hardship_value', baseline)
        self.assertNotIn('household', baseline)
        self.assertNotIn('building', baseline)
        old = body(read('common/script_values/kehillah_script_values.txt'), 'kehillah_prosperity_baseline_value')
        self.assertEqual(body(old, 'if').count('value = kehillah_employment_baseline_value'), 1)

    def test_hardship_is_a_bounded_share_of_workers(self):
        # 2026-12-06, Exilarchate soak: 6 per idle adult, unbounded, pinned 21 of 56
        # communities (46-230 able adults, few posts) at Affluence 0.
        for path in ['common/script_values/kehillah_employment_values.txt',
                     'scripts/templates/kehillah_employment_values.txt']:
            text = read(path)
            self.assertIn('kehillah_employment_hardship_rate = 120', text)
            hardship = body(text, 'kehillah_employment_hardship_value')
            self.assertIn('kehillah_employment_workers_value > 0', hardship)
            self.assertIn('divide = kehillah_employment_workers_value', hardship)
            self.assertIn('max = 1', hardship)
            self.assertIn('multiply = kehillah_employment_hardship_rate', hardship)
            self.assertNotIn('multiply = 6', hardship)

        def share_rule(workers, idle, employed=0, funding=1):
            return 0 if not workers else min(1, (idle + (1 - funding) * employed) / workers) * 120
        self.assertEqual(share_rule(20, 5), 6 * 5)            # the size the old rate was tuned for
        self.assertLessEqual(share_rule(163, 135, 28), 120)  # Lucca, 917: was 810
        self.assertEqual(share_rule(10, 0, 10, funding=0), 120)
        self.assertLess(share_rule(40, 10), share_rule(40, 11))  # every idle adult still counts
        self.assertEqual(share_rule(0, 0), 0)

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
        # 2026-12-10: one shared row; each job is placed by its position type.
        self.assertIn('[CourtPositionType.OpenAppointWindow(', pane)
        for r in gen.ROLES:
            self.assertIn("GetCourtPositionType('"+r['position']+"')", pane)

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
        self.assertIn('subtract = kehillah_employment_maaser_value', body(vals, 'kehillah_employment_giving_need_value'))
        self.assertIn('value = kehillah_employment_giving_need_value', body(vals, 'kehillah_employment_giving_value'))

    def test_building_revenue_requires_staff_and_preserves_institutional_cost(self):
        from kehillah_workplace_ui import BUILDING_JOB_INCOME
        buildings = read('common/domiciles/buildings/kehillah_domicile_buildings.txt')
        self.assertNotRegex(buildings, r'domicile_monthly_gold_add\s*=\s*(?!-)[0-9]')
        self.assertNotIn('domicile_monthly_gold_mult', buildings)
        self.assertNotIn('domicile_monthly_gold_add', buildings)
        self.assertIn('add = 0.2', read('common/script_values/kehillah_treasury_values.txt'))
        self.assertIn('add = kehillah_institutional_upkeep_value', read('scripts/templates/kehillah_employment_values.txt'))
        values = read('common/script_values/kehillah_employment_values.txt')
        for job, tiers in BUILDING_JOB_INCOME.items():
            base = body(values, f'kehillah_wp_{job}_base_income_value')
            for building, amount in tiers:
                self.assertIn(f'has_domicile_building_or_higher = {building}', base)
                self.assertIn(f'add = {amount}', base)
            actual = body(values, f'kehillah_employment_{job}_gold_value')
            self.assertIn(f'kehillah_employment_{job}_staffed_trigger = yes', actual)
            self.assertIn(f'kehillah_wp_{job}_base_income_value', actual)
            self.assertIn(f'kehillah_employment_{job}_quality_value', actual)

    def test_quarterly_costs_use_positive_deductions(self):
        for path in ['common/scripted_effects/kehillah_employment_effects.txt',
                     'scripts/templates/kehillah_employment_shared.txt']:
            effect = body(read(path), 'kehillah_employment_quarter_effect')
            budgets = read('common/scripted_effects/kehillah_budget_effects.txt')
            for amount, script in [('ke_em_upkeep', effect),
                                   ('ke_em_person_pay', body(budgets, 'kehillah_budget_pay_posts_effect')),
                                   ('ke_em_given', body(budgets, 'kehillah_budget_pay_poor_effect'))]:
                self.assertIn(f'kehillah_spend_communal_funds_effect = {{ AMOUNT = var:{amount} }}', script)
                self.assertNotIn(f'add_gold = {{ value = var:{amount} multiply = -1 }}', effect + script)
            self.assertIn('add_gold = scope:ke_employer.var:ke_em_person_pay', body(budgets, 'kehillah_budget_pay_posts_effect'))

    def test_communal_taxes_are_one_scaled_modifier_naming_each_workplace(self):
        # 2026-12-30: one modifier for all workplaces, net of officers' native gold.
        from kehillah_workplace_ui import GROUPS
        values = read('common/script_values/kehillah_employment_values.txt')
        effects = read('common/scripted_effects/kehillah_employment_effects.txt')
        modifier = body(read('common/modifiers/kehillah_employment_modifiers.txt'), 'kehillah_communal_taxes_modifier')
        self.assertIn('domicile_monthly_gold_add = 1', modifier)
        self.assertIn('value = kehillah_communal_taxes_value', modifier)
        total = body(values, 'kehillah_communal_taxes_value')
        for key in GROUPS:
            self.assertEqual(total.count(f'add = {{ value = kehillah_wp_{key}_gold_value '), 1)
        self.assertEqual(total.count('subtract = { value = kehillah_employment_native_gold_value '), 1)
        effect = body(effects, 'kehillah_employment_income_effect')
        self.assertLess(effect.index('kehillah_employment_clear_income_effect'), effect.index('add_character_modifier'))
        self.assertEqual(effects.count('add_character_modifier = kehillah_communal_tax'), 1)  # never a table modifier
        # Older saves: the table modifiers come off, once for each leader.
        legacy = body(effects, 'kehillah_employment_clear_legacy_income_effect')
        self.assertIn('NOT = { has_variable = kehillah_taxes_merged }', legacy)
        for old in ['kehillah_employment_income_plus_1', 'kehillah_communal_tax_kahal_minus_cents_1', 'kehillah_communal_tax_kahal_plus_cents_99']:
            self.assertIn(f'remove_character_modifier = {old} ', legacy)

    def test_study_rewards_are_merged_and_keep_their_skill_totals(self):
        import re
        import kehillah_reading_rewards as rewards
        mods = read('common/modifiers/kehillah_track_reward_modifiers.txt')
        values = read('common/script_values/kehillah_mastery_methods_generated_values.txt')
        effects = read('common/scripted_effects/kehillah_mastery_methods_generated_effects.txt')
        self.assertNotIn('add_character_modifier = kehillah_track_reward_', effects)
        self.assertNotIn('add_character_modifier = { modifier = kehillah_track_reward_', effects)
        # A second step gives exactly twice the first, so one scale can carry both.
        for one, two in rewards.STAT_LEVELS.values():
            self.assertEqual(one.keys(), two.keys())
            for k in one:
                self.assertAlmostEqual(float(two[k]), 2 * float(one[k]))
        tracks = set(re.findall(r'(?m)^kehillah_track_reward_level_(\w+) = ', values))
        counted = []
        for boon in rewards.BOONS:
            self.assertIn(f'value = kehillah_study_boon_{boon}_value', body(mods, f'kehillah_study_boon_{boon}_modifier'))
            if boon != 'experience':
                counted += re.findall(r'add = \{ value = kehillah_track_reward_level_(\w+) ', body(values, f'kehillah_study_boon_{boon}_value'))
        self.assertEqual(sorted(counted), sorted(tracks))  # every track once
        xp = re.findall(r'add = \{ value = kehillah_track_reward_xp_(\w+) ', body(values, 'kehillah_study_boon_experience_value'))
        self.assertEqual(sorted(xp), sorted(tracks))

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

    def test_small_staffed_community_can_cover_its_costs(self):
        values = read('common/script_values/kehillah_employment_values.txt')
        businesses = read('common/script_values/kehillah_business_values.txt')

        def number(source, key):
            line = next(line for line in source.splitlines() if line.startswith(key + ' = '))
            return float(line.split(' = ')[1])

        def retained(adults, occupied, salaries, taxes):
            wages = salaries * number(values, 'kehillah_employment_wage_month')
            upkeep = adults * number(values, 'kehillah_employment_upkeep_month')
            relief = (adults - occupied) * number(values, 'kehillah_employment_relief_month')
            return taxes - wages - upkeep - max(0, relief - taxes * .3)

        market_base = body(values, 'kehillah_wp_market_base_income_value')
        self.assertIn('kehillah_business_market_income_potential_value', market_base)
        self.assertIn('add = { value = kehillah_employment_trade_local_custom_month', market_base)
        for role in gen.ROLES:
            base_income = body(values, f"kehillah_wp_{role['id']}_base_income_value")
            receives_local_income = 'kehillah_employment_trade_local_custom_month' in base_income
            self.assertEqual(receives_local_income, gen.earns(role) and not role.get('specialist'), role['id'])
        market_income = body(values, 'kehillah_employment_market_gold_value')
        self.assertIn('kehillah_employment_market_staffed_trigger = yes', market_income)
        self.assertIn('value = kehillah_wp_market_base_income_value', market_income)
        self.assertIn('value = kehillah_employment_market_quality_value', market_income)
        market_potential = body(businesses, 'kehillah_business_market_income_potential_value')
        tier_one = next(line for line in market_potential.splitlines() if 'kehillah_market_stalls_01' in line)
        base = float(tier_one.rsplit('value = ', 1)[1].split()[0])
        extra_tax_at_minimum_aptitude = number(values, 'kehillah_employment_trade_local_custom_month') * .5
        small_market_tax = base * .5 + extra_tax_at_minimum_aptitude
        self.assertGreater(retained(10, 8, 7, .08 + extra_tax_at_minimum_aptitude), 0)
        self.assertLess(retained(10, 7, 7, 0), 0)
        self.assertGreater(retained(20, 20, 12, small_market_tax + .12 * 7), .5)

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
