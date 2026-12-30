"""The semicha estimate in the Yeshiva Visit term, and up to three teachers
(2026-12-16, Daniel; learning journeys 6.5). Static checks; the live check is in
docs/implementation/2026-12-15-learning-journeys-overnight.md.
"""
import re
import unittest
from test_kehillah_tenet_polish import source, block

VALUES = 'common/script_values/kehillah_yeshiva_values.txt'
TERM = 'common/scripted_effects/kehillah_yeshiva_term_effects.txt'
DEPTH = 'common/scripted_effects/kehillah_reading_depth_effects.txt'
WIDGET = 'gui/activity_window_widgets/kehillah_yeshiva_semicha_progress.gui'
ENDING = 'gui/activity_window_widgets/kehillah_yeshiva_semicha_conclusion.gui'
TYPES = 'gui/activity_window_widgets/kehillah_yeshiva_semicha_widget_types.gui'


class SemichaEstimate(unittest.TestCase):
    def test_the_window_shows_the_widget(self):
        activity = source('common/activities/activity_types/kehillah_learn_torah_journey.txt')
        self.assertIn('kehillah_yeshiva_semicha_progress = "activity_plugin_widgets_summary"', activity)
        widget = source(WIDGET)
        self.assertIn('name = "kehillah_yeshiva_semicha_progress"', widget)
        self.assertIn("'activity_kehillah_learn_torah_journey'", widget)

    def test_the_last_page_has_it_in_its_panel(self):
        # 2026-12-30: not squeezed between the intent and the buttons.
        activity = source('common/activities/activity_types/kehillah_learn_torah_journey.txt')
        self.assertIn('kehillah_yeshiva_semicha_conclusion = "activity_plugin_widgets_conclusion"', activity)
        self.assertIn('name = "kehillah_yeshiva_semicha_conclusion"', source(ENDING))
        self.assertIn('Not( Activity.IsComplete )', source(WIDGET))
        for widget in (WIDGET, ENDING):
            self.assertIn('progressbar_kehillah_semicha = {', source(widget))

    def test_the_window_reads_only_stored_variables(self):
        # GUI-read script values that touch unset variables flood error.log.
        for path in (WIDGET, ENDING, TYPES):
            self.assertNotIn('ScriptValue', source(path))
        self.assertIn("Var( 'kehillah_yeshiva_est_percent' )", source(TYPES))

    def test_estimate_uses_the_yeshivas_own_sums(self):
        update = block(source(TERM), 'kehillah_yeshiva_update_estimate_effect')
        values = source(VALUES)
        for need in ('kehillah_yeshiva_courses_left_value', 'kehillah_yeshiva_months_left_value',
                     'kehillah_yeshiva_mastery_percent_value', 'kehillah_yeshiva_courses_done_value',
                     'kehillah_yeshiva_months_done_value', 'kehillah_yeshiva_other_points_value'):
            self.assertIn(need, update)
            self.assertIn('\n' + need + ' = {', values)
        self.assertIn('kehillah_yeshiva_course_points', block(values, 'kehillah_yeshiva_courses_left_value'))
        self.assertIn('kehillah_yeshiva_month_points', block(values, 'kehillah_yeshiva_months_left_value'))

    def test_every_stored_number_is_cleared(self):
        update = block(source(TERM), 'kehillah_yeshiva_update_estimate_effect')
        clear = block(source('common/scripted_effects/kehillah_yeshiva_effects.txt'), 'kehillah_yeshiva_clear_progress_effect')
        for name in re.findall(r'name = (kehillah_yeshiva_est_\w+)', update):
            self.assertIn('remove_variable = ' + name, clear)

    def test_estimate_is_refreshed(self):
        term = source(TERM)
        self.assertIn('kehillah_yeshiva_update_estimate_effect = yes', block(term, 'kehillah_yeshiva_join_term_effect'))
        self.assertIn('kehillah_yeshiva_update_estimate_effect = yes', block(term, 'kehillah_yeshiva_term_month_effect'))
        self.assertIn('kehillah_yeshiva_update_estimate_effect = yes', source('common/scripted_effects/kehillah_yeshiva_effects.txt'))

    def test_term_end_months(self):
        # Mirror the script: a summer term 2y ends in July of y, a winter term 2y-1 in February of y.
        def end_month(n):
            half = n // 2
            return half * 12 + 6 + (7 if n - half * 2 == 1 else 0)
        self.assertEqual(divmod(end_month(2 * 1067), 12), (1067, 6))
        self.assertEqual(divmod(end_month(2 * 1068 - 1), 12), (1068, 1))

    def test_custom_loc_guards_its_reads(self):
        custom = source('common/customizable_localization/kehillah_yeshiva_custom_loc.txt')
        ready = custom[custom.index('KehillahYeshivaReadyWhen = {'):]
        for read in re.findall(r'var:(kehillah_yeshiva_est_\w+)', ready):
            self.assertIn('has_variable = ' + read, ready)


class ThreeTeachers(unittest.TestCase):
    def test_binding_keeps_up_to_three(self):
        values = source('common/script_values/kehillah_reading_depth_values.txt')
        self.assertIn('kehillah_depth_max_teachers = 3', values)
        bind = block(source(DEPTH), 'kehillah_depth_bind_teacher_effect')
        self.assertIn('count >= kehillah_depth_max_teachers', bind)
        self.assertIn('order_by = kehillah_depth_teacher_gives_way_value', bind)
        self.assertIn('kehillah_primary_teacher', bind)

    def test_one_teacher_rule_is_gone(self):
        self.assertNotIn('kehillah_depth_keep_one_teacher_effect', source(DEPTH))
        step = block(source(DEPTH), 'kehillah_depth_step_effect')
        self.assertIn('kehillah_depth_cap_teachers_effect = yes', step)

    def test_a_primary_always_follows(self):
        depth = source(DEPTH)
        self.assertIn('kehillah_depth_ensure_primary_teacher_effect = yes', block(depth, 'kehillah_depth_retire_teacher_effect'))
        self.assertIn('kehillah_depth_ensure_primary_teacher_effect = yes', block(depth, 'kehillah_depth_cap_teachers_effect'))

    def test_ask_interaction_retired(self):
        # 2026-12-16 (Daniel): teachers come from visits, not an interaction;
        # the bind still keeps at most three.
        interaction = source('common/character_interactions/kehillah_reading_depth_interactions.txt')
        self.assertNotIn('kehillah_ask_to_become_talmid_interaction = {', interaction)
        self.assertIn('kehillah_leave_rebbe_interaction = {', interaction)
        depth = source('common/scripted_effects/kehillah_reading_depth_effects.txt')
        self.assertIn('kehillah_depth_max_teachers', block(depth, 'kehillah_depth_bind_teacher_effect'))

    def test_events_name_the_primary(self):
        events = source('events/kehillah_yeshiva_events.txt')
        self.assertNotIn('random_relation = {\n\t\t\ttype = kehillah_rebbe', events.replace('\r\n', '\n'))
        self.assertEqual(events.count('var:kehillah_primary_teacher ?= { save_scope_as = kehillah_my_rebbe }'), 2)


if __name__ == '__main__':
    unittest.main()
