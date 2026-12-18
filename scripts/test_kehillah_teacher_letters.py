"""She'elot to your teachers and rite heads; students write to you (2026-12-16,
Daniel; docs/spec/2026-12-15-teachers-and-sheelot.md 3.1, 3.3, 8)."""
import unittest
from test_kehillah_tenet_polish import source, block

TRIGGERS = 'common/scripted_triggers/kehillah_sheelah_triggers.txt'
EFFECTS = 'common/scripted_effects/kehillah_sheelah_effects.txt'
EVENTS = 'events/kehillah_sheelah_events.txt'


class PassageLetterRecipients(unittest.TestCase):
    def test_only_teachers_and_rite_heads(self):
        gate = block(source(TRIGGERS), 'kehillah_study_help_teacher_trigger')
        self.assertIn('kehillah_study_help_is_teacher_of_trigger', gate)
        self.assertIn('kehillah_study_help_is_rite_head_for_trigger', gate)
        self.assertNotIn('kehillah_ordained_or_karaite_trigger', gate)

    def test_former_teachers_count(self):
        teacher = block(source(TRIGGERS), 'kehillah_study_help_is_teacher_of_trigger')
        self.assertIn('has_relation_kehillah_talmid = $STUDENT$', teacher)
        self.assertIn('kehillah_former_teachers', teacher)
        self.assertIn('has_variable_list = kehillah_former_teachers', teacher)

    def test_own_rite_and_main_rite(self):
        head = block(source(TRIGGERS), 'kehillah_study_help_is_rite_head_for_trigger')
        self.assertIn('$STUDENT$.rite ?=', head)
        self.assertIn('$STUDENT$.faith.main_rite ?=', head)
        self.assertEqual(head.count('kehillah_rite_head_has_clerical_authority_trigger = yes'), 2)

    def test_no_gift_for_a_teacher(self):
        interaction = source('common/character_interactions/kehillah_sheelah_interactions.txt')
        self.assertIn('kehillah_study_help_teacher_free_tt', interaction)
        send = block(source(EFFECTS), 'kehillah_study_help_send_effect')
        self.assertIn('kehillah_study_help_is_teacher_of_trigger', send)

    def test_own_teacher_answers_fully_and_never_declines(self):
        event = block(source(EVENTS), 'kehillah_sheelah.0011')
        self.assertIn('kehillah_study_help_own_student_full_chance', event)
        self.assertIn('factor = 0', event)


class StudentsWriteToYou(unittest.TestCase):
    def test_case_letters_weigh_teachers_and_disciples(self):
        effects = source(EFFECTS)
        self.assertIn('add = kehillah_sheelah_ai_talmid_weight', effects)
        self.assertIn('add = kehillah_sheelah_ai_disciple_weight', effects)

    def test_yearly_letter_prefers_a_disciple(self):
        on_action = source('common/on_action/kehillah_student_letter_on_actions.txt')
        self.assertIn('yearly_playable_pulse', on_action)
        letter = block(source(EFFECTS), 'kehillah_student_letter_effect')
        self.assertIn('type = kehillah_disciple', letter)
        self.assertIn('kehillah_student_letter_disciple_chance', letter)
        self.assertIn('trigger_event = { id = kehillah_sheelah.0031', letter)

    def test_letter_event_and_loc(self):
        event = block(source(EVENTS), 'kehillah_sheelah.0031')
        self.assertIn('desc_disciple', event)
        loc = source('localization/english/kehillah_sheelah_l_english.yml')
        for key in ('kehillah_sheelah.0031.t', 'kehillah_sheelah.0031.desc', 'kehillah_sheelah.0031.desc_disciple',
                    'kehillah_sheelah.0031.a', 'kehillah_sheelah.0031.b', 'kehillah_sheelah.0031.c',
                    'kehillah_study_help_teacher_free_tt'):
            self.assertEqual(loc.count(' ' + key + ':0 "'), 1, key)

    def test_passage_letters_are_presented_in_the_interaction(self):
        opener = block(source('events/kehillah_study_torah_events.txt'), 'kehillah_study_torah.0002')
        self.assertNotIn('kehillah_reading_sheelah_hint', opener)
        loc = source('localization/english/kehillah_sheelah_l_english.yml')
        self.assertIn("a passage from [actor.Custom('KehillahStudyCurrentWorkName')]", loc)


if __name__ == '__main__':
    unittest.main()
