"""Source contracts for eligibility, admission, and generated event integration.

These do not establish runtime engine scope/appointment behavior; use the hidden
arrival probes for that check in an isolated game.
"""
import re
import unittest

import kehillah_arrival_audiences as arrival
import kehillah_newcomers_ui as newcomers


def read(path):
    return (arrival.ROOT / path).read_text(encoding='utf-8-sig')


def body(text, key):
    loc = arrival.emp.span(text, key)
    assert loc, key
    return text[loc[1]:loc[2]]


class ArrivalContracts(unittest.TestCase):
    def test_native_restrictions_survive_preview_for_every_post(self):
        preview = read('common/scripted_triggers/kehillah_arrival_triggers.txt')
        for role in arrival.emp.ROLES:
            with self.subTest(role=role['id']):
                rule = body(preview, f'kehillah_arrival_{role["id"]}_candidate_trigger')
                for key in ('valid_character', 'valid_position'):
                    self.assertIn(arrival.native_rules(role, key), rule)
                self.assertNotIn('is_courtier_of = scope:liege', rule)
                self.assertIn('kehillah_employment_occupied_trigger = yes', rule)

    def test_gender_and_clerical_doctrine_regressions(self):
        text = read('common/scripted_triggers/kehillah_arrival_triggers.txt')
        mikvah = body(text, 'kehillah_arrival_mikvah_attendant_candidate_trigger')
        self.assertIn('scope:employee = { is_female = yes }', mikvah)
        self.assertIn('faith = scope:liege.faith', mikvah)
        sofer = body(text, 'kehillah_arrival_sofer_candidate_trigger')
        self.assertIn('kehillah_officer_clergy_gender_trigger = yes', sofer)
        fit = read('common/scripted_effects/kehillah_newcomers_fit_effects.txt')
        self.assertIn('kehillah_arrival_mikvah_attendant_candidate_trigger', fit)

    def test_all_appointments_recheck_native_eligibility_and_vacancy(self):
        text = read('events/kehillah_arrival_events.txt')
        for role in arrival.emp.ROLES:
            pos = role['position']
            self.assertEqual(text.count(f'can_be_employed_as = {pos} '), 2)
            # Twice in the option triggers (2026-12-19: the offer reads the stored
            # ranking and the vacancy, not the whole candidate trigger), twice
            # where the post is given.
            self.assertEqual(text.count(f'NOT = {{ employs_court_position = {pos} }}'), 4)
            self.assertNotIn(f'kehillah_arrival_{role["id"]}_candidate_trigger', text)
        self.assertNotIn('kehillah_arrival_job_3', text)
        # Never expose every ineligible role as an unavailable event option.
        self.assertEqual(text.count('show_as_unavailable'), 1)

    def test_no_job_welcome_retains_validity_policy_and_fare_guards(self):
        text = read('common/scripted_triggers/kehillah_arrival_triggers.txt')
        admit = body(text, 'kehillah_arrival_can_admit_trigger')
        self.assertIn('kehillah_roster_entry_valid_trigger = yes', admit)
        self.assertIn('kehillah_host_policy_allows_jewish_settlement_trigger = yes', admit)
        self.assertIn('treasury_or_gold >=', admit)
        self.assertNotIn('kehillah_business_has_vacancy_trigger', admit)
        self.assertNotIn('kehillah_household_can_take_newcomers_trigger', admit)

    def test_no_job_offer_can_be_reopened_and_refugees_stay_sheltered(self):
        gui = read('common/scripted_guis/kehillah_newcomers_gui.txt')
        for n in (1, 2, 3):
            entry = body(gui, f'kehillah_roster_take_in_{n}')
            self.assertIn('kehillah_arrival_open_effect = yes', entry)
            self.assertNotIn('kehillah_household_can_take_newcomers_trigger', entry)
            self.assertNotIn('kehillah_roster_slot_affordable_trigger', entry)
        refugees = read('events/kehillah_refugee_events.txt')
        self.assertLess(refugees.index('kehillah_refugees_take_in_effect = yes'),
                        refugees.index('kehillah_arrival_refugee_work_effect = yes'))
        followup = body(read('events/kehillah_arrival_events.txt'), 'kehillah_arrival.2')
        self.assertNotIn('kehillah_arrival_admit_effect', followup)
        self.assertNotIn('remove_short_term_gold', followup)

    def test_arrival_prose_uses_custom_loc_character_scope(self):
        loc = arrival.loc()
        for key in ('crowded', 'household', 'road', 'new'):
            line = next(line for line in loc.splitlines() if f'kehillah_arrival_reason_{key}:' in line)
            self.assertNotIn('kh_note_head.', line)
            self.assertIn('ROOT.Char.', line)
        description = next(line for line in loc.splitlines() if 'kehillah_arrival.1.desc:' in line)
        # The leader's custom loc, not the newcomer's: it reads what the ranking stored.
        self.assertIn("[ROOT.Char.Custom('KehillahArrivalWork')]", description)

    def test_options_hide_the_bookkeeping(self):
        # Moving in recalculates wages and taxes in two courts; unhidden, all
        # of it fills the option tooltip.
        text = read('events/kehillah_arrival_events.txt')
        options = text.split(' option = {')[1:]
        for option in options:
            # An event's last option runs to the end of that event only.
            option = option.split('\n}\n')[0]
            for effect in ('kehillah_arrival_admit_effect = yes', 'appoint_court_position = {'):
                if effect in option:
                    self.assertLess(option.index('hidden_effect = {'), option.index(effect))
        # Since 2026-12-18 admission runs once, in hidden event .10; every
        # option that previews it fires that event.
        self.assertEqual(text.count('kehillah_arrival_admit_tt_effect = yes'),
                         text.count('trigger_event = kehillah_arrival.10'))
        self.assertEqual(text.count('kehillah_arrival_admit_effect = yes'), 1)

    def test_the_newcomer_survives_the_move(self):
        # 2026-12-18: the household refresh repointed kh_note_head, so the
        # post and the roster cleanup went to another leader.
        admit = body(read('common/scripted_effects/kehillah_arrival_effects.txt'), 'kehillah_arrival_admit_effect')
        move = admit.index('kehillah_roster_move_in_effect = yes')
        again = admit.index('scope:kh_ros_head = { save_scope_as = kh_note_head }')
        self.assertLess(move, again)
        self.assertLess(again, admit.index('kehillah_roster_release_effect'))
        refresh = body(read('common/scripted_effects/kehillah_household_effects.txt'), 'kehillah_household_refresh_effect')
        self.assertIn('remove_from_list = kh_ref_seen', refresh)
        self.assertLess(refresh.index('save_scope_as = kh_ref_keep_note'),
                        refresh.index('scope:kh_ref_keep_note ?= { save_scope_as = kh_note_head }'))

    def test_generated_outputs_are_current(self):
        expected = {
            'common/scripted_triggers/kehillah_arrival_triggers.txt': arrival.triggers(),
            'common/scripted_effects/kehillah_arrival_effects.txt': arrival.effects(),
            'common/customizable_localization/kehillah_arrival_custom_loc.txt': arrival.custom_loc(),
            'events/kehillah_arrival_events.txt': arrival.events(),
            'localization/english/kehillah_arrival_l_english.yml': arrival.loc(),
            'common/scripted_effects/kehillah_newcomers_fit_effects.txt': newcomers.fit_effects(),
            'common/scripted_guis/kehillah_newcomers_gui.txt': newcomers.scripted_guis(),
        }
        for path, content in expected.items():
            with self.subTest(path=path):
                self.assertEqual(read(path), content)
        self.assertNotIn(r'\\n', read('localization/english/kehillah_arrival_l_english.yml'))


if __name__ == '__main__':
    unittest.main()
