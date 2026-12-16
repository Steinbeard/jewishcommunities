from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")

class EldadStoryTests(unittest.TestCase):
    def test_story_has_safe_start_and_end(self):
        effect = read("common/scripted_effects/kehillah_eldad_effects.txt")
        self.assertIn("NOT = { owns_story_of_type = story_kehillah_eldad }", effect)
        self.assertIn("NOT = { has_variable = kehillah_eldad_story_finished }", effect)
        self.assertIn("var:kehillah_eldad_believing_communities >= 3", effect)
        cycle = read("common/story_cycles/kehillah_eldad_story_cycle.txt")
        self.assertIn("on_owner_death = { end_story = yes }", cycle)
        self.assertIn("max = 3", cycle)

    def test_visit_and_outcomes_guard_distinct_communities_and_funds(self):
        visit = read("events/kehillah_visit_events.txt")
        self.assertIn("this = character:9001112", visit)
        self.assertIn("NOT = { has_variable = kehillah_eldad_received }", visit)
        self.assertIn("NOT = { has_variable = kehillah_eldad_rebuffed }", visit)
        events = read("events/kehillah_eldad_events.txt")
        self.assertIn("gold >= 10", events)
        self.assertIn("pay_short_term_gold = { target = root gold = 10 }", events)
        self.assertIn("skill = intrigue", events)
        self.assertIn("value = scope:kehillah_visit_leader.learning", events)
        self.assertIn("trigger_event = kehillah_eldad.0002", events)
        self.assertIn("trigger_event = kehillah_eldad.0005", events)
        self.assertIn("trigger_event = kehillah_eldad.0003", events)
        self.assertIn("name = kehillah_eldad_rebuffed value = yes years = 1", events)
        self.assertIn("name = kehillah_eldad_rebuffed value = yes years = 3", events)
        self.assertIn("name = kehillah_eldad_story_finished value = yes", events)

    def test_dan_rite_is_optional_dynamic_and_reused(self):
        effect = read("common/scripted_effects/kehillah_eldad_effects.txt")
        self.assertIn("exists = global_var:kehillah_eldad_dan_rite", effect)
        self.assertIn("set_character_rite = global_var:kehillah_eldad_dan_rite", effect)
        self.assertIn("create_dynamic_rite = {", effect)
        self.assertIn("target_divergence = 0", effect)
        self.assertIn("value = scope:kehillah_eldad_new_rite", effect)
        events = read("events/kehillah_eldad_events.txt")
        self.assertIn("trigger = { faith = faith:rabbinic_faith NOT = { exists = global_var:kehillah_eldad_dan_rite } }", events)
        self.assertIn("kehillah_eldad_found_dan_rite_effect = yes", events)
        self.assertIn("ai_chance = { base = 0 }", events)
        rite_defs = ROOT / "common/religion/rite_types"
        for path in rite_defs.glob("*.txt"):
            self.assertNotIn("kehillah_minhag_dan", path.read_text(encoding="utf-8-sig"))

    def test_opening_is_player_only_and_offers_rite_without_ending_story(self):
        start = read("common/on_action/kehillah_eldad_on_actions.txt")
        self.assertIn("is_ai = no", start)
        self.assertIn("id = kehillah_eldad.0006 days = 1", start)
        events = read("events/kehillah_eldad_events.txt")
        opening = events.split("kehillah_eldad.0006 = {", 1)[1]
        self.assertIn("window = fullscreen_event", opening)
        self.assertIn("is_ai = no", opening)
        self.assertIn("NOT = { has_variable = kehillah_eldad_opening_seen }", opening)
        self.assertIn("kehillah_eldad_found_dan_rite_effect = yes", opening)
        self.assertNotIn("kehillah_eldad_story_finished", opening)

    def test_all_eldad_event_localization_exists(self):
        import re
        events = read("events/kehillah_eldad_events.txt") + read("events/kehillah_visit_events.txt")
        keys = set(re.findall(r"(?:title|desc|name) = (kehillah_eldad\.[a-zA-Z0-9_.]+)", events))
        loc = read("localization/english/kehillah_eldad_l_english.yml")
        for key in keys:
            self.assertRegex(loc, rf"(?m)^ {re.escape(key)}:0 ")

if __name__ == "__main__":
    unittest.main()
