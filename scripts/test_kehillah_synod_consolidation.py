"""Synods, the Sanhedrin's sittings and the matters that wait for them.

Source checks, not a substitute for the engine or a rendered UI. The spec is
docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md.
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path
from test_kehillah_faith_revision import source, parse, child
from kehillah_holiday_revision_build import block

ROOT = Path(__file__).resolve().parents[1]
EFFECTS = 'common/scripted_effects/'
TRIGGERS = 'common/scripted_triggers/'


def scripts(*folders):
    for folder in folders:
        for path in sorted((ROOT / folder).rglob('kehillah*.txt')):
            yield path, re.sub('#.*', '', path.read_text(encoding='utf-8-sig'))


def bodies(code, name):
    for at in re.finditer(rf'\b{name} = \{{', code):
        depth, end = 1, at.end()
        while depth and end < len(code):
            depth += (code[end] == '{') - (code[end] == '}')
            end += 1
        yield code[at.end():end - 1]


def walk(tree):
    for key, op, value in tree:
        yield key, op, value
        if isinstance(value, list):
            yield from walk(value)


def event(name):
    return child(parse(block(source('events/kehillah_sitting_events.txt'), name)), name)


def keys(tree):
    return {k for k, _, _ in walk(tree)}


class Sittings(unittest.TestCase):
    def test_generated_files_match_their_generators(self):
        for script in ('kehillah_synod_build.py', 'kehillah_canon_build.py', 'kehillah_reception_build.py', 'kehillah_sanhedrin_rites_build.py'):
            run = subprocess.run([sys.executable, 'scripts/' + script, '--check'], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_bet_din_is_a_court_again(self):
        for path in ('common/activities/activity_types/kehillah_bet_din_conference.txt', TRIGGERS + 'kehillah_bet_din_ai_triggers.txt',
                     EFFECTS + 'kehillah_bet_din_ai_effects.txt'):
            code = re.sub('#.*', '', source(path))
            self.assertNotIn('synod_intent', code, path)
            self.assertNotIn('sanhedrin_intent', code, path)
        self.assertFalse((ROOT / 'common/activities/intents/kehillah_synod_intents.txt').exists())

    def test_two_activities_share_one_course(self):
        for kind in ('synod', 'sanhedrin'):
            name = 'activity_kehillah_' + kind
            act = child(parse(block(source(f'common/activities/activity_types/kehillah_{kind}.txt'), name)), name)
            phases = child(act, 'phases')
            self.assertEqual([k for k, _, _ in phases], ['phase_kehillah_sitting_' + p for p in ('opening', 'first_debate', 'second_debate', 'ruling')])
            # A later phase at the same place waits for ever unless the host tells
            # it to begin (live, 2026-12-24).
            for n, (key, _, phase) in enumerate(phases):
                enters = [v for k, _, v in phase if k == 'on_enter_phase']
                self.assertEqual(len(enters), 1 if n else 0, key)
                for enter in enters:
                    self.assertIn(('this', '=', 'scope:host'), child(child(enter, 'if'), 'limit'))
                    self.assertIn('progress_activity_phase_after', [k for k, _, _ in walk(enter)])
            for _, _, phase in phases:
                # on_phase_active runs once for each guest; only the host acts.
                only = child(child(phase, 'on_phase_active'), 'if')
                self.assertIn(('this', '=', 'scope:host'), child(only, 'limit'))
                self.assertEqual([k for k, _, _ in child(phase, 'on_phase_active')], ['if'])
            subsets = block(source(f'common/activities/activity_types/kehillah_{kind}.txt'), name)
            subsets = subsets[subsets.index('guest_subsets = {'):]
            self.assertEqual(subsets[:subsets.index('}')].split()[3:], ['kehillah_for', 'kehillah_undecided', 'kehillah_against'])

    # The game gathers a tooltip's lines by whom they are about: a heading of the
    # reader's and names in their own scopes come apart (live, 2026-12-24).
    def test_lists_in_tooltips_are_all_the_readers_lines(self):
        for path in ('kehillah_motion_effects.txt', 'kehillah_sanhedrin_rites_effects.txt', 'kehillah_sanhedrin_road_effects.txt', 'kehillah_reception_effects.txt'):
            code = re.sub('#.*', '', source(EFFECTS + path))
            for line in re.findall(r'(?m)^.*custom_tooltip = kehillah_(?:synod_roll_name|hc_rite_name|hc_why_\w+|rd_name|rd_town_name|reception_refuser_name)\b.*$', code):
                self.assertIn('root = { custom_tooltip', line, path)
        self.assertIn('root = { custom_tooltip = kehillah_reception_refuser_name }', source('events/kehillah_reception_events.txt'))

    # A message of the kind "text and effect" without a text of its own prints a
    # raw key, whatever its effects say (live, 2026-12-24).
    def test_no_message_prints_a_raw_key(self):
        seen = 0
        for path, code in scripts('common', 'events'):
            for body in bodies(code, 'send_interface_toast'):
                if re.search(r'type = event_\w*(?:text_and_effect|with_text)', body):
                    self.assertIn('desc = ', body, (path.name, body[:160]))
                    seen += 1
        self.assertGreater(seen, 10)

    # Vanilla writes the number after each reason for an answer.
    def test_every_reason_for_an_answer_shows_its_number(self):
        texts = {}
        for path in (ROOT / 'localization/english').glob('kehillah_*.yml'):
            texts.update(re.findall(r'(?m)^ ([\w.]+):\d* "(.*)"', path.read_text(encoding='utf-8-sig')))
        for folder, name in (('common/character_interactions', 'ai_accept'), ('common/activities/activity_types', 'guest_join_chance')):
            for path, code in scripts(folder):
                for body in bodies(code, name):
                    for key in re.findall(r'desc = (\w+)', body):
                        if key in texts:
                            self.assertIn('$VALUE', texts[key], (path.name, key))

    # Vanilla lets a head of faith rule on tenets alone; here it takes the College.
    def test_the_nasi_does_not_rule_on_tenets_alone(self):
        code = source('common/decisions/dlc_decisions/pam/zz_kehillah_tenet_stance_override.txt')
        for name in ('pam_permit_tenet_decision', 'pam_prohibit_tenet_decision'):
            shown = child(child(parse(block(code, name)), name), 'is_shown')
            self.assertIn(('NOT', '=', [('kehillah_is_sanhedrin_head_trigger', '=', 'yes')]), shown)

    # An event's trigger is read every frame while it is open, after its opening
    # has saved the same name for good: 1,465 errors in one letter (2026-12-24).
    def test_no_trigger_saves_for_a_moment_what_is_saved_for_good(self):
        names = set()
        for _, code in scripts('common', 'events'):
            names |= set(re.findall(r'\bsave_scope(?:_value)?_as = (?:\{ name = )?(kehillah_(?:rd|rc|hc|mo|mt|synod)_\w+)', code))
        for path, code in scripts('events'):
            if 'debug' in path.name:
                continue
            for body in re.findall(r'(?ms)^\ttrigger = \{(.*?)^\t\}', code):
                for name in re.findall(r'save_temporary_scope(?:_value)?_as = (?:\{ name = )?(\w+)', body):
                    self.assertNotIn(name, names, path.name)

    # A decision's tooltip runs its effects every frame, hidden ones too.
    def test_the_court_is_restored_in_an_event(self):
        decision = block(source('common/decisions/kehillah_sanhedrin_decisions.txt'), 'kehillah_restore_sanhedrin_decision')
        self.assertNotIn('kehillah_sanhedrin_restore_effect', re.sub('#.*', '', decision))
        self.assertIn('trigger_event = kehillah_sanhedrin_founding.0001', decision)

    def test_the_agenda_offers_waiting_matters_first_and_always_a_way_out(self):
        agenda = event('kehillah_sitting.0100')
        options = [v for k, _, v in agenda if k == 'option']
        self.assertEqual(len(options), 11)  # three matters, the other rites', four kinds, ordination, going on, calling it off
        self.assertEqual({v for k, _, v in walk(agenda) if k == 'trigger_event'},
                         {'kehillah_reform.0001', 'kehillah_sitting.0109', 'kehillah_sitting.0110', 'kehillah_sitting.0111', 'kehillah_sitting.0112'})
        # What the other rites ask is the Sanhedrin's alone.
        self.assertIn(('kehillah_hc_others_ask_here_trigger', '=', 'yes'), child(options[3], 'trigger'))
        # One way out at a Gaon's gathering, the other at a sitting: always one.
        self.assertEqual(child(options[-2], 'trigger'), [('kehillah_at_gaons_gathering_trigger', '=', 'yes')])
        self.assertEqual(child(options[-1], 'trigger'), [('NOT', '=', [('kehillah_at_gaons_gathering_trigger', '=', 'yes')])])

    def test_every_step_ends_when_it_is_answered(self):
        for number in ('0120', '0121', '0122', '0123'):
            for option in (v for k, _, v in event('kehillah_sitting.' + number) if k == 'option'):
                self.assertIn('kehillah_sitting_next_effect', keys(option), number)

    def test_the_ruling_takes_effect_before_it_is_shown(self):
        ruling = event('kehillah_sitting.0123')
        self.assertIn('kehillah_sitting_rule_effect', keys(child(ruling, 'immediate')))
        self.assertNotIn('kehillah_sitting_rule_effect', keys(child(ruling, 'option')))
        self.assertIn('kehillah_sitting_rollcall_tt_effect', keys(child(ruling, 'option')))

    def test_a_tenet_is_removed_only_when_the_new_one_can_be_taken(self):
        apply = block(source(EFFECTS + 'kehillah_motion_effects.txt'), 'kehillah_motion_apply_to_rite_effect')
        first = child(child(parse(apply), 'kehillah_motion_apply_to_rite_effect'), 'if')
        self.assertIn(('kehillah_motion_rite_can_take_trigger', '=', 'yes'), child(first, 'limit'))
        self.assertEqual(apply.count('remove_rite_tenet'), 1)
        self.assertIn('kehillah_reform_pair_valid_trigger', block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_motion_rite_can_take_trigger'))

    def test_the_whole_choice_reaches_the_motion(self):
        put = block(source(EFFECTS + 'kehillah_reform_effects.txt'), 'kehillah_reform_put_motion_effect')
        for name in ('kind', 'subject', 'controversy', 'action', 'drop', 'bringer'):
            self.assertIn('name = kehillah_mo_' + name, put)
        for action in ('permit', 'forbid', 'lift', 'core'):
            self.assertIn('value = flag:' + action, put)

    def test_what_binds_the_whole_faith_takes_two_thirds(self):
        carried = block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_sitting_carried_trigger')
        self.assertIn('multiply = 2', carried)
        self.assertIn('var:kehillah_votes_for > var:kehillah_votes_against', carried)

    def test_a_delegate_has_one_side_and_one_vote(self):
        text = source(EFFECTS + 'kehillah_motion_effects.txt')
        join = block(text, 'kehillah_sitting_join_side_effect')
        for side in ('for', 'against', 'undecided'):
            self.assertIn(f'kehillah_sitting_leave_side_effect = {{ SIDE = {side} }}', join)
        self.assertLess(join.rindex('kehillah_sitting_leave_side_effect'), join.index('add_to_guest_subset'))
        self.assertEqual(block(text, 'kehillah_sitting_vote_effect').count('kehillah_sitting_cast_effect'), 4)

    def test_a_tooltip_reads_no_question_that_was_not_asked(self):
        asked = block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_matter_of_open_trigger')
        self.assertLess(asked.index('text = kehillah_matter_open_tt'), asked.index('var:kehillah_mt_kind_$N$'))
        for line in source('localization/english/kehillah_reform_l_english.yml').split('\n'):
            if '_tt:0' in line:
                self.assertNotIn('ROOT.', line)

    def test_the_refusers_share_one_entry(self):
        refused = block(source('common/important_actions/kehillah_matter_actions.txt'), 'action_kehillah_ruling_refused')
        self.assertIn('type = action', refused)
        self.assertIn('combine_into_one = yes', refused)
        loc = source('localization/english/kehillah_reception_l_english.yml')
        for key in ('group_name', 'group_label', 'group_description', 'label'):
            self.assertIn(f' action_kehillah_ruling_refused_combined_{key}:0', loc)

    def test_the_rest_belongs_to_the_rite(self):
        text = source(TRIGGERS + 'kehillah_motion_triggers.txt')
        self.assertIn('rite ?= { NOT = { has_variable = kehillah_rite_ruling_rest } }', block(text, 'kehillah_rite_rested_trigger'))
        self.assertIn('kehillah_scholarly_rite_head_can_convene_trigger = yes', block(text, 'kehillah_synod_can_host_trigger'))

    def test_a_leader_is_banned_by_a_gathering_a_gaon_the_head_or_the_nasi(self):
        ban = block(source('common/character_interactions/kehillah_cherem_interactions.txt'), 'kehillah_pronounce_cherem_interaction')
        self.assertIn('limit = { kehillah_cherem_protected_leader_trigger = yes }', ban)
        self.assertIn('kehillah_shares_rite_trigger', block(source(TRIGGERS + 'kehillah_cherem_triggers.txt'), 'kehillah_synod_herem_target_trigger'))

    # Live, 2026-12-24.
    def test_the_court_sits_at_its_seat_and_says_so(self):
        def rule_of(kind):
            return next(bodies(source(f'common/activities/activity_types/kehillah_{kind}.txt'), 'is_location_valid'))
        seat = rule_of('sanhedrin')
        self.assertIn('kehillah_sanhedrin_venue_trigger = yes', seat)
        self.assertNotIn('domicile', seat)
        for kind in ('synod', 'sanhedrin'):
            self.assertIn(f'text = kehillah_{kind}_not_here_tt', rule_of(kind))

    def test_a_member_on_the_road_keeps_his_seat(self):
        near = block(source(TRIGGERS + 'kehillah_sanhedrin_triggers.txt'), 'kehillah_sanhedrin_in_nasi_range_trigger')
        self.assertLess(near.index('domicile.domicile_location'), near.index('location ?='))
        self.assertLess(near.index('capital_province = {'), near.index('location ?='))

    def test_only_a_rabbinic_holder_of_the_seat_is_nasi(self):
        hooks = source('common/on_action/kehillah_synod_on_actions.txt')
        gain = block(hooks, 'kehillah_sanhedrin_on_title_gain')
        self.assertLess(gain.index('faith = faith:rabbinic_faith'),
                        gain.index('kehillah_sanhedrin_install_nasi_effect = yes'))
        # At once: a day later the engine has put the loser on a church
        # government, and the end of the headship ended the game.
        self.assertIn('else = { kehillah_sanhedrin_lapse_effect = yes }', gain)
        back = block(hooks, 'kehillah_landed_on_government_change')
        self.assertIn('scope:old_government = government_type:kehillah_landed_government', back)
        self.assertIn('kehillah_reconcile_landed_government_effect = yes', back)

    def test_a_rite_that_splits_off_is_named(self):
        split = block(source(EFFECTS + 'kehillah_sanhedrin_rites_effects.txt'), 'kehillah_hc_split_effect')
        self.assertLess(split.index('save_scope_as = kehillah_hc_town'), split.index('set_rite_name'))
        self.assertLess(split.index('set_rite_name'), split.index('kehillah_hc_news_split_t'))

    def test_the_sanhedrins_doctrines_reach_every_rite_and_leave_every_rite(self):
        effect = block(source(EFFECTS + 'kehillah_sanhedrin_effects.txt'), 'kehillah_sanhedrin_set_rite_doctrines_effect')
        self.assertIn('kehillah_rites_remember_effect = yes', effect)
        # One doctrine at a time, and the rites are brought together after each.
        self.assertLess(effect.index('$CLERGY$'), effect.index('$HEAD$'))
        self.assertEqual(effect.count('kehillah_rites_keep_together_effect = yes'), 2)
        self.assertNotIn('rite:', effect)

    def test_a_ruling_never_puts_a_rite_outside_the_faith(self):
        kin = source(EFFECTS + 'kehillah_rite_kinship_effects.txt')
        remember = block(kin, 'kehillah_rites_remember_effect')
        keep = block(kin, 'kehillah_rites_keep_together_effect')
        self.assertIn('every_faith_rite', remember)
        self.assertIn('set_parent_faith = { target = faith:rabbinic_faith }', keep)
        # Giving up the Oral Torah still leaves the faith.
        self.assertIn('kehillah_rite_stays_in_the_faith_trigger = yes', keep)
        stays = block(source('common/scripted_triggers/kehillah_rite_tradition_triggers.txt'), 'kehillah_rite_stays_in_the_faith_trigger')
        self.assertIn('kehillah_rite_rabbanite_trigger = yes', stays)
        self.assertNotIn('always = yes', stays)
        for path, name in (('kehillah_motion_effects.txt', 'kehillah_motion_apply_to_rite_effect'),
                           ('kehillah_reception_effects.txt', 'kehillah_reception_undo_effect')):
            effect = block(source(EFFECTS + path), name)
            self.assertLess(effect.index('kehillah_rites_remember_effect = yes'), effect.index('rite_tenet = '), name)
            self.assertGreater(effect.index('kehillah_rites_keep_together_effect = yes'), effect.rindex('change_rite_doctrine = '), name)

    def test_a_flag_kept_in_a_variable_is_saved_as_a_scope(self):
        # save_scope_value_as can't read a flag out of a variable: it saves
        # nothing, and the question of belief was announced as a ban.
        code = source(EFFECTS + 'kehillah_motion_effects.txt')
        self.assertIn('scope:kehillah_motion.var:kehillah_mo_action = { save_scope_as = kehillah_mo_what }', code)
        self.assertIn('scope:activity.var:kehillah_mo_result = { save_scope_as = kehillah_mo_outcome }', code)
        for path, text in scripts('common/scripted_effects', 'events'):
            for name in ('kehillah_mo_action', 'kehillah_mo_result'):
                self.assertNotRegex(text, r'save_scope_value_as = \{[^{}]*value = [\w:.]*var:' + name, path.name)

    def test_a_landed_stand_in_is_not_taken_for_the_head(self):
        # In an activity type's conditions root is whoever plans it. For an AI
        # head that is his lord, so what the head must have is read from him.
        quorum = block(source(TRIGGERS + 'kehillah_synod_triggers.txt'), 'kehillah_synod_region_has_quorum_trigger')
        judges = block(source('common/script_values/kehillah_script_values.txt'), 'kehillah_bet_din_available_co_judges_value')
        for text, host in ((quorum, 'kehillah_quorum_host'), (judges, 'kehillah_judges_host')):
            code = re.sub('#.*', '', text)
            self.assertIn(f'save_temporary_scope_as = {host}', code)
            self.assertIn(f'scope:{host}', code.split('save_temporary_scope_as', 1)[1])
            self.assertNotRegex(code, r'\broot\b')

    def test_nobody_on_the_road_is_seated(self):
        # Between the choice and the hand-over he may have set out (live, 2026-12-24).
        for path, name in (('kehillah_sitting_effects.txt', 'kehillah_sitting_handoff_effect'),
                           ('kehillah_kallah_effects.txt', 'kehillah_kallah_stand_in_handoff_effect'),
                           ('kehillah_bet_din_ai_effects.txt', 'kehillah_bet_din_stand_in_handoff_effect')):
            code = block(source(EFFECTS + path), name)
            before = code[:code.index('add_to_activity_without_travel')]
            self.assertIn('is_travelling = no', before, name)
            self.assertIn('location = root.activity_location', before.replace('domicile_location = root', ''), name)
        guests = block(source(TRIGGERS + 'kehillah_bet_din_ai_triggers.txt'), 'kehillah_bet_din_ai_guest_candidate_trigger')
        self.assertIn('is_travelling = no', guests)

    def test_the_conclusion_speaks_of_a_ruling_only_when_there_is_one(self):
        for kind in ('synod', 'sanhedrin'):
            text = source(f'common/activities/activity_types/kehillah_{kind}.txt')
            self.assertRegex(text, r'kehillah_mo_result \?= flag:passed \}\s*desc = activity_kehillah_%s_conclusion_desc\s' % kind)
            self.assertIn(f'desc = activity_kehillah_{kind}_conclusion_desc_nothing', text)

    def test_the_panel_counts_the_host_and_knows_what_carries(self):
        # The panel said For (8) beside "For it: 9" (live, 2026-12-24).
        seats = block(source(EFFECTS + 'kehillah_motion_effects.txt'), 'kehillah_sitting_seat_sides_effect')
        self.assertIn('scope:host = { kehillah_sitting_join_side_effect = { SIDE = for } }', seats)
        score = block(source('common/script_values/kehillah_motion_values.txt'), 'kehillah_synod_score_value')
        self.assertIn('desc = KEHILLAH_STANCE_PRESIDES', score)
        # One rule for the vote and for the mark on the panel.
        carried = block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_sitting_carried_trigger')
        needed = block(source('common/script_values/kehillah_sitting_values.txt'), 'kehillah_sitting_share_needed_value')
        for text in (carried, needed):
            self.assertIn('kehillah_sitting_needs_two_thirds_trigger = yes', text)
        gui = source('gui/activity_window_widgets/kehillah_sitting_sides_widget.gui')
        self.assertIn("ScriptValue( 'kehillah_sitting_share_needed_value' )", gui)
        loc = source('localization/english/kehillah_sitting_l_english.yml')
        for key in set(re.findall(r'"(KEHILLAH_SIDES?_[A-Z_]+)"', gui)):
            self.assertIn(f' {key}:0 "', loc, key)

    def test_no_rite_is_left_for_vanillas_end_of_polygamy(self):
        # Vanilla's yearly check reads the main rite: the Nasi's own, once the
        # Sanhedrin stands (live, 2026-12-24).
        marks = block(source(EFFECTS + 'kehillah_synod_effects.txt'), 'kehillah_rites_rule_on_marriage_effect')
        self.assertIn('every_faith_rite', marks)
        call = 'kehillah_rites_rule_on_marriage_effect = yes'
        hooks = source('common/on_action/kehillah_synod_on_actions.txt')
        for hook in ('kehillah_synod_on_game_start', 'kehillah_appoint_new_rite_leader'):
            self.assertIn(call, block(hooks, hook), hook)
        self.assertIn(call, block(source(EFFECTS + 'kehillah_sanhedrin_effects.txt'), 'kehillah_sanhedrin_restore_effect'))

    def test_the_head_is_host_before_he_could_be_a_guest(self):
        for name in ('kehillah_bet_din_ai_effects.txt', 'kehillah_kallah_effects.txt', 'kehillah_sitting_effects.txt'):
            text = source(EFFECTS + name)
            self.assertLess(text.index('set_activity_host = '), text.index('add_to_activity_without_travel = root'), name)

    def test_a_poor_ai_gaon_still_gathers_his_people(self):
        for name in ('kehillah_kallah', 'kehillah_olives'):
            gate = block(source('common/scripted_triggers/%s_triggers.txt' % name), name + '_ai_can_host_trigger')
            self.assertNotIn('kehillah_kallah_gold_cost_value', gate, name)
        pays = block(source('common/script_values/kehillah_kallah_values.txt'), 'kehillah_kallah_ai_pays_value')
        self.assertIn('max = kehillah_communal_funds_value', pays)

    def test_nobody_writes_himself_a_charter(self):
        queue = block(source(EFFECTS + 'kehillah_host_charter_effects.txt'), 'kehillah_queue_charter_notification_effect')
        self.assertIn('NOT = { this = domicile.domicile_location.county.holder.top_liege }', queue)
        self.assertIn('limit = { this = scope:kehillah_charter_receiver }', queue)

    def test_a_lost_question_is_not_a_success(self):
        # "Too few of them came", answered "So it is written", and the intent
        # to win them over had Succeeded (live, 2026-12-24).
        intent = block(source('common/activities/intents/kehillah_sitting_intents.txt'), 'kehillah_sitting_preside_intent')
        self.assertNotIn('auto_complete', intent)
        rule = block(source(EFFECTS + 'kehillah_motion_effects.txt'), 'kehillah_sitting_rule_effect')
        self.assertRegex(rule, r'kehillah_sitting_ruling_stands_trigger = yes\s+has_activity_intent = \w+\s+\}\s+complete_activity_intent = yes')
        # A ruling of the Sanhedrin goes to the rites and is not "applied".
        stands = block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_sitting_ruling_stands_trigger')
        self.assertIn('exists = scope:kehillah_hc_outcome', stands)
        page = block(source('events/kehillah_sitting_events.txt'), 'kehillah_sitting.0123')
        self.assertRegex(page, r'NOT = \{ kehillah_sitting_ruling_stands_trigger = yes \} \}\s+text = kehillah_sitting\.0123\.b')

    def test_the_college_comes_and_the_panel_says_when_too_few_did(self):
        court = source('common/activities/activity_types/kehillah_sanhedrin.txt')
        self.assertIn('desc = KEHILLAH_SANHEDRIN_GUEST_MEMBER', court)
        self.assertIn('max_guest_arrival_delay_time = { months = 8 }', court)
        self.assertNotIn('KEHILLAH_SANHEDRIN_GUEST_MEMBER', source('common/activities/activity_types/kehillah_synod.txt'))
        gui = source('gui/activity_window_widgets/kehillah_sitting_sides_widget.gui')
        self.assertIn("ScriptValue( 'kehillah_sitting_voices_short_value' )", gui)

    def test_every_page_of_the_agenda_has_a_face(self):
        # The pages on belief had none (live, 2026-12-24).
        events = source('events/kehillah_reform_events.txt')
        for number in ('0001', '0002', '0003'):
            self.assertIn('left_portrait = { character = root', block(events, f'kehillah_reform.{number}'), number)

    def test_a_ruling_in_exile_does_not_come_from_the_mount(self):
        page = block(source('events/kehillah_olives_events.txt'), 'kehillah_olives.0015')
        self.assertRegex(page, r'kehillah_olives_in_exile_trigger = yes \} desc = kehillah_olives\.0015\.t_exile')

    def test_a_player_is_invited_only_once(self):
        # The stand-in's own guest rules have asked him already.
        gather = block(source(EFFECTS + 'kehillah_sitting_effects.txt'), 'kehillah_sitting_ai_gather_effect')
        self.assertRegex(gather, r'NOT = \{ any_invited_activity = \{ this = scope:activity \} \}[^}]*\}\s*\}?\s*invite_to_activity')
        kallah = source(EFFECTS + 'kehillah_kallah_effects.txt')
        self.assertLess(kallah.index('NOT = { any_invited_activity = { this = scope:activity } }'), kallah.index('invite_to_activity'))

    def test_the_ruling_shows_what_it_changed_and_who_voted_how(self):
        for number in ('0123', '0132'):
            text = block(source('events/kehillah_sitting_events.txt'), 'kehillah_sitting.' + number)
            option = text[text.index('option = {'):]
            self.assertIn('kehillah_sitting_change_tt_effect = yes', option)
            self.assertIn('kehillah_sitting_rollcall_tt_effect = yes', option)
        # Nobody is left undecided on the panel once he has voted.
        cast = block(source(EFFECTS + 'kehillah_motion_effects.txt'), 'kehillah_sitting_cast_effect')
        self.assertLess(cast.index('kehillah_sitting_join_side_effect = { SIDE = $SIDE$ }'), cast.index('kehillah_voted_$SIDE$'))

    def test_a_certain_side_shows_in_the_number(self):
        # The accused stood under Against with +30 (live, 2026-12-24).
        score = block(source('common/script_values/kehillah_motion_values.txt'), 'kehillah_synod_score_value')
        self.assertRegex(score, r'kehillah_sitting_accused_trigger = yes \}\s*subtract = \{ value = kehillah_stance_certain desc = KEHILLAH_STANCE_ACCUSED')
        self.assertRegex(score, r'kehillah_sitting_bringer_trigger = yes \}\s*add = \{ value = kehillah_stance_certain desc = KEHILLAH_STANCE_BROUGHT')

    def test_a_threat_comes_on_top_of_persuasion(self):
        code = re.sub('#.*', '', source('common/character_interactions/kehillah_assent_interactions.txt'))
        said = [m for m in bodies(code, 'modifier') if 'kehillah_assent_persuade_value' in m]
        self.assertTrue(said)
        for modifier in said:
            self.assertNotRegex(modifier, r'threat|intimidat', modifier)

    def test_the_second_letter_does_not_claim_that_all_others_agreed(self):
        letter = block(source('events/kehillah_reception_events.txt'), 'kehillah_reception.0011')
        self.assertLess(letter.index('kehillah_reception.0011.desc.ask_some'), letter.rindex('desc = kehillah_reception.0011.desc.ask\n'))
        self.assertIn('variable = kehillah_rc_refusers count >= 2', letter)

    def test_practice_is_bounded(self):
        # Five practices and the way back; .0109 also opens the Sanhedrin's .0113.
        for number, options in (('0109', 7), ('0113', 6), ('0141', 6)):
            page = event('kehillah_sitting.' + number)
            self.assertEqual(sum(k == 'option' for k, _, _ in page), options)

    def test_every_text_exists_and_no_text_is_left_over(self):
        text = source('localization/english/kehillah_sitting_l_english.yml')
        have = set(re.findall(r'(?m)^ ([\w.]+):0', text))
        # The Sanhedrin's own pages are written with its rulings, and ordination's with the road to it.
        have_too = set(re.findall(r'(?m)^ ([\w.]+):0', source('localization/english/kehillah_sanhedrin_rites_l_english.yml')
                                  + '\n' + source('localization/english/kehillah_sanhedrin_road_l_english.yml')))
        self.assertEqual(have & have_too, set())
        code = source('events/kehillah_sitting_events.txt')
        asked = set(re.findall(r'(?:title|desc|name|text|opening|custom_tooltip) = (kehillah_(?:sitting|matter|motion_text)[\w.]*)', code))
        self.assertEqual(asked - have - have_too, set())
        everything = code + ''.join(source(p.relative_to(ROOT).as_posix()) for d in ('common', 'gui') for p in (ROOT / d).rglob('kehillah_*')
                                    if p.suffix in ('.txt', '.gui') and re.search('sitting|matter|motion|synod|sanhedrin|reform|canon', p.name))
        lost = {k for k in have if k.startswith(('kehillah_', 'KEHILLAH_')) and not re.search(r'(?<![\w.])' + re.escape(k) + r'(?![\w.])', everything)
                and not k.endswith(('_desc', '_notification'))}
        self.assertEqual({k for k in lost if not re.match(r'kehillah_matter_[123]_|kehillah_sitting_swing_|kehillah_canon_(?:receive|withdraw)_tt|KEHILLAH_SIDE', k)}, set())

    def test_a_book_is_received_by_a_list_that_standing_reads(self):
        standing = source('common/script_values/kehillah_library_standing_values.txt')
        sys.path.insert(0, str(ROOT / 'scripts'))
        import kehillah_library_catalog as catalog
        works = catalog.load()[1]
        for work in catalog.canon_candidates(works):
            self.assertEqual(standing.count(f'name = kehillah_canon_received target = flag:{work} }}'), 2, work)
        for name in ('kehillah_lib_standing_-', 'kehillah_lib_rite_standing_-'):
            self.assertIn('kehillah_canon_received target = scope:kehillah_bk', block(standing, name))
        self.assertNotIn('has_variable = kehillah_canon_work', standing)
        canon = source(EFFECTS + 'kehillah_canon_effects.txt')
        self.assertIn('name = kehillah_canon_received', block(canon, 'kehillah_canon_receive_effect'))
        self.assertIn('count >= kehillah_canon_masters', block(canon, 'kehillah_canon_consider_effect'))
        take = block(source(TRIGGERS + 'kehillah_motion_triggers.txt'), 'kehillah_motion_rite_can_take_trigger')
        self.assertLess(take.index('kehillah_canon_ready'), take.index('kehillah_canon_received'))

    def test_a_received_book_is_not_quarrelled_over(self):
        self.assertIn('kehillah_canon_received target = flag:$KEY$', source(TRIGGERS + 'kehillah_machloket_triggers.txt'))
        self.assertIn('kehillah_canon_received target = scope:kehillah_bk', source(TRIGGERS + 'kehillah_open_book_generated_triggers.txt'))
        self.assertIn('kehillah_mk_active', block(source(EFFECTS + 'kehillah_canon_generated_effects.txt'), 'kehillah_canon_rite_yearly_effect'))

    def test_a_book_in_text_is_named_by_the_one_helper(self):
        text = source('localization/english/kehillah_sitting_l_english.yml')
        helper = source('common/customizable_localization/kehillah_work_in_scope_custom_loc.txt')
        names = source('localization/english/kehillah_book_object_l_english.yml')
        used = set(re.findall(r'KehillahWorkIn_(\w+)', text))
        self.assertEqual(len(used), 9)
        for scope in used:
            self.assertIn(f'KehillahWorkIn_{scope} = {{', helper)
            for kind in ('book', 'work'):
                self.assertEqual(names.count(f' kehillah_{kind}_in_{scope}:0 '), 1)
        self.assertNotIn('kehillah_work_in_', text)

    def test_the_ai_does_not_give_up_books(self):
        out = [o for o in walk(event('kehillah_sitting.0111')) if o[0] == 'option' and ('name', '=', 'kehillah_canon_withdraw_out') in o[2]]
        self.assertEqual(len(out), 1)
        self.assertEqual(child(child(out[0][2], 'ai_chance'), 'base'), '0')
        self.assertIn('is_ai = no', block(source(TRIGGERS + 'kehillah_canon_triggers.txt'), 'kehillah_canon_has_question_trigger'))

    def test_no_odds_or_numbers_in_the_story(self):
        text = source('localization/english/kehillah_sitting_l_english.yml')
        for key, value in re.findall(r'(?m)^ (kehillah_sitting\.\d{4}[\w.]*):0 "(.*)"', text):
            self.assertNotRegex(value, r'\d|%|takkanah', key)

    def test_picker_is_native_known_data_and_has_bounded_pages(self):
        text = source('common/scripted_effects/kehillah_reform_effects.txt')
        picker = block(text, 'kehillah_reform_pick_pressing_effect')
        self.assertIn('ordered_character_tenet', picker)
        self.assertIn('knowledge_filter = known', picker)
        self.assertIn('max = 3', picker)
        self.assertIn('is_target_in_variable_list', picker)
        self.assertIn('add_to_variable_list', picker)
        # Catalogue compatibility is allowed in a separate bridge, never in enumeration.
        self.assertNotRegex(picker, r'tenet:tenet_\w+')
        events = source('events/kehillah_reform_events.txt')
        page = child(parse(block(events, 'kehillah_reform.0001')), 'kehillah_reform.0001')
        self.assertEqual(sum(key == 'option' for key, _, _ in page), 5)
        self.assertIn('ordered_rite_tenet', block(events, 'kehillah_reform.0003'))

    def test_faith_scope_actions_require_sanhedrin_but_core_does_not(self):
        text = source('common/scripted_triggers/kehillah_reform_triggers.txt')
        for action in ('permit', 'ban', 'lift'):
            self.assertIn('kehillah_is_sanhedrin_head_trigger = yes', block(text, f'kehillah_reform_can_{action}_trigger'))
        core = block(text, 'kehillah_reform_can_core_trigger')
        self.assertNotIn('kehillah_is_sanhedrin_head_trigger', core)
        self.assertIn('knows_tenet = $TENET$', core)
        core += block(text, 'kehillah_reform_rite_could_core_trigger')
        self.assertIn('rite_can_choose_tenet', core)
        self.assertIn('kehillah_temple_service_available_trigger', core)
        self.assertIn('has_character_flag = kehillah_prophetic_calling', core)

    def test_native_names_replace_stale_literal_tenet_labels(self):
        text = source('localization/english/kehillah_reform_l_english.yml')
        for i in range(1, 4):
            self.assertIn(f'kehillah_reform_pick_{i}.GetName( ROOT.Char.GetRite )', text)
            self.assertIn(f'kehillah_reform_drop_{i}.GetName( ROOT.Char.GetRite )', text)
        self.assertNotIn('$EFFECT_LIST_BULLET$', text)
        self.assertNotIn('active debate', text.lower())

    def test_geonic_vacancy_is_filled_from_eligible_same_rite_seats(self):
        effects = source('common/scripted_effects/kehillah_rite_head_effects.txt')
        choosing = block(effects, 'kehillah_choose_rite_leader_effect')
        self.assertIn('NOT = { kehillah_has_appointed_rite_head_trigger = yes }', choosing)
        self.assertIn('kehillah_rite_leader_eligible_trigger = { OFFICE = scope:kehillah_electing_rite }', choosing)
        self.assertNotIn('title:d_kehillah_gaonate', choosing)
        eligible = block(source('common/scripted_triggers/kehillah_rite_head_triggers.txt'), 'kehillah_rite_leader_eligible_trigger')
        self.assertIn('rite = $OFFICE$', eligible)
        self.assertIn('kehillah_leads_geonic_academy_trigger = yes', eligible)
        self.assertNotIn('flag:eretz_yisrael', eligible)

    def test_older_historical_rites_repair_lay_defaults_once(self):
        effects = source('common/scripted_effects/kehillah_rite_head_effects.txt')
        refresh = block(effects, 'kehillah_refresh_rite_leadership_effect')
        self.assertIn('NOT = { has_variable = kehillah_rite_leadership_defaults_applied }', refresh)
        self.assertIn('this = rite:rabbinism kehillah_is_yerushalmi_rite_trigger = yes', refresh)
        self.assertIn('this = rite:merkabah', refresh)
        self.assertIn('kehillah_rite_has_legacy_leadership_default_trigger = yes', refresh)
        self.assertIn('set_variable = kehillah_rite_leadership_defaults_applied', refresh)
        triggers = source('common/scripted_triggers/kehillah_rite_head_triggers.txt')
        self.assertIn('rite_has_doctrine = kehillah_lay_rite_leadership',
                      block(triggers, 'kehillah_rite_has_legacy_leadership_default_trigger'))

    def test_faith_window_reads_the_viewed_rites_own_head(self):
        gui = source('gui/window_faith.gui')
        self.assertIn("Rite.MakeScope.Var( 'kehillah_rite_head_seat' ).Title.GetHolder", gui)
        self.assertIn("Rite.MakeScope.Var( 'kehillah_rite_head_person' ).Char", gui)
        for state in ('geonic', 'personal', 'vacant', 'managed'):
            self.assertIn(f"GetScriptedGui( 'kehillah_faith_{state}_rite_head' ).IsShown( "
                          "GuiScope.SetRoot( GetPlayer.MakeScope ).AddScope( 'rite', Rite.MakeScope ).End )", gui)


if __name__ == '__main__':
    unittest.main()
