"""Rashi's story, 1066: the opening, a scene for each commentary and the reward."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(os.environ.get("KEHILLAH_MOD_ROOT", Path(__file__).resolve().parents[1]))


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


EVENTS = "events/kehillah_rashi_events.txt"
START = "common/on_action/kehillah_rashi_on_actions.txt"
MODIFIERS = "common/modifiers/kehillah_rashi_modifiers.txt"
LOC = "localization/english/kehillah_rashi_l_english.yml"
CYCLE = "common/story_cycles/kehillah_rashi_story_cycle.txt"


def scene(number="0001"):
    text = read(EVENTS)
    start = text.index("\nkehillah_rashi.%s = {" % number)
    return text[start:text.index("\n}", start)]


class RashiOpeningTests(unittest.TestCase):
    def test_opens_on_the_first_day_for_a_player(self):
        start = read(START)
        self.assertIn("trigger_event = { id = kehillah_rashi.0001 days = 1 }", start)
        self.assertIn("is_ai = no", start)

    def test_every_text_exists(self):
        loc = read(LOC)
        used = set(re.findall(r"(?:title|desc|name|custom_tooltip) = (kehillah_rashi[\w.]+)", scene())) - {"kehillah_rashi_lent"}
        self.assertGreater(len(used), 8)
        for key in used:
            self.assertRegex(loc, r"(?m)^ %s:0 " % re.escape(key))

    def test_each_choice_has_its_own_lasting_modifier(self):
        used = re.findall(r"modifier = (\w+) years = 10", scene())
        self.assertEqual(len(used), 2)
        self.assertEqual(len(set(used)), 2)
        for key in used:
            self.assertIn("\n%s = {" % key, read(MODIFIERS))
            for suffix in ("", "_desc"):
                self.assertRegex(read(LOC), r"(?m)^ %s%s:0 " % (key, suffix))

    def test_heavy_effects_stay_out_of_options(self):
        self.assertNotIn("kehillah_spark_receive_own_idea_effect", scene())
        self.assertEqual(scene().count("hidden_effect = { trigger_event = kehillah_rashi.0002 }"), 2)

    def test_the_household_is_in_the_history_files(self):
        family = read("history/characters/kehillah_historical_families_1066.txt")
        for number in re.findall(r"character:(\d+) \?=", scene()):
            self.assertRegex(family, r"(?m)^%s = .*employer = 9000201" % number)


class RashiCommentaryTests(unittest.TestCase):
    def test_every_text_exists_once(self):
        loc = read(LOC)
        source = re.sub(r"#.*", "", read(EVENTS))
        used = set(re.findall(r"(?:title|desc|name|custom_tooltip) = (kehillah_rashi[\w.]+)", source))
        variables = set(re.findall(r"_variable = \{ name = (\w+)", source))
        used = {k for k in used if k not in variables and not k.endswith(("_", "_modifier"))}
        self.assertGreater(len(used), 30)
        for key in used | {"story_kehillah_rashi", "story_kehillah_rashi_desc", "KEHILLAH_RASHI_STORY_PROGRESS"}:
            self.assertEqual(len(re.findall(r"(?m)^ %s:0 " % re.escape(key), loc)), 1, key)

    def test_option_text_fits_its_button(self):
        for key, text in re.findall(r'(?m)^ (kehillah_rashi\.\d{4}\.(?:[a-c]|talmud|torah)):0 "(.*)"', read(LOC)):
            self.assertLessEqual(len(re.sub(r"\[[^]]*\]", "Yocheved", text)), 58, key)

    def test_each_scene_is_shown_once_and_counted(self):
        cycle = read(CYCLE)
        for number, book in (("0003", "torah"), ("0004", "talmud")):
            text = scene(number)
            self.assertIn("NOT = { has_variable = kehillah_rashi_told_%s }" % book, text)
            self.assertIn("kehillah_rashi_told_effect = { BOOK = %s }" % book, text)
            self.assertIn("kehillah_wk_work_rashi_%s_author ?= this" % book, text)
            self.assertIn("trigger_event = { id = kehillah_rashi.%s days = 20 }" % number, cycle)
        self.assertIn("on_owner_death = { end_story = yes }", cycle)
        self.assertIn("create_story = story_kehillah_rashi", read(START))

    def test_every_choice_can_give_the_reward(self):
        for number in ("0003", "0004"):
            text = scene(number)
            self.assertEqual(text.count("\toption = {"), 3)
            self.assertEqual(text.count("\t\tkehillah_rashi_both_effect = yes"), 3)

    def test_the_reward_is_real_and_given_once(self):
        events, modifiers, loc = read(EVENTS), read(MODIFIERS), read(LOC)
        self.assertIn("NOT = { has_character_modifier = kehillah_rashi_parshandata_modifier }", events)
        for key in ("kehillah_rashi_parshandata_modifier", "kehillah_rashi_house_modifier"):
            self.assertIn("modifier = %s }" % key, events)
            self.assertIn("\n%s = {" % key, modifiers)
            for suffix in ("", "_desc"):
                self.assertRegex(loc, r"(?m)^ %s%s:0 " % (key, suffix))
        for work in ("work_rashi_torah", "work_rashi_talmud"):
            self.assertIn("kehillah_days_give_copy_effect = { WORK = flag:%s }" % work, scene("0005"))

    def test_copies_are_not_handed_out_in_an_option(self):
        for number in ("0003", "0004"):
            self.assertNotIn("kehillah_days_give_copy_effect", scene(number))

    def test_the_readers_are_in_the_history_files(self):
        family = read("history/characters/kehillah_historical_families_1066.txt")
        people = re.findall(r"PERSON = character:(\d+)", read(EVENTS))
        self.assertEqual(len(people), 2)
        for number in people:
            self.assertRegex(family, r"(?m)^%s = .*employer = 9000201" % number)


if __name__ == "__main__":
    unittest.main()
