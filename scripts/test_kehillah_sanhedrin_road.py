"""The road to the Sanhedrin: the heads of the rites, the heir, the Land, the founding.

Source checks, not a substitute for the engine or a rendered UI. The spec is
docs/implementation/2026-12-27-sanhedrin-founding.md.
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
FOUNDING = source('events/kehillah_sanhedrin_founding_events.txt')
FOUNDING_EFFECTS = source('common/scripted_effects/kehillah_sanhedrin_founding_effects.txt')
FOUNDING_LOC = source('localization/english/kehillah_sanhedrin_founding_l_english.yml')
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
                     'piety_level >= 4', 'kehillah_rd_approved_trigger', 'kehillah_holds_county_in_the_land_trigger',
                     'NOT = { exists = faith.religious_head }'):
            self.assertIn(gate, valid)
        costs = source('common/script_values/kehillah_sanhedrin_values.txt')
        self.assertIn('kehillah_sanhedrin_piety_cost = 1000', costs)
        self.assertIn('kehillah_sanhedrin_prestige_cost = 750', costs)
        self.assertIn('kehillah_rd_names_tt_effect = yes', block(DECISIONS, 'kehillah_restore_sanhedrin_decision'))

    def test_most_heads_approve_or_seven_rabbis_of_an_old_save(self):
        approved = block(TRIGGERS, 'kehillah_rd_approved_trigger')
        self.assertIn('kehillah_rd_majority_trigger = yes', approved)
        self.assertIn('kehillah_rd_seven_of_old_trigger = yes', approved)
        self.assertEqual(number('kehillah_rd_seven_of_old'), 7)
        self.assertIn('has_variable = kehillah_rd_seven_told', block(TRIGGERS, 'kehillah_rd_seven_of_old_trigger'))
        # Nothing new earns it; an heir only keeps it.
        self.assertEqual(EFFECTS.count('set_variable = { name = kehillah_rd_seven_told'), 1)

    def test_only_the_head_of_a_rite_is_asked_and_promises(self):
        body = block(ASK, 'kehillah_seek_ordination_assent_interaction')
        self.assertIn('scope:recipient = { kehillah_rd_heads_a_rite_trigger = yes }', body)
        self.assertNotIn('cooldown', body)
        self.assertNotIn('kehillah_rd_give_assent_effect', body)
        self.assertIn('trigger_event = kehillah_sanhedrin_road.0003', body)
        give = block(EFFECTS, 'kehillah_rd_give_assent_effect')
        self.assertIn('kehillah_rd_heads_a_rite_trigger = yes', give)
        self.assertIn('set_variable = { name = kehillah_rd_promised', give)

    def test_every_reason_is_named_and_is_part_of_the_sum(self):
        body = block(ASK, 'kehillah_seek_ordination_assent_interaction')
        accept = body[body.index('ai_accept'):body.index('on_accept')]
        self.assertEqual(accept.count('modifier = {'), accept.count('desc = '))
        for desc in re.findall(r'desc = (KEHILLAH_RD_\w+)', accept):
            self.assertIn(f' {desc}:0 ', LOC)
        total = block(VALUES, 'kehillah_rd_stand_value')
        for part in re.findall(r'add = (kehillah_rd_\w+)', accept):
            self.assertIn(part, total)

    def test_a_synod_or_a_gaon_no_longer_renews_ordination(self):
        self.assertIn('kehillah_rd_may_put_trigger = { always = no }', TRIGGERS)
        self.assertNotIn('kehillah_rd_', re.sub('#.*', '', MOTION))
        self.assertNotIn('kehillah_rd_', re.sub('#.*', '', RECEPTION))

    def test_the_founding_runs_from_the_gathering_to_the_court(self):
        name = 'kehillah_sanhedrin_founding.%s'
        for n, after in (('0001', '0002'), ('0002', '0003'), ('0003', '0004')):
            body = block(FOUNDING, name % n)
            self.assertEqual(set(re.findall(r'trigger_event = (\S+)', body)), {name % after})
            self.assertEqual(body.count('\n\toption = {'), body.count('trigger_event = '))
        for n in ('0004', '0005'):
            body = block(FOUNDING, name % n)
            self.assertEqual(body.count('\n\toption = {'), body.count('kehillah_fd_next_effect = yes'))
        # An event's trigger is read while it is open, and .0005 empties its list.
        self.assertNotIn('\n\ttrigger = {', block(FOUNDING, name % '0005'))
        self.assertIn('kehillah_sanhedrin_restore_effect = yes', block(FOUNDING_EFFECTS, 'kehillah_fd_seat_the_court_effect'))
        self.assertIn('kehillah_fd_done_effect = yes', block(FOUNDING, name % '0007'))

    def test_the_old_count_of_rabbis_is_gone(self):
        for path in ('common/scripted_triggers/kehillah_sanhedrin_triggers.txt', 'events/kehillah_synod_debug_events.txt',
                     'common/script_values/kehillah_sanhedrin_values.txt', 'common/decisions/kehillah_sanhedrin_decisions.txt'):
            self.assertNotIn('founding_members', source(path))
        self.assertNotIn('requires_members', COURT_LOC)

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

    def test_those_he_chose_are_the_first_college(self):
        restore = block(COURT, 'kehillah_sanhedrin_restore_effect')
        self.assertLess(restore.index('set_religious_head_title'), restore.index('kehillah_rd_first_college_effect'))
        self.assertLess(restore.index('kehillah_rd_first_college_effect'), restore.index('kehillah_sanhedrin_refresh_seats_effect'))
        college = block(EFFECTS, 'kehillah_rd_first_college_effect')
        self.assertIn('set_variable = kehillah_sanhedrin_from_afar', college)
        self.assertIn('kehillah_rd_arrive_effect = yes', college)
        self.assertIn('kehillah_fd_call_college_effect = yes', college)

    def test_the_petition_waits_for_the_road_and_counts_the_favor(self):
        petition = block(DECISIONS, 'kehillah_petition_for_land_decision')
        shown = petition[petition.index('is_shown'):petition.index('is_valid')]
        self.assertIn('kehillah_rd_begun_trigger = yes', shown)
        self.assertLess(petition.index('name = kehillah_land_favor'), petition.index('use_hook = suzerain'))
        self.assertLess(petition.index('use_hook = suzerain'), petition.index('random_list'))
        self.assertEqual(number('kehillah_rd_petition_favor'), 30)
        self.assertIn('multiply = 5', block(VALUES, 'kehillah_rd_petition_value'))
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
        self.assertIn('kehillah_rd_begun_trigger = yes', ALERT)

    def test_the_record_knows_it_once(self):
        record = source('common/script_values/kehillah_record_values.txt')
        self.assertIn('kehillah_rec_seven_worth = 100', record)
        self.assertIn('add = kehillah_rec_seven_worth', block(record, 'kehillah_in_greatness_sanhedrin_value'))
        self.assertIn('NOT = { has_variable = kehillah_rec_seven }', block(EFFECTS, 'kehillah_rd_record_seven_effect'))

    def test_the_ai_does_not_walk_it(self):
        self.assertIn('is_ai = no', block(TRIGGERS, 'kehillah_rd_could_seek_trigger'))
        self.assertEqual(DECISIONS.count('ai_potential = { always = no }'), 2)

    def test_every_text_used_is_written(self):
        used = set(re.findall(r'(?:custom_tooltip|title|desc|text|name) = (kehillah_(?:rd|fd|rec|sanhedrin_road|sanhedrin_founding|seek_ordination)\w*(?:\.\d+(?:\.\w+)*)?)', EFFECTS + EVENTS + ASK + FOUNDING + FOUNDING_EFFECTS))
        used |= set(re.findall(r'text = (kehillah_rd_\w+)', DECISIONS))
        used = {u for u in used if re.search(rf'(?:title|custom_tooltip|desc|text|name) = {re.escape(u)}\b', EFFECTS + EVENTS + ASK + FOUNDING + FOUNDING_EFFECTS + DECISIONS)}
        variables = set(re.findall(r'(?:set_variable|save_scope_value_as|add_to_variable_list|remove_list_variable|is_target_in_variable_list) = \{\s*name = (\w+)', EFFECTS + EVENTS + ASK + FOUNDING + FOUNDING_EFFECTS + DECISIONS))
        written = set(re.findall(r'^ ([\w.]+):0 ', LOC + '\n' + COURT_LOC + '\n' + FOUNDING_LOC, re.M))
        self.assertEqual({u for u in used - variables if '$' not in u} - written, set())
        for n in (1, 2, 3):
            self.assertIn(f' kehillah_matter_{n}_ordination:0 ', LOC)


if __name__ == '__main__':
    unittest.main()
