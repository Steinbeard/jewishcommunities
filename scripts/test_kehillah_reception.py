"""A Gaon's ruling, and who follows it.

Source checks, not a substitute for the engine or a rendered UI. The spec is
docs/spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md, 7 and 8.
"""
import re
import unittest
from test_kehillah_faith_revision import source, parse, child
from test_kehillah_synod_consolidation import walk, keys
from kehillah_holiday_revision_build import block

EFFECTS = source('common/scripted_effects/kehillah_reception_effects.txt')
TRIGGERS = source('common/scripted_triggers/kehillah_reception_triggers.txt')
VALUES = source('common/script_values/kehillah_reception_values.txt')
EVENTS = source('events/kehillah_reception_events.txt')
LOC = source('localization/english/kehillah_reception_l_english.yml')


def event(n):
    name = f'kehillah_reception.{n}'
    return child(parse(block(EVENTS, name)), name)


class Reception(unittest.TestCase):
    def test_only_the_recognized_head_of_a_rested_rite_rules(self):
        may = block(TRIGGERS, 'kehillah_gaon_may_rule_trigger')
        for need in ('kehillah_is_geonic_rite_head_trigger = yes', 'kehillah_rite_rested_trigger = yes', 'NOT = { has_variable = kehillah_rc_open }'):
            self.assertIn(need, may)

    def test_the_whole_faith_is_bound_only_by_the_college(self):
        reform = source('common/scripted_triggers/kehillah_reform_triggers.txt')
        for act in ('permit', 'ban', 'lift'):
            self.assertIn('NOT = { kehillah_at_gaons_gathering_trigger = yes }', block(reform, f'kehillah_reform_can_{act}_trigger'))

    def test_the_ruling_is_not_worked_out_in_a_tooltip(self):
        for n in ('0001', '0010', '0011', '0020'):
            for option in (v for k, _, v in event(n) if k == 'option'):
                shown = [row for row in option if row[0] != 'hidden_effect']
                self.assertEqual({k for k in keys(shown) if k.startswith('kehillah_reception_')}, set(), n)
        self.assertIn('kehillah_reception_rule_effect', keys(child(event('0002'), 'immediate')))

    def test_everything_the_ruling_needs_passes_to_the_rite_and_is_cleared(self):
        carried = set(re.findall(r'carry_over_effect = \{ VAR = (\w+) \}', EFFECTS))
        cleared = set(re.findall(r'VAR = (\w+) \}', block(EFFECTS, 'kehillah_reception_forget_effect')))
        self.assertTrue({'kehillah_mo_kind', 'kehillah_mo_subject', 'kehillah_mo_drop', 'kehillah_rc_seat', 'kehillah_rc_rival'} <= carried)
        self.assertEqual(carried - cleared, set())
        self.assertTrue({'kehillah_rc_open', 'kehillah_rc_years'} <= cleared)

    def test_a_quarter_settles_and_a_half_overturns(self):
        close = block(EFFECTS, 'kehillah_reception_close_effect')
        self.assertIn('< { value = kehillah_reception_total_value divide = 4 }', close)
        self.assertIn('> { value = kehillah_reception_total_value divide = 2 }', close)
        self.assertEqual(close.count('kehillah_reception_undo_effect'), 1)
        self.assertLess(close.index('kehillah_reception_undo_effect'), close.index('flag:stands'))
        # Told before it is forgotten: the count and the outcome are saved first.
        self.assertLess(close.rindex('trigger_event'), close.index('kehillah_reception_forget_effect'))

    def test_an_overturned_ruling_goes_all_the_way_back(self):
        undo = block(EFFECTS, 'kehillah_reception_undo_effect')
        for act in ('remove_rite_tenet', 'add_rite_tenet', 'change_rite_doctrine', 'kehillah_canon_withdraw_effect', 'kehillah_canon_receive_effect'):
            self.assertIn(act, undo)
        # The author's town is not written to a second time.
        self.assertLess(undo.index('flag:restored'), undo.index('kehillah_canon_withdraw_effect'))

    def test_followers_leave_only_when_the_other_gaon_speaks(self):
        self.assertEqual(EFFECTS.count('kehillah_reception_unlist_effect = { LIST = followers }'), 1)
        self.assertIn('LIST = followers', block(EFFECTS, 'kehillah_reception_sway_effect'))

    def test_a_refuser_sends_neither_questions_nor_gifts(self):
        self.assertIn('kehillah_refuses_ruling_trigger', block(source('common/scripted_effects/kehillah_sheelah_effects.txt'), 'kehillah_sheelah_ai_pulse_effect'))
        self.assertIn('kehillah_reception_silent_in_reach_value', block(source('common/script_values/kehillah_kallah_values.txt'), 'kehillah_kallah_questions_count_value'))

    def test_the_interaction_shows_the_reasons_he_refused_for(self):
        whole = block(VALUES, 'kehillah_reception_score_value')
        parts = set(re.findall(r'add = (kehillah_\w+_value)', whole))
        self.assertEqual(len(parts), 6)
        ask = block(source('common/character_interactions/kehillah_assent_interactions.txt'), 'kehillah_seek_assent_interaction')
        for part in parts:
            wrapper = next(n for n in re.findall(r'(?m)^(kehillah_assent_\w+_value) = \{', VALUES) if f'add = {part}' in block(VALUES, n))
            self.assertIn('add = ' + wrapper, ask)

    def test_a_ban_costs_no_ruling(self):
        self.assertIn('flag:ban', block(TRIGGERS, 'kehillah_ruling_matter_open_trigger'))
        ban = block(EFFECTS, 'kehillah_gaon_ban_effect')
        self.assertNotIn('kehillah_rite_ruling_rest', ban)
        self.assertIn('kehillah_matter_settle_effect', ban)

    def test_every_answer_moves_the_gathering_on(self):
        for path, name in (('events/kehillah_kallah_events.txt', 'kehillah_kallah.0020'), ('events/kehillah_olives_events.txt', 'kehillah_olives.0020')):
            tree = child(parse(block(source(path), name)), name)
            for option in (v for k, _, v in tree if k == 'option'):
                self.assertTrue({'kehillah_sitting_next_effect', 'kehillah_gaon_takes_up_a_ruling_effect'} & keys(option), name)

    def test_every_text_exists_and_no_text_is_left_over(self):
        have = set(re.findall(r'(?m)^ ([\w.]+):0', LOC))
        code = EVENTS + EFFECTS + VALUES + source('common/character_interactions/kehillah_assent_interactions.txt') + source('common/important_actions/kehillah_matter_actions.txt')
        code += source('common/opinion_modifiers/kehillah_council_opinions.txt')
        code = re.sub(r'#.*', '', code)
        asked = set(re.findall(r'(?:title|desc|name|text|opening|custom|custom_tooltip|localization|notification_text) = (kehillah_(?:reception|seek_assent|gaon)[\w.]*|KEHILLAH_(?:RC|ASSENT)\w+)', code))
        self.assertEqual(asked - have, set())
        lost = {k for k in have if not re.search(r'(?<![\w.])' + re.escape(k) + r'(?![\w.])', code)}
        self.assertEqual({k for k in lost if not k.startswith('action_') and not k.endswith('_extra_icon') and k != 'kehillah_rec_lose_gatherings_tt'}, set())

    def test_no_option_tooltip_reads_root(self):
        for line in LOC.splitlines():
            if re.match(r' \w+_(?:tt|header|name|more):', line):
                self.assertNotIn('ROOT', line)


if __name__ == '__main__':
    unittest.main()
