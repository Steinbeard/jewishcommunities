"""The yeshiva's roll and the Disciples in the Learning window (2026-12-16,
Daniel; learning journeys 6.3, 13.2)."""
import unittest
from test_kehillah_tenet_polish import source, block

EFF = 'common/scripted_effects/kehillah_learning_effects.txt'
GUI = 'gui/kehillah_learning_window.gui'


class LearningRoll(unittest.TestCase):
    def test_build_resets_every_new_value(self):
        build = block(source(EFF), 'kehillah_learning_build_effect')
        for need in ('clear_variable_list = kehillah_learning_disciples',
                     'name = kehillah_learning_roll value = 0',
                     'name = kehillah_learning_roll_cap value = 0',
                     'name = kehillah_learning_ordained_students value = 0'):
            self.assertIn(need, build)

    def test_disciples_listed_apart(self):
        build = block(source(EFF), 'kehillah_learning_build_effect')
        self.assertIn('has_relation_kehillah_disciple = scope:kehillah_learning_person', build)
        self.assertIn('name = kehillah_learning_disciples', build)

    def test_roll_for_a_leader_or_a_rosh_yeshiva(self):
        build = block(source(EFF), 'kehillah_learning_build_effect')
        self.assertIn('kehillah_yeshiva_roll_count_value', build)
        self.assertIn('kehillah_yeshiva_student_cap_value', build)
        self.assertIn('has_court_position = rosh_yeshiva_kehillah_position', build)

    def test_window_reads_only_viewer_values(self):
        gui = source(GUI)
        for name in ('kehillah_learning_roll_cap', 'kehillah_learning_ordained_students', 'kehillah_learning_disciples'):
            self.assertIn(name, gui)
        self.assertIn('KEHILLAH_LEARNING_ROLE_DISCIPLE', gui)
        # the "no students" line knows about disciples, and their own list hides when empty
        self.assertEqual(gui.count("IsDataModelEmpty( GetPlayer.MakeScope.GetList( 'kehillah_learning_disciples' ) )"), 3)

    def test_loc(self):
        loc = source('localization/english/kehillah_learning_window_l_english.yml')
        for key in ('KEHILLAH_LEARNING_ROLE_DISCIPLE', 'KEHILLAH_LEARNING_ROLL', 'KEHILLAH_LEARNING_ROLL_OF',
                    'KEHILLAH_LEARNING_ROLL_TT', 'KEHILLAH_LEARNING_ORDAINED_STUDENTS'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)


if __name__ == '__main__':
    unittest.main()
