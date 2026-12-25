"""The road to the Sanhedrin: seven assents, the opponent, the heir, the Land.

Source checks, not a substitute for the engine or a rendered UI. The spec is
docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md, 9.
"""
import re
import unittest
from test_kehillah_faith_revision import source, parse, child
from test_kehillah_synod_consolidation import walk, keys
from kehillah_holiday_revision_build import block

EFFECTS = source('common/scripted_effects/kehillah_sanhedrin_road_effects.txt')
TRIGGERS = source('common/scripted_triggers/kehillah_sanhedrin_road_triggers.txt')
VALUES = source('common/script_values/kehillah_sanhedrin_road_values.txt')
EVENTS = source('events/kehillah_sanhedrin_road_events.txt')
ASK = source('common/character_interactions/kehillah_road_interactions.txt')
HOOKS = source('common/on_action/kehillah_sanhedrin_road_on_actions.txt')
ALERT = source('common/important_actions/kehillah_sanhedrin_road_actions.txt')
DECISIONS = source('common/decisions/kehillah_sanhedrin_decisions.txt')
SITTING = source('events/kehillah_sitting_events.txt')
RULING = source('events/kehillah_reception_events.txt')
MOTION = source('common/scripted_effects/kehillah_motion_effects.txt')
MOTION_TRIGGERS = source('common/scripted_triggers/kehillah_motion_triggers.txt')
MOTION_VALUES = source('common/script_values/kehillah_motion_values.txt')
MATTERS = source('common/scripted_effects/kehillah_matter_effects.txt')
RECEPTION = source('common/scripted_effects/kehillah_reception_effects.txt')
COURT = source('common/scripted_effects/kehillah_sanhedrin_effects.txt')
LOC = source('localization/english/kehillah_sanhedrin_road_l_english.yml')
COURT_LOC = source('localization/english/kehillah_sanhedrin_l_english.yml')


def event(n):
    name = f'kehillah_sanhedrin_road.{n}'
    return child(parse(block(EVENTS, name)), name)


def number(name):
    return int(re.search(rf'^{name} = (-?\d+)', VALUES, re.M).group(1))


class RoadToTheSanhedrin(unittest.TestCase):
    def test_the_decision_shows_every_step(self):
        valid = block(DECISIONS, 'kehillah_restore_sanhedrin_decision')
        valid = valid[valid.index('is_valid'):valid.index('cost = {')]
        for gate in ('kehillah_masters_all_rabbinic_tracks_trigger', 'kehillah_sanhedrin_tenet_gate_trigger',
                     'piety_level >= 4', 'kehillah_rd_seven_trigger', 'kehillah_rd_two_rites_trigger',
                     'kehillah_rd_one_in_the_land_trigger', 'kehillah_holds_county_in_the_land_trigger',
                     'NOT = { exists = faith.religious_head }'):
            self.assertIn(gate, valid)
        self.assertEqual(number('kehillah_rd_needed'), 7)
        costs = source('common/script_values/kehillah_sanhedrin_values.txt')
        self.assertIn('kehillah_sanhedrin_piety_cost = 1000', costs)
        self.assertIn('kehillah_sanhedrin_prestige_cost = 750', costs)
        self.assertIn('kehillah_rd_names_tt_effect = yes', block(DECISIONS, 'kehillah_restore_sanhedrin_decision'))

    def test_only_a_man_who_could_sit_in_the_college_counts(self):
        fit = block(source('common/scripted_triggers/kehillah_sanhedrin_triggers.txt'), 'kehillah_sanhedrin_seat_fit_trigger')
        self.assertIn('kehillah_rd_rabbi_trigger = yes', fit)
        for part in ('kehillah_rd_seven_trigger', 'kehillah_rd_two_rites_trigger', 'kehillah_rd_one_in_the_land_trigger'):
            body = block(TRIGGERS, part)
            self.assertTrue('kehillah_rd_count_value' in body or 'kehillah_rd_rabbi_trigger = yes' in body, part)
        self.assertIn('limit = { kehillah_rd_rabbi_trigger = yes }', block(VALUES, 'kehillah_rd_count_value'))

    def test_the_old_count_of_rabbis_is_gone(self):
        for path in ('common/scripted_triggers/kehillah_sanhedrin_triggers.txt', 'events/kehillah_synod_debug_events.txt',
                     'common/script_values/kehillah_sanhedrin_values.txt', 'common/decisions/kehillah_sanhedrin_decisions.txt'):
            self.assertNotIn('founding_members', source(path))
        self.assertNotIn('requires_members', COURT_LOC)

    def test_an_assent_is_given_once_and_never_by_the_seeker(self):
        give = block(EFFECTS, 'kehillah_rd_give_assent_effect')
        limit = give[:give.index('save_scope_as = kehillah_rd_giver')]
        self.assertIn('NOT = { this = scope:kehillah_rd_seeker }', limit)
        self.assertIn('NOT = { kehillah_rd_has_assent_of_trigger', limit)
        self.assertIn('kehillah_rd_rabbi_trigger = yes', limit)
        self.assertEqual(len(re.findall(r'add_to_variable_list = \{ name = kehillah_rd_assents', EFFECTS)), 2)
        inherit = block(EFFECTS, 'kehillah_rd_inherit_effect')
        self.assertIn('add_to_variable_list = { name = kehillah_rd_assents', inherit)

    def test_both_seek_assents_are_never_offered_for_one_man(self):
        shown = child(child(parse(ASK), 'kehillah_seek_ordination_assent_interaction'), 'is_shown')
        self.assertIn('NOT = { kehillah_seeks_assent_of_trigger = { WHO = scope:recipient } }', ASK)
        self.assertTrue(shown)

    def test_a_favor_makes_it_certain_and_every_reason_is_named(self):
        body = block(ASK, 'kehillah_seek_ordination_assent_interaction')
        auto = body[body.index('auto_accept'):body.index('ai_accept')]
        self.assertIn('scope:hook = yes', auto)
        accept = body[body.index('ai_accept'):body.index('on_accept')]
        for desc in re.findall(r'desc = (KEHILLAH_RD_\w+)', accept):
            self.assertIn(f' {desc}:0 ', LOC)
        self.assertEqual(accept.count('modifier = {'), accept.count('desc = '))

    def test_an_interaction_changes_nothing_in_its_own_tooltip(self):
        body = block(ASK, 'kehillah_seek_ordination_assent_interaction')
        for name in ('kehillah_rd_give_assent_effect', 'kehillah_rd_refuse_assent_effect'):
            self.assertNotIn(name, body)
        self.assertIn('trigger_event = kehillah_sanhedrin_road.0003', body)
        self.assertIn('trigger_event = kehillah_sanhedrin_road.0004', body)

    def test_a_vote_and_a_ruling_give_assents(self):
        rule = block(MOTION, 'kehillah_sitting_rule_effect')
        self.assertLess(rule.index('kehillah_sitting_vote_effect'), rule.index('kehillah_rd_votes_effect'))
        self.assertLess(rule.index('kehillah_rd_votes_effect'), rule.index('kehillah_sitting_settle_effect'))
        votes = block(EFFECTS, 'kehillah_rd_votes_effect')
        self.assertIn('NOT = { scope:kehillah_mo_outcome = flag:no_quorum }', votes)
        self.assertIn('kehillah_rd_followers_effect = yes', block(RECEPTION, 'kehillah_reception_close_if_settled_effect'))
        yearly = block(RECEPTION, 'kehillah_reception_yearly_effect')
        self.assertLess(yearly.index('kehillah_rd_followers_effect'), yearly.index('kehillah_reception_close_effect'))

    def test_every_place_that_knows_the_kinds_knows_ordination(self):
        self.assertIn('flag:ordination', block(MOTION, 'kehillah_motion_save_subject_effect'))
        self.assertIn('flag:ordination', block(MOTION, 'kehillah_motion_apply_to_rite_effect'))
        self.assertIn('clear_saved_scope = kehillah_mo_seeker', block(MOTION, 'kehillah_motion_save_subject_effect'))
        self.assertIn('flag:ordination', block(MATTERS, 'kehillah_matter_save_effect'))
        self.assertIn('flag:ordination', block(MATTERS, 'kehillah_matter_forget_dead_effect'))
        for name in ('kehillah_matter_of_open_trigger', 'kehillah_motion_rite_can_take_trigger'):
            self.assertIn('flag:ordination', block(MOTION_TRIGGERS, name))
        self.assertIn('kehillah_motion_favors_ordination_trigger', block(MOTION_VALUES, 'kehillah_motion_stance_value'))
        self.assertIn('KIND = ordination', block(MOTION_VALUES, 'kehillah_motion_opinion_value'))
        self.assertIn('scope:kehillah_mo_what ?= flag:ordination', source('common/scripted_effects/kehillah_canon_generated_effects.txt'))
        # The ban is what the wording falls back on, so ordination must come before it.
        for text in (SITTING, RULING, source('events/kehillah_sanhedrin_rites_events.txt')):
            self.assertEqual(text.count('desc = kehillah_motion_text_ordination }'), text.count('\tdesc = kehillah_motion_text_ban\n'))

    def test_it_is_no_question_once_the_court_sits(self):
        for name in ('kehillah_rd_may_seek_trigger', ):
            self.assertIn('kehillah_rd_no_court_trigger = yes', block(TRIGGERS, name))
        self.assertIn('kehillah_rd_may_seek_trigger = yes', block(TRIGGERS, 'kehillah_rd_question_open_trigger'))
        for n in ('0001', '0010', '0011', '0020', '0030'):
            self.assertIn('kehillah_rd_no_court_trigger', keys(child(event(n), 'trigger')), n)

    def test_the_opponent_comes_at_three_and_one_at_a_time(self):
        name = block(EFFECTS, 'kehillah_rd_name_opponent_effect')
        self.assertIn('NOT = { has_variable = kehillah_rd_opponent }', name)
        self.assertIn('NOT = { has_variable = kehillah_rd_quiet }', name)
        self.assertIn('kehillah_rd_count_value >= kehillah_rd_honor_at', name)
        self.assertIn('order_by = learning', name)
        self.assertEqual(number('kehillah_rd_letter_years'), 2)
        self.assertIn('kehillah_rd_opponent_falls_silent_effect', block(EFFECTS, 'kehillah_rd_give_assent_effect'))
        self.assertIn('kehillah_rd_opponent_falls_silent_effect', block(EFFECTS, 'kehillah_rd_opponent_yearly_effect'))

    def test_a_man_he_ordained_is_not_asked_and_does_not_waver(self):
        grant = block(source('common/scripted_effects/kehillah_ordination_effects.txt'), 'kehillah_grant_semicha_effect')
        self.assertIn('set_variable = { name = kehillah_ordained_by', grant)
        self.assertIn('var:kehillah_ordained_by ?= scope:kehillah_rd_seeker', block(EFFECTS, 'kehillah_rd_own_pupils_effect'))
        self.assertIn('NOT = { var:kehillah_ordained_by ?= scope:kehillah_rd_seeker }', block(TRIGGERS, 'kehillah_rd_may_waver_trigger'))

    def test_every_letter_can_be_answered_without_a_favor(self):
        letter = event('0011')
        options = [node for name, _, node in letter if name == 'option']
        self.assertEqual(len(options), 4)
        self.assertEqual(sum('trigger' in keys(o) for o in options), 1)
        body = block(EVENTS, 'kehillah_sanhedrin_road.0011')
        self.assertEqual(body.count('kehillah_rd_waverer_stays_effect'), 3)
        self.assertEqual(body.count('kehillah_rd_waverer_leaves_effect'), 3)

    def test_it_passes_to_the_heir_and_is_not_left_behind(self):
        self.assertIn('kehillah_rd_leave_effect = yes', block(HOOKS, 'kehillah_rd_on_death'))
        self.assertIn('kehillah_rd_inherit_effect = yes', block(HOOKS, 'kehillah_rd_on_title_gain'))
        leave = block(EFFECTS, 'kehillah_rd_leave_effect')
        self.assertIn('years = 1', leave)
        inherit = block(EFFECTS, 'kehillah_rd_inherit_effect')
        self.assertIn('opinion = { target = scope:kehillah_rd_seeker value >= 0 }', inherit)
        self.assertIn('clear_variable_list = kehillah_rd_left', inherit)
        self.assertNotIn('add_prestige', inherit)

    def test_temporary_lists_are_checked_before_they_are_used(self):
        for name, guard in (('kehillah_rd_forget_lost_effect', 'kehillah_rd_has_assent_of_trigger = { WHO = scope:kehillah_rd_lost }'),
                            ('kehillah_rd_inherit_effect', 'name = kehillah_rd_left target = scope:kehillah_rd_carried'),
                            ('kehillah_rd_first_college_effect', 'limit = { kehillah_sanhedrin_seat_fit_trigger = yes }')):
            body = block(EFFECTS, name)
            self.assertIn(guard, body[body.index('\t\tlist = '):] if '\t\tlist = ' in body else body, name)

    def test_those_who_agreed_are_the_first_college(self):
        restore = block(COURT, 'kehillah_sanhedrin_restore_effect')
        self.assertLess(restore.index('set_religious_head_title'), restore.index('kehillah_rd_first_college_effect'))
        self.assertLess(restore.index('kehillah_rd_first_college_effect'), restore.index('kehillah_sanhedrin_refresh_seats_effect'))
        college = block(EFFECTS, 'kehillah_rd_first_college_effect')
        self.assertIn('set_variable = kehillah_sanhedrin_from_afar', college)
        self.assertIn('kehillah_rd_arrive_effect = yes', college)

    def test_the_petition_waits_for_the_road_and_counts_the_favor(self):
        petition = block(DECISIONS, 'kehillah_petition_for_land_decision')
        shown = petition[petition.index('is_shown'):petition.index('is_valid')]
        self.assertIn('kehillah_rd_begun_trigger = yes', shown)
        self.assertLess(petition.index('name = kehillah_land_favor'), petition.index('use_hook = suzerain'))
        self.assertLess(petition.index('use_hook = suzerain'), petition.index('random_list'))
        self.assertEqual(number('kehillah_rd_petition_favor'), 30)
        self.assertIn('multiply = 3', block(VALUES, 'kehillah_rd_petition_value'))
        # What moves the odds is named, and either answer is told.
        self.assertLess(petition.index('kehillah_rd_petition_reasons_tt_effect = yes'), petition.index('random_list'))
        reasons = block(EFFECTS, 'kehillah_rd_petition_reasons_tt_effect')
        for test in ('religion = religion:judaism_religion', 'domain_size >= 8', 'domain_size <= 3', 'prosperity_level >= 20', 'prosperity_level <= 8', 'kehillah_rd_begun_trigger = yes', 'exists = scope:kehillah_land_favor'):
            self.assertIn(test, petition)
            self.assertIn(test, reasons)
        self.assertEqual(petition.count('send_interface_toast'), 2)

    def test_the_alert_opens_what_already_exists(self):
        self.assertIn('interaction = kehillah_weigh_seat_interaction', ALERT)
        self.assertIn('kehillah_cand_can_weigh_seat_trigger = { CAND = root', ALERT)
        self.assertIn('kehillah_rd_count_value >= kehillah_rd_honor_at', ALERT)

    def test_the_record_knows_it_once(self):
        record = source('common/script_values/kehillah_record_values.txt')
        self.assertIn('kehillah_rec_seven_worth = 100', record)
        self.assertIn('add = kehillah_rec_seven_worth', block(record, 'kehillah_in_greatness_sanhedrin_value'))
        self.assertIn('NOT = { has_variable = kehillah_rec_seven }', block(EFFECTS, 'kehillah_rd_record_seven_effect'))

    def test_the_ai_does_not_walk_it(self):
        self.assertIn('is_ai = no', block(TRIGGERS, 'kehillah_rd_may_seek_trigger'))
        self.assertEqual(DECISIONS.count('ai_potential = { always = no }'), 2)

    def test_every_text_used_is_written(self):
        used = set(re.findall(r'(?:custom_tooltip|title|desc|text|name) = (kehillah_(?:rd|rec|sanhedrin_road|seek_ordination)\w*(?:\.\d+(?:\.\w+)*)?)', EFFECTS + EVENTS + ASK))
        used |= set(re.findall(r'text = (kehillah_rd_\w+)', DECISIONS))
        used = {u for u in used if re.search(rf'(?:title|custom_tooltip|desc|text|name) = {re.escape(u)}\b', EFFECTS + EVENTS + ASK + DECISIONS)}
        variables = set(re.findall(r'(?:set_variable|save_scope_value_as|add_to_variable_list|remove_list_variable|is_target_in_variable_list) = \{\s*name = (\w+)', EFFECTS + EVENTS + ASK + DECISIONS))
        written = set(re.findall(r'^ ([\w.]+):0 ', LOC + '\n' + COURT_LOC, re.M))
        self.assertEqual({u for u in used - variables if '$' not in u} - written, set())
        for n in (1, 2, 3):
            self.assertIn(f' kehillah_matter_{n}_ordination:0 ', LOC)


if __name__ == '__main__':
    unittest.main()
