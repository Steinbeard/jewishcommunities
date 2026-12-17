"""Yeshiva study pulls a student to its rite; no yeshiva of another faith (2026-12-16, Daniel)."""
import unittest
from test_kehillah_tenet_polish import source, block

STU = 'common/scripted_effects/kehillah_yeshiva_student_effects.txt'
EFF = 'common/scripted_effects/kehillah_yeshiva_effects.txt'


class RitePull(unittest.TestCase):
    def test_same_faith_other_rite_only(self):
        pull = block(source(STU), 'kehillah_yeshiva_rite_pull_effect')
        self.assertIn('faith = scope:kehillah_tick_title.holder.faith', pull)
        self.assertIn('NOT = { rite = scope:kehillah_tick_title.holder.rite }', pull)
        self.assertIn('add_known_rite = scope:kehillah_tick_title.holder.rite', pull)
        self.assertIn('set_character_rite = scope:kehillah_tick_title.holder.rite', pull)
        self.assertIn('kehillah_yeshiva.0344', pull)

    def test_semicha_and_lamdan_both_pull(self):
        self.assertIn('CHANCE = kehillah_yeshiva_rite_pull_semicha_chance',
                      block(source(EFF), 'kehillah_yeshiva_graduate_effect'))
        self.assertIn('CHANCE = kehillah_yeshiva_rite_pull_lamdan_chance',
                      block(source(EFF), 'kehillah_yeshiva_lamdan_effect'))

    def test_player_chooses(self):
        event = block(source('events/kehillah_yeshiva_events.txt'), 'kehillah_yeshiva.0344')
        self.assertIn('set_character_rite = scope:kehillah_yeshiva_rite_leader.rite', event)
        loc = source('localization/english/kehillah_yeshiva_l_english.yml')
        for key in ('kehillah_yeshiva.0344.t', 'kehillah_yeshiva.0344.desc', 'kehillah_yeshiva.0344.a', 'kehillah_yeshiva.0344.b'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


class OwnCourtIgnoresFaith(unittest.TestCase):
    """Daniel, later the same day: "Enrollment at your own court is probably fine
    regardless of faith". Only Send Abroad keeps the faith check."""

    def test_only_abroad_checks_faith(self):
        # 2026-12-16: one interaction; only its abroad option checks faith.
        text = source('common/character_interactions/kehillah_yeshiva_interactions.txt')
        abroad = text[text.index('flag = own_yeshiva'):text.index('flag = yeshiva_abroad')]
        self.assertIn('faith = scope:actor.faith', abroad)
        self.assertEqual(text.count('faith = scope:actor.faith'), 1)
        self.assertNotIn('faith = scope:host.faith', source('common/scripted_effects/kehillah_kallah_effects.txt'))


if __name__ == '__main__':
    unittest.main()
