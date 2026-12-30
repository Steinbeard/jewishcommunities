"""The Yeshiva Visit term (2026-12-16, docs/spec/2026-12-15-learning-journeys.md
12.2-12.4, 14.6, 14.9 item 3). Static checks; the live check is in
docs/implementation/2026-12-15-learning-journeys-overnight.md.
"""
import re
import unittest
from test_kehillah_tenet_polish import source, block


def next_term(year, month):
    """Mirror of kehillah_yeshiva_next_term_value."""
    value = year * 2
    if month <= 2:
        value -= 1
    elif month >= 8:
        value += 1
    return value


class TermCalendar(unittest.TestCase):
    def test_values_match_the_mirror(self):
        values = source('common/script_values/kehillah_yeshiva_values.txt')
        body = block(values, 'kehillah_yeshiva_next_term_value')
        for need in ('value = current_year', 'multiply = 2', 'current_month <= 2', 'subtract = 1', 'current_month >= 8', 'add = 1'):
            self.assertIn(need, body)

    def test_terms_follow_the_calendar(self):
        # Winter opens in November and closes after February; summer runs
        # May to July. The months between are the kallah months.
        y = 1100
        winter = 2 * y + 1
        summer = 2 * (y + 1)
        for month in (8, 9, 10, 11, 12):
            self.assertEqual(next_term(y, month), winter)
        for month in (1, 2):
            self.assertEqual(next_term(y + 1, month), winter)
        for month in (3, 4, 5, 6, 7):
            self.assertEqual(next_term(y + 1, month), summer)
        # The winter term counts as finished from March, the summer from August.
        self.assertEqual(next_term(y + 1, 3) - 1, winter)
        self.assertEqual(next_term(y + 1, 8) - 1, summer)

    def test_the_stay_outlasts_a_term(self):
        # From August (the earliest arrival for winter) to the end of
        # February is about seven months: the ceiling must cover it.
        values = source('common/script_values/kehillah_yeshiva_values.txt')
        days = int(re.search(r'kehillah_yeshiva_term_ceiling_days = (\d+)', values).group(1))
        self.assertGreaterEqual(days, 7 * 31)


class TermActivity(unittest.TestCase):
    def test_activity_holds_a_term_and_checks_its_end(self):
        activity = (source('common/activities/activity_types/kehillah_learn_torah_journey.txt')
                    + source('common/scripted_triggers/kehillah_library_journey_triggers.txt'))
        self.assertIn('kehillah_yeshiva_term_ceiling_days', activity)
        self.assertNotIn('kehillah_yeshiva_study_hold_days }', activity)
        self.assertIn('kehillah_yeshiva_join_term_effect = yes', activity)
        self.assertIn('kehillah_yeshiva_term_end_check_effect = yes', activity)
        self.assertIn('kehillah_yeshiva_runs_terms_trigger = yes', activity)

    def test_only_a_yeshiva_with_an_ordained_teacher(self):
        triggers = source('common/scripted_triggers/kehillah_yeshiva_triggers.txt')
        runs = block(triggers, 'kehillah_yeshiva_runs_terms_trigger')
        for need in ('kehillah_has_yeshiva_trigger = yes', 'kehillah_is_ordained_rabbi_trigger = yes', 'rosh_yeshiva_kehillah_position'):
            self.assertIn(need, runs)
        self.assertIn('kehillah_yeshiva_runs_terms_trigger = yes', block(triggers, 'kehillah_any_yeshiva_for_me_trigger'))

    def test_three_courses_are_enough(self):
        # 2026-12-29, docs/spec/2026-12-29-semicha-by-courses.md
        values = source('common/script_values/kehillah_yeshiva_values.txt')
        number = lambda name: int(re.search(rf'\n{name} = (\d+)', values).group(1))
        course = number('kehillah_yeshiva_course_points')
        self.assertEqual(3 * course, number('kehillah_yeshiva_semicha_mastery'))
        self.assertEqual(course, number('kehillah_yeshiva_term_pass_mastery'))
        self.assertEqual(1, number('kehillah_yeshiva_month_points'))
        ready = block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_player_ready_trigger')
        self.assertIn('kehillah_yeshiva_semicha_mastery', ready)
        self.assertIn('kehillah_ordination_learning_floor_value', ready)
        self.assertNotIn('terms', ready)

    def test_a_course_counts_once_and_only_from_the_scheme(self):
        scheme = source('common/schemes/scheme_types/kehillah_study_torah_scheme.txt')
        self.assertEqual(scheme.count('kehillah_yeshiva_course_done_effect = yes'), 1)
        for rel in ('kehillah_library_effects', 'kehillah_open_book_generated_effects'):
            text = source(f'common/scripted_effects/{rel}.txt')
            self.assertNotIn('course_done_effect', text.replace('kehillah_chavruta_course_done_effect', ''))
            self.assertNotIn('sefer_mastered_effect', text)

    def test_a_month_counts_once(self):
        # On a term from the visit's monthly pulse; at home from the season's tick, three at once.
        effects = source('common/scripted_effects/kehillah_yeshiva_effects.txt')
        season = block(effects, 'kehillah_yeshiva_study_quarter_effect')
        self.assertEqual(season.count('kehillah_yeshiva_add_month_effect = yes'), 3)
        self.assertLess(season.index('kehillah_yeshiva_on_term_visit_trigger = no'), season.index('kehillah_yeshiva_add_month_effect'))
        activity = source('common/activities/activity_types/kehillah_learn_torah_journey.txt')
        self.assertEqual(activity.count('kehillah_yeshiva_term_month_effect = yes'), 1)
        self.assertLess(activity.index('kehillah_yeshiva_term_month_effect = yes'), activity.index('kehillah_yeshiva_term_end_check_effect = yes'))
        term = source('common/scripted_effects/kehillah_yeshiva_term_effects.txt')
        self.assertIn('kehillah_yeshiva_ordain_if_ready_effect = yes', block(term, 'kehillah_yeshiva_term_month_effect'))
        self.assertIn('kehillah_yeshiva_graduate_effect = yes', block(term, 'kehillah_yeshiva_ordain_if_ready_effect'))
        self.assertIn('trigger_event = kehillah_yeshiva.0330', block(term, 'kehillah_yeshiva_term_end_check_effect'))

    def test_end_of_term_event_and_loc(self):
        events = source('events/kehillah_yeshiva_events.txt')
        event = block(events, 'kehillah_yeshiva.0330')
        self.assertIn('kehillah_yeshiva_stay_next_term_effect = yes', event)
        self.assertIn('kehillah_yeshiva_end_stay_effect = yes', event)
        loc = source('localization/english/kehillah_yeshiva_l_english.yml')
        for key in ('kehillah_yeshiva.0330.t', 'kehillah_yeshiva.0330.desc', 'kehillah_yeshiva.0330.desc_no_head',
                    'kehillah_yeshiva.0330.a', 'kehillah_yeshiva.0330.b', 'kehillah_yeshiva_term_stay_tt',
                    'kehillah_yeshiva_term_home_tt', 'kehillah_yeshiva.0302.desc_haver',
                    'KEHILLAH_STUDY_TORAH_SHIUR_ACADEMY', 'KEHILLAH_STUDY_TORAH_SHIUR_METIVTA'):
            self.assertIn(' ' + key + ':0 "', loc)


class EducationRoll(unittest.TestCase):
    def test_slimmer_than_a_middling_university_visit(self):
        values = source('common/script_values/kehillah_yeshiva_values.txt')
        for step, university in ((1, 85), (2, 65), (3, 40), (4, 15)):
            ours = int(re.search(rf'kehillah_yeshiva_education_chance_{step} = (\d+)', values).group(1))
            self.assertLess(ours, university)

    def test_a_weak_term_gives_no_roll(self):
        check = block(source('common/scripted_effects/kehillah_yeshiva_term_effects.txt'), 'kehillah_yeshiva_term_end_check_effect')
        gate = check.index('NOT = { has_variable = kehillah_yeshiva_weak_terms }')
        self.assertLess(check.index('kehillah_yeshiva_judge_term_effect = yes'), gate)
        self.assertLess(gate, check.index('kehillah_yeshiva_education_roll_effect = yes'))


class SemichaByAcademy(unittest.TestCase):
    def test_geonic_academy_names_a_haver(self):
        effects = source('common/scripted_effects/kehillah_yeshiva_effects.txt')
        graduate = block(effects, 'kehillah_yeshiva_graduate_effect')
        self.assertIn('has_variable = kehillah_yeshiva_geonic', graduate)
        self.assertIn('add_character_modifier = kehillah_olives_haver_modifier', graduate)
        event = block(source('events/kehillah_yeshiva_events.txt'), 'kehillah_yeshiva.0302')
        self.assertLess(event.index('desc_haver'), event.index('kehillah_yeshiva.0302.desc\n'))

    def test_shiur_quality_by_tier(self):
        scheme = source('common/schemes/scheme_types/kehillah_study_torah_scheme.txt')
        for need in ('kehillah_yeshiva_shiur_bonus_metivta', 'kehillah_yeshiva_shiur_bonus_academy', 'kehillah_yeshiva_shiur_bonus_yeshiva'):
            self.assertEqual(scheme.count('add = ' + need), 1)


class PaceOfStudy(unittest.TestCase):
    """2026-12-16 (Daniel): semicha easier or harder by traits and Learning."""

    def test_aptitude_reads_traits_and_learning(self):
        aptitude = block(source('common/script_values/kehillah_yeshiva_values.txt'), 'kehillah_yeshiva_aptitude_value')
        for need in ('learning', 'diligent', 'lazy', 'patient', 'impatient', 'intellect_good_3', 'intellect_bad_3',
                     'min = 50', 'max = 200'):
            self.assertIn(need, aptitude)

    def test_ai_students_study_at_their_pace(self):
        ready = block(source('common/scripted_triggers/kehillah_yeshiva_triggers.txt'), 'kehillah_yeshiva_semicha_ready_trigger')
        self.assertIn('kehillah_yeshiva_paced_quarters_value', ready)
        values = source('common/script_values/kehillah_yeshiva_values.txt')
        paced = block(values, 'kehillah_yeshiva_paced_quarters_value')
        top = int(re.search(r'max = (\d+)', paced).group(1))
        lamdan = int(re.search(r'kehillah_yeshiva_max_quarters = (\d+)', values).group(1))
        self.assertLess(top, lamdan)


if __name__ == '__main__':
    unittest.main()
