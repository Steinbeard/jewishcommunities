"""Guard post eligibility, settlement-only practice and actual reward accounting."""
import re
import unittest
from test_kehillah_household_economy import read, block
from test_kehillah_business_positions import BUSINESSES


class HouseholdPostsTest(unittest.TestCase):
    def test_institutional_work_competes_with_commerce_and_is_not_a_civic_seat(self):
        positions = read('common/court_positions/types/kehillah_business_positions.txt')
        triggers = read('common/scripted_triggers/kehillah_business_triggers.txt')
        civic = block(triggers, 'kehillah_has_civic_court_position_trigger')
        for k in ['tutor', 'provisioner']:
            pos = 'kehillah_business_' + k + '_position'
            body = block(positions, pos)
            self.assertIn('kehillah_business_worker_trigger = yes', body)
            self.assertIn('kehillah_household_assignment_cooldown', body)
            self.assertIn('has_court_position = kehillah_business_dyers_position', body)
            self.assertIn('this = court_position_type:' + pos, civic)
        commercial = block(positions, 'kehillah_business_dyers_position')
        self.assertIn('has_court_position = kehillah_business_tutor_position', commercial)

    def test_practice_is_settlement_only_bounded_and_guarded_per_person(self):
        effects = read('common/scripted_effects/kehillah_posts_effects.txt')
        practice = block(effects, 'kehillah_posts_practice_effect')
        self.assertNotIn('kehillah_posts_practice_effect', block(effects, 'kehillah_posts_refresh_effect'))
        settlement = block(read('common/scripted_effects/kehillah_household_economy_effects.txt'), 'kehillah_household_economy_quarter_effect')
        self.assertEqual(settlement.count('kehillah_posts_practice_effect = yes'), 1)
        self.assertIn('kehillah_household_paid_recently', settlement)
        for b in BUSINESSES:
            k = b['key']
            self.assertIn('kehillah_business_' + k + '_staffed_trigger = yes', practice)
            self.assertIn(f'name = kehillah_post_{k}_experience value = {{ value = kehillah_post_{k}_experience_value add = kehillah_post_{k}_growth_value min = 0 max = 100 }}', practice)
        self.assertEqual(practice.count('NOT = { has_variable = kehillah_post_practiced_recently }'), len(BUSINESSES))
        self.assertEqual(practice.count('name = kehillah_post_practiced_recently value = yes days = 80'), len(BUSINESSES))
        # Actual runtime probes are shipped, not inferred from a UI refresh.
        debug = read('events/kehillah_posts_debug_events.txt')
        for phrase in ['practice/duplicate guard PASS', 'experience cap PASS', 'seasoned contribution PASS', 'vacancy/experience retention PASS']:
            self.assertIn(phrase, debug)

    def test_gold_forecasts_and_native_premiums_agree_for_every_tier(self):
        values = read('common/script_values/kehillah_business_values.txt')
        modifiers = read('common/modifiers/kehillah_posts_modifiers.txt')
        for b in BUSINESSES:
            if 'pillar' in b:
                continue
            k = b['key']
            self.assertIn(f'multiply = kehillah_post_{k}_multiplier_value', block(values, f'kehillah_business_{k}_income_value'))
            self.assertNotIn('multiplier', block(values, f'kehillah_business_{k}_output_value'))
            for n, row in enumerate(b['track'] + b['extra']):
                for stage, premium in [('practiced', .1), ('seasoned', .2)]:
                    mid = f'kehillah_post_{k}_premium_{n}_{stage}'
                    actual = float(re.search(r'domicile_monthly_gold_add\s*=\s*([\d.]+)', block(modifiers, mid))[1])
                    self.assertAlmostEqual(actual + row['income'], row['income'] * (1 + premium))

    def test_institutional_rewards_enter_real_baselines_and_clear_on_vacancy(self):
        bd = read('common/script_values/kehillah_breakdown_values.txt')
        values = read('common/script_values/kehillah_posts_values.txt')
        effects = read('common/scripted_effects/kehillah_posts_effects.txt')
        for k, building in [('tutor', 'beit_midrash'), ('provisioner', 'hekdesh')]:
            term = f'kehillah_post_{k}_institution_value'
            self.assertIn('add = ' + term, block(bd, 'kehillah_bd_' + building + '_value'))
            self.assertIn('value = 0', block(values, term))
            self.assertIn(f'kehillah_business_{k}_staffed_trigger = yes', block(values, term))
        clear = block(effects, 'kehillah_posts_clear_benefits_effect')
        mods = read('common/modifiers/kehillah_posts_modifiers.txt')
        for mid in re.findall(r'^(kehillah_post_\w+) =', mods, re.M):
            self.assertIn('remove_character_modifier = ' + mid, clear)
        clear_income = block(read('common/scripted_effects/kehillah_business_effects.txt'), 'kehillah_business_clear_income_effect')
        self.assertIn('kehillah_posts_clear_benefits_effect = yes', clear_income)

    def test_plans_and_building_previews_explain_construction_without_granting_it(self):
        gui = read('gui/kehillah_businesses.gui')
        loc = read('localization/english/kehillah_business_l_english.yml')
        effects = read('common/scripted_effects/kehillah_posts_effects.txt')
        for b in BUSINESSES:
            k = b['key']
            self.assertIn(f'kehillah_post_{k}_where:', loc)
            self.assertIn(f'kehillah_post_{k}_plan_benefit:', loc)
            self.assertIn(f'kehillah_post_{k}_unbuilt', gui)
            self.assertIn(f'kehillah_post_{k}_unlocked_d', effects)
            self.assertIn(f"GetCourtPositionType('kehillah_business_{k}_position').GetName", read('localization/english/kehillah_building_roles_l_english.yml'))
        self.assertIn('DomicileWindow.SelectBuildingSlot(DomicileBuildingSlot.Self)', gui)
        self.assertNotIn('add_domicile_building', gui)
        self.assertNotIn('appoint_court_position', gui)
        self.assertIn('has_variable = kehillah_posts_initialized', effects)

    def test_relevant_skills_traits_and_experience_affect_native_aptitude(self):
        values = read('common/script_values/kehillah_posts_values.txt')
        positions = read('common/court_positions/types/kehillah_business_positions.txt')
        for b in BUSINESSES:
            k = b['key']
            growth = block(values, f'kehillah_post_{k}_growth_value')
            self.assertIn('value = ' + b['skill'], growth)
            for trait in [b['affinity'], 'diligent', 'lazy', 'impatient']:
                self.assertIn('has_trait = ' + trait, growth)
            self.assertIn('min = 1 max = 6', growth)
            self.assertIn(f'aptitude = {{ value = kehillah_post_{k}_aptitude_value }}', block(positions, f'kehillah_business_{k}_position'))
            multiplier = block(values, f'kehillah_post_{k}_personal_multiplier_value')
            self.assertIn('>= 32', multiplier)
            self.assertIn('>= 80', multiplier)


if __name__ == '__main__':
    unittest.main()
