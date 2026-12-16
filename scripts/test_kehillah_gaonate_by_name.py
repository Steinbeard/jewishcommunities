"""Gaonates by name (2026-12-15, docs/spec/2026-12-15-learning-journeys.md
14.10-14.13). Static checks; the live check is in docs/testing.
"""
import unittest
from test_kehillah_tenet_polish import source, block


class GaonateByName(unittest.TestCase):
    def test_three_names_and_a_filled_seat(self):
        triggers = source('common/scripted_triggers/kehillah_academy_triggers.txt')
        names = block(triggers, 'kehillah_title_holds_geonic_name_trigger')
        for key in ('sura', 'pumbedita', 'eretz_yisrael', 'land_of_israel'):
            self.assertIn('flag:' + key, names)
        self.assertNotIn('flag:baghdad', names)
        filled = block(triggers, 'kehillah_gaonate_seat_filled_trigger')
        for need in ('kehillah_yeshiva_rank_value >= 3', 'has_trait = kehillah_rabbi_trait',
                     'kehillah_recognizes_gaonic_authority_trigger = yes'):
            self.assertIn(need, filled)

    def test_yearly_check_recognises_vacates_and_takes_up(self):
        effects = source('common/scripted_effects/kehillah_academy_effects.txt')
        self.assertIn('kehillah_gaonate_by_name_yearly_effect = yes', block(effects, 'kehillah_academy_yearly_effect'))
        yearly = block(effects, 'kehillah_gaonate_by_name_yearly_effect')
        for need in ('kehillah_gaonate_recognise_effect = yes', 'kehillah_gaonate_vacate_effect = yes',
                     'kehillah_gaonate_restore_effect = yes', 'clear_saved_scope = kehillah_gaonate_offer'):
            self.assertIn(need, yearly)
        self.assertIn('set_variable = kehillah_scattered_geonic', block(effects, 'kehillah_academy_scatter_geonic_effect'))

    def test_option_tooltip_uses_get_player(self):
        loc = source('localization/english/kehillah_academy_l_english.yml')
        line = [l for l in loc.splitlines() if l.strip().startswith('kehillah_gaonate_name.0001.a.tt')][0]
        self.assertNotIn('ROOT', line)

    def test_decisions_retired_and_kallah_babylonian(self):
        decisions = source('common/decisions/kehillah_academy_decisions.txt')
        self.assertNotIn('_gaonate_decision = {', decisions)
        self.assertIn('kehillah_title_holds_babylonian_name_trigger = yes',
                      block(source('common/scripted_triggers/kehillah_kallah_triggers.txt'), 'kehillah_kallah_can_host_trigger'))

    def test_starts(self):
        setup = source('common/scripted_effects/kehillah_scripted_effects.txt')
        sura = block(setup, 'kehillah_setup_sura_start_effect')
        self.assertIn('kehillah_academy_mark_name_effect = { KEY = sura }', sura)
        self.assertNotIn('kehillah_academy_mark_geonic_effect', sura)
        pumbedita = block(setup, 'kehillah_setup_pumbedita_start_effect')
        self.assertIn('kehillah_academy_mark_name_effect = { KEY = pumbedita }', pumbedita)
        self.assertIn('kehillah_academy_mark_geonic_effect = { KEY = pumbedita }', pumbedita)
        jerusalem = block(setup, 'kehillah_setup_jerusalem_start_effect')
        self.assertIn('kehillah_academy_mark_geonic_effect = { KEY = eretz_yisrael }', jerusalem)
        self.assertNotIn('current_year', jerusalem)
        world = block(source('common/scripted_effects/kehillah_world_start_effects.txt'), 'kehillah_setup_world_start_effect')
        self.assertIn('primary_title = title:d_kehillah_damascus', world)
        self.assertIn('primary_title = title:d_kehillah_fustat_shamiyyin', world)
        self.assertIn('kehillah_academy_mark_geonic_effect = { KEY = eretz_yisrael }', world)
        self.assertIn('kehillah_academy_mark_geonic_effect = { KEY = land_of_israel }', world)
        self.assertNotIn('KEY = baghdad', world)

    def test_1178_holders(self):
        """2026-12-16 (Daniel): the Exilarch in Baghdad, Samuel ben Eli at
        Pumbedita, Sura small, Jerusalem destroyed, two Palestinian Gaonim."""
        titles = source('history/titles/kehillah_titles.txt')
        self.assertIn('1178.1.1 = { liege = 0 holder = 9000618 ', block(titles, 'd_kehillah_baghdad'))
        self.assertIn('1178.1.1 = { liege = 0 holder = 9001122 ', block(titles, 'd_kehillah_pumbedita'))
        self.assertIn('1178.1.1 = { liege = 0 holder = 9001460 ', block(titles, 'd_kehillah_sura'))
        self.assertNotIn('1178.1.1', block(titles, 'd_kehillah_jerusalem'))
        world = source('history/titles/kehillah_world_titles.txt')
        self.assertIn('holder = 9001462 ', block(world, 'd_kehillah_damascus'))
        self.assertIn('1178.1.1 = { liege = 0 holder = 9000978 ', block(world, 'd_kehillah_fustat_shamiyyin'))
        archive = source('history/titles/kehillah_historical_gaonate_history.txt')
        self.assertIn('1178.9.30 = { holder = 0 }', block(archive, 'd_kehillah_palestinian_gaonate'))
        office = source('history/titles/kehillah_historical_office_titles.txt')
        self.assertNotIn('1179.1.1', office)
        self.assertIn('1178.10.2 = { liege = 0 holder = 9000618 ', office)
        self.assertNotIn('9001461 = {', source('history/characters/kehillah_gaonim_1178.txt'))
        bookmark = source('common/bookmarks/bookmarks/kehillah_bookmarks.txt')
        self.assertIn('title = d_kehillah_pumbedita', bookmark)
        history = source('common/scripted_effects/kehillah_community_history_effects.txt')
        self.assertIn('title:c_jerusalem = { kehillah_history_seed_historical_loss_effect', history)
        self.assertNotIn('title:c_jerusalem = { kehillah_history_seed_historical_refounding_effect', history)
        self.assertIn('title:d_kehillah_fustat_shamiyyin ?= { kehillah_register_start_community_effect = yes }',
                      source('common/on_action/kehillah_on_actions.txt'))


if __name__ == '__main__':
    unittest.main()
