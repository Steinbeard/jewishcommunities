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
        self.assertLess(cycle.index("kehillah_david_story.0004"), cycle.index("kehillah_david_story.0003"))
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

if __name__ == "__main__": unittest.main()
