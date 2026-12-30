from pathlib import Path
import re
import unittest
ROOT = Path(__file__).resolve().parents[1]
def read(path): return (ROOT / path).read_text(encoding="utf-8-sig")

class DavidStoryTests(unittest.TestCase):
    def test_start_is_player_claimant_and_never_restarts_finished_story(self):
        effect = read("common/scripted_effects/kehillah_david_story_effects.txt")
        for token in ("this = character:9001102", "is_ai = no", "has_government = landless_adventurer_government", "NOT = { has_variable = kehillah_david_story_finished }", "NOT = { owns_story_of_type = story_kehillah_david_exile }"):
            self.assertIn(token, effect)
        hooks = read("common/on_action/kehillah_david_story_on_actions.txt")
        self.assertIn("on_game_start_after_lobby", hooks)
        self.assertIn("yearly_playable_pulse", hooks)

    def test_real_confirmed_baghdad_goal_and_progress_order(self):
        cycle = read("common/story_cycles/kehillah_david_story_cycle.txt")
        success = cycle.split("triggered_effect = {", 1)[1].split("effect = {", 1)[0]
        self.assertIn("has_title = title:d_kehillah_baghdad", success)
        self.assertIn("kehillah_exilarch_confirmed_trigger = yes", success)
        self.assertLess(cycle.index("kehillah_david_story_finished"), cycle.index("kehillah_david_story.0003"))
        self.assertLess(cycle.index("kehillah_david_story.0003"), cycle.index("kehillah_david_story.0002"))
        self.assertIn("on_owner_death = { end_story = yes }", cycle)
        self.assertNotIn("change_title_holder", cycle)

    def test_loc_and_no_new_title_transfer(self):
        events = read("events/kehillah_david_story_events.txt")
        loc = read("localization/english/kehillah_david_story_l_english.yml")
        for key in set(re.findall(r"(?:title|desc|name) = (kehillah_david_story\.[a-zA-Z0-9_.]+)", events)):
            self.assertRegex(loc, rf"(?m)^ {re.escape(key)}:0 ")
        self.assertNotIn("change_title_holder", events)
        self.assertIn("kehillah_david_story_finished", events)

    def test_openings_of_david_and_petahiah_offer_a_choice(self):
        # The fullscreen window has no portrait slots, so these two avoid it.
        for path, event, finished, loc_path in (
            ("events/kehillah_david_story_events.txt", "kehillah_david_story.0001", "kehillah_david_story_finished", "kehillah_david_story"),
            ("events/kehillah_petahiah_events.txt", "kehillah_petahiah.1", "kehillah_petahiah_finished", "kehillah_petahiah"),
        ):
            body = re.search(rf"(?ms)^{re.escape(event)} = \{{.*?^\}}", read(path)).group(0)
            self.assertNotIn("window = fullscreen_event", body)
            self.assertIn("right_portrait", body)
            options = re.split(r"(?m)^\s+option = \{", body)[1:]
            self.assertEqual(len(options), 3)
            self.assertIn("players_use_planner = yes", options[0])
            self.assertIn("is_travelling = no", options[0])
            self.assertIn(finished, options[2])
            self.assertNotIn("create_story", options[2])
            loc = read(f"localization/english/{loc_path}_l_english.yml")
            for key in re.findall(r"(?m)^\s*(?:title|desc|name|custom_tooltip) = (\w+[\w.]*)", body):
                self.assertRegex(loc, rf"(?m)^ {re.escape(key)}:0 ")

    def test_window_explains_the_steps_and_the_reward(self):
        cycle = read("common/story_cycles/kehillah_david_story_cycle.txt")
        loc = read("localization/english/kehillah_david_story_l_english.yml")
        custom = read("common/customizable_localization/kehillah_david_story_custom_loc.txt")
        self.assertIn('custom_string_key = "KEHILLAH_DAVID_STORY_STEPS"', cycle)
        self.assertRegex(loc, r"(?m)^ KEHILLAH_DAVID_STORY_STEPS:0 .*KehillahDavidStorySteps")
        keys = re.findall(r"localization_key = (\w+)", custom)
        self.assertEqual(len(keys), 3)
        for key in keys:
            self.assertRegex(loc, rf"(?m)^ {key}:0 .*\$kehillah_david_story_reward_line\$")

    def test_finishing_gives_the_reward_once_and_never_after_declining(self):
        effect = read("common/scripted_effects/kehillah_david_story_effects.txt")
        modifiers = read("common/modifiers/kehillah_david_story_modifiers.txt")
        name = "kehillah_david_restorer_modifier"
        self.assertIn(f"{name} = {{", modifiers)
        reward = effect.split("kehillah_david_story_reward_effect = {", 1)[1].split("\n}", 1)[0]
        self.assertIn(f"NOT = {{ has_character_modifier = {name} }}", reward)
        self.assertIn("NOT = { has_variable = kehillah_david_story_declined }", reward)
        self.assertIn(f"add_character_modifier = {{ modifier = {name} }}", reward)
        self.assertIn("name = kehillah_david_story_declined", read("events/kehillah_david_story_events.txt"))
        restored = read("events/kehillah_exilarch_events.txt").split("\nkehillah_exilarch.0031 = {", 1)[1].split("\n}", 1)[0]
        self.assertIn("kehillah_david_story_reward_effect = yes", restored)
        for path in ("common/story_cycles/kehillah_david_story_cycle.txt", "common/on_action/kehillah_david_story_on_actions.txt"):
            self.assertIn("kehillah_david_story_late_reward_effect = yes", read(path))

if __name__ == "__main__": unittest.main()
