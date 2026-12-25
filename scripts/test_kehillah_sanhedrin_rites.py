"""A ruling of the Sanhedrin, and which rites keep it.

Source checks, not a substitute for the engine or a rendered UI. The spec is
docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md, 10.
"""
import re
import unittest
from test_kehillah_faith_revision import source, parse, child
from test_kehillah_synod_consolidation import walk, keys
from kehillah_holiday_revision_build import block

EFFECTS = source('common/scripted_effects/kehillah_sanhedrin_rites_effects.txt')
TRIGGERS = source('common/scripted_triggers/kehillah_sanhedrin_rites_triggers.txt')
VALUES = source('common/script_values/kehillah_sanhedrin_rites_values.txt')
EVENTS = source('events/kehillah_sanhedrin_rites_events.txt')
SITTING = source('events/kehillah_sitting_events.txt')
MOTION = source('common/scripted_effects/kehillah_motion_effects.txt')
MATTERS = source('common/scripted_effects/kehillah_matter_effects.txt')
SEATS = source('common/scripted_effects/kehillah_sanhedrin_effects.txt')
LOC = source('localization/english/kehillah_sanhedrin_rites_l_english.yml')


def event(n):
    name = f'kehillah_sanhedrin_rites.{n}'
    return child(parse(block(EVENTS, name)), name)


class SanhedrinAndRites(unittest.TestCase):
    def test_a_ruling_changes_only_a_rite_that_keeps_it(self):
        users = [name for name in re.findall(r'^(kehillah_hc_\w+_effect) = \{', EFFECTS, re.M)
                 if 'kehillah_motion_apply_' in block(EFFECTS, name)]
        self.assertEqual(users, ['kehillah_hc_keep_effect'])
        self.assertNotIn('kehillah_motion_apply', block(EFFECTS, 'kehillah_hc_refuse_effect'))

    def test_the_court_is_asked_before_the_rulers_own_rite(self):
        rule = block(MOTION, 'kehillah_sitting_rule_effect')
        self.assertLess(rule.index('kehillah_hc_by_rite_trigger'), rule.index('kehillah_motion_apply_ban_effect'))
        # Permitting and forbidding bind the whole faith, and are not asked.
        self.assertIn('kehillah_mo_action ?= flag:core', block(TRIGGERS, 'kehillah_hc_by_rite_trigger'))

    def test_everything_the_ruling_needs_passes_to_the_court_and_is_cleared(self):
        carried = set(re.findall(r'carry_over_effect = \{ VAR = (\w+) \}', EFFECTS))
        cleared = set(re.findall(r'VAR = (\w+) \}', block(EFFECTS, 'kehillah_hc_close_effect')))
        self.assertTrue({'kehillah_mo_kind', 'kehillah_mo_action', 'kehillah_mo_subject', 'kehillah_mo_drop', 'kehillah_mo_court'} <= carried)
        self.assertEqual(carried - cleared, set())
        self.assertTrue({'kehillah_hc_open', 'kehillah_hc_years', 'kehillah_hc_told'} <= cleared)
        for name in ('accepted', 'resisted', 'asked'):
            self.assertIn(f'clear_variable_list = kehillah_hc_{name}', block(EFFECTS, 'kehillah_hc_close_effect'))

    def test_a_ruling_with_nothing_to_change_still_settles_the_question(self):
        out = block(EFFECTS, 'kehillah_hc_send_out_effect')
        lapsed = out[out.index('kehillah_hc_close_effect'):]
        self.assertIn('scope:activity ?= { save_scope_as = kehillah_motion }', lapsed)

    def test_every_reason_is_in_the_score_and_shown(self):
        score = block(VALUES, 'kehillah_hc_score_value')
        shown = block(EFFECTS, 'kehillah_hc_reasons_tt_effect')
        for part in ('head', 'members', 'tenets', 'break'):
            self.assertIn(f'kehillah_hc_{part}_value', score)
            self.assertIn(f'value = kehillah_hc_{part}_value', shown)

    def test_a_player_answers_for_his_rite_himself(self):
        answer = block(EFFECTS, 'kehillah_hc_answer_effect')
        self.assertLess(answer.index('kehillah_hc_player_judges_trigger'), answer.index('kehillah_hc_would_keep_trigger'))
        self.assertIn('kehillah_sanhedrin_rites.0010', answer)

    def test_no_answer_is_worked_out_in_a_tooltip(self):
        allowed = {'kehillah_hc_record_undivided_effect'}
        for n in ('0010', '0020', '0030'):
            for option in (v for k, _, v in event(n) if k == 'option'):
                shown = [row for row in option if row[0] != 'hidden_effect']
                self.assertEqual({k for k in keys(shown) if k.startswith('kehillah_hc_')} - allowed, set(), n)
        self.assertIn('kehillah_hc_players_answer_effect', keys(child(event('0012'), 'immediate')))

    def test_a_rite_that_comes_round_is_forgiven(self):
        for name in ('kehillah_hc_keep_effect', 'kehillah_hc_settled_itself_effect', 'kehillah_hc_close_effect'):
            self.assertIn('kehillah_hc_reconcile_effect = yes', block(EFFECTS, name))

    def test_the_last_goal_needs_every_rite_and_is_told_once(self):
        goal = block(TRIGGERS, 'kehillah_hc_undivided_trigger')
        for need in ('NOT = { has_variable = kehillah_hc_told }', 'flag:ban', 'kehillah_hc_resisted', 'kehillah_hc_asked', 'NOT = { kehillah_hc_keeps_trigger = yes }'):
            self.assertIn(need, goal)
        self.assertIn('NOT = { has_variable = kehillah_rec_undivided }', block(EFFECTS, 'kehillah_hc_record_undivided_effect'))
        record = source('common/script_values/kehillah_record_values.txt')
        self.assertIn('add = kehillah_in_greatness_sanhedrin_value', block(record, 'kehillah_record_greatness_value'))
        # Its reward comes once for each court; later rulings are news.
        again = block(EFFECTS, 'kehillah_hc_check_undivided_effect')
        self.assertLess(again.index('has_variable = kehillah_hc_one_law'), again.index('kehillah_sanhedrin_rites.0020'))
        self.assertNotIn('kehillah_hc_one_law', block(EFFECTS, 'kehillah_hc_close_effect'))
        self.assertIn('name = kehillah_hc_one_law value = yes', block(EVENTS, 'kehillah_sanhedrin_rites.0020'))

    def test_the_college_is_filled_from_afar_only_below_seven(self):
        afar = block(SEATS, 'kehillah_sanhedrin_seat_from_afar_effect')
        self.assertEqual(afar.count('kehillah_sanhedrin_seat_count < kehillah_sanhedrin_worthy_college'), 2)
        refresh = block(SEATS, 'kehillah_sanhedrin_refresh_seats_effect')
        self.assertLess(refresh.index('kehillah_sanhedrin_seat_from_afar_effect'), refresh.index('remove_global_variable = kehillah_sanhedrin_seat_count'))
        self.assertIn('NOT = { has_variable = kehillah_sanhedrin_from_afar }', refresh)

    def test_a_question_is_read_from_the_rite_that_asks(self):
        take = block(MATTERS, 'kehillah_matter_take_up_effect')
        self.assertNotRegex(take, r'(?<!_)rite\.var:')
        self.assertIn('name = kehillah_mo_rite value = scope:kehillah_mt_rite_here', take)
        for page in ('0112', '0113'):
            self.assertIn(f'kehillah_sitting.{page} = {{', SITTING)

    def test_a_split_needs_a_leader_and_something_to_differ_in(self):
        split = block(EFFECTS, 'kehillah_hc_split_effect')
        self.assertIn('piety_level >= 2', split)
        self.assertEqual(split.count('create_dynamic_rite = {'), 4)
        # Without a new rite nobody moves.
        self.assertLess(split.index('limit = { exists = scope:kehillah_hc_new_rite }'), split.index('set_character_rite'))
        self.assertIn('is_ai = yes', block(TRIGGERS, 'kehillah_hc_believer_trigger'))

    def test_a_new_rites_name_reads_no_scope(self):
        # set_rite_name writes its text down at once and has no scopes then.
        split = block(EFFECTS, 'kehillah_hc_split_effect')
        named = split.index('set_rite_name = {')
        for line in re.findall(r'^ kehillah_hc_split_rite_\w+:0 .*$', LOC, re.M):
            self.assertNotRegex(line, r'\[kehillah_')
            for name in re.findall(r"GetGlobalVariable\('(\w+)'\)", line):
                self.assertLess(split.index(f'set_global_variable = {{ name = {name} '), named)
                self.assertGreater(split.index(f'remove_global_variable = {name}'), named)

    def test_an_open_page_does_not_flood_the_log(self):
        # A letter that holds these names reads the trigger on every frame.
        for name in ('kehillah_hc_court_sits_trigger', 'kehillah_hc_answer_is_mine_trigger'):
            saved = set(re.findall(r'save_temporary_scope_as = (\w+)', block(TRIGGERS, name)))
            kept = set(re.findall(r'(?<!temporary_)save_scope_as = (\w+)', EFFECTS + EVENTS))
            self.assertEqual(saved & kept, set(), name)
        for name in ('kehillah_hc_others_ask_trigger', 'kehillah_hc_several_ask_trigger', 'kehillah_hc_others_lack_practice_trigger'):
            body = block(TRIGGERS, name)
            self.assertLess(body.index('custom_tooltip = {'), body.index('any_faith_rite = {'), name)

    def test_another_rites_foundations_are_not_ours(self):
        page = block(source('events/kehillah_reform_events.txt'), 'kehillah_reform.0003')
        self.assertIn('trigger = { NOT = { rite ?= scope:kehillah_reform_rite } }', page)
        self.assertIn('desc = kehillah_reform.0003.desc.other', page)

    def test_every_text_exists_and_no_text_is_left_over(self):
        defined = set(re.findall(r'^ ([\w.]+):0', LOC, re.M))
        code = EVENTS + EFFECTS + SITTING + source('common/opinion_modifiers/kehillah_council_opinions.txt')
        code += source('common/scripted_triggers/kehillah_sanhedrin_rites_triggers.txt')
        used = set(re.findall(r'(?:desc|title|name|text|opening|custom_tooltip|adjective|adherent|adherent_plural) = (kehillah_[\w.]+)', code))
        for what in ('keeps', 'refuses'):
            used |= {f'kehillah_hc_news_{what}_t', f'kehillah_hc_news_{what}_d', f'kehillah_hc_toast_{what}', f'kehillah_hc_toast_{what}_tt'}
        used |= {'kehillah_hc_toast_undivided', 'kehillah_hc_toast_undivided_tt'}
        for when in ('would', 'did'):
            used |= {f'kehillah_hc_{w}_{when}_header' for w in ('keep', 'refuse', 'asked')}
        used.add('kehillah_sanhedrin_refused_opinion')
        mine = {k for k in used if k.startswith(('kehillah_hc_', 'kehillah_sanhedrin_rites.', 'kehillah_agenda_')) and '$' not in k}
        mine = {k for k in mine if not re.fullmatch(r'kehillah_hc_(accepted|resisted|asked|open|years|told|one_law|naming_\w+|answer|seen|outcome|v_\w+|split_count|new_rite|\w+_effect|\w+_trigger|\w+_value)', k)}
        self.assertEqual(sorted(k for k in mine - defined if not k.endswith('_')), [])
        self.assertEqual(sorted(defined - used), [])

    def test_no_option_tooltip_reads_root(self):
        for key, text in re.findall(r'^ (\w+_tt|kehillah_hc_why_\w+|kehillah_hc_\w+_header):0 "(.*)"', LOC, re.M):
            self.assertNotIn('ROOT.', text, key)


if __name__ == '__main__':
    unittest.main()
