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
            for _, _, phase in phases:
                # on_phase_active runs once for each guest; only the host acts.
                only = child(child(phase, 'on_phase_active'), 'if')
                self.assertIn(('this', '=', 'scope:host'), child(only, 'limit'))
                self.assertEqual([k for k, _, _ in child(phase, 'on_phase_active')], ['if'])
            subsets = block(source(f'common/activities/activity_types/kehillah_{kind}.txt'), name)
            subsets = subsets[subsets.index('guest_subsets = {'):]
            self.assertEqual(subsets[:subsets.index('}')].split()[3:], ['kehillah_for', 'kehillah_undecided', 'kehillah_against'])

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

    def test_the_rest_belongs_to_the_rite(self):
        text = source(TRIGGERS + 'kehillah_motion_triggers.txt')
        self.assertIn('rite ?= { NOT = { has_variable = kehillah_rite_ruling_rest } }', block(text, 'kehillah_rite_rested_trigger'))
        self.assertIn('kehillah_scholarly_rite_head_can_convene_trigger = yes', block(text, 'kehillah_synod_can_host_trigger'))

    def test_a_leader_is_banned_by_a_gathering_a_gaon_the_head_or_the_nasi(self):
        ban = block(source('common/character_interactions/kehillah_cherem_interactions.txt'), 'kehillah_pronounce_cherem_interaction')
        self.assertIn('limit = { kehillah_cherem_protected_leader_trigger = yes }', ban)
        self.assertIn('kehillah_shares_rite_trigger', block(source(TRIGGERS + 'kehillah_cherem_triggers.txt'), 'kehillah_synod_herem_target_trigger'))

    def test_the_sanhedrins_doctrines_reach_every_rite_and_leave_every_rite(self):
        effect = block(source(EFFECTS + 'kehillah_sanhedrin_effects.txt'), 'kehillah_sanhedrin_set_rite_doctrines_effect')
        self.assertIn('every_faith_rite', effect)
        self.assertNotIn('rite:', effect)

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
