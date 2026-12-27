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
        # 2026-12-27: his story is told in the leader's house, and its conditions have a trigger.
        self.assertIn("trigger = { kehillah_visit_eldad_can_tell_trigger = yes }", visit)
        telling = read("common/scripted_triggers/kehillah_visit_triggers.txt").split("kehillah_visit_eldad_can_tell_trigger = {", 1)[1].split("\n}\n", 1)[0]
        self.assertIn("this = character:9001112", telling)
        self.assertIn("NOT = { has_variable = kehillah_eldad_received }", telling)
        self.assertIn("NOT = { has_variable = kehillah_eldad_rebuffed }", telling)
        events = read("events/kehillah_eldad_events.txt")
        self.assertIn("gold >= 10", events)
        self.assertIn("pay_short_term_gold = { target = root gold = 10 }", events)
        # 2026-12-27: the roll moved into one effect shared by the eight answers.
        effects = read("common/scripted_effects/kehillah_eldad_effects.txt")
        self.assertIn("value = scope:kehillah_visit_leader.learning", effects)
        self.assertIn("trigger_event = kehillah_eldad.0002", effects)
        self.assertIn("trigger_event = kehillah_eldad.0003", effects)
        self.assertNotIn("trigger_event = kehillah_eldad.0005", events + effects)
        self.assertIn("name = kehillah_eldad_rebuffed value = yes years = 5", events)
        trigger = read("common/scripted_triggers/kehillah_visit_triggers.txt")
        self.assertIn("NOT = { has_variable = kehillah_eldad_rebuffed }", trigger)
        self.assertIn("NOT = { this = character:9001112 }", trigger)
        self.assertIn("name = kehillah_eldad_story_finished value = yes", effects)

    def test_visit_navigation_preserves_settlement_until_exit(self):
        visit = read("events/kehillah_visit_events.txt")
        main = visit.split("kehillah_visit.0001 = {", 1)[1].split("kehillah_visit.0002 = {", 1)[0]
        self.assertNotIn("clear_variable_list = list_of_options", main)
        self.assertIn("kehillah_visit_return_to_settlement_effect = yes", main)
        # 2026-12-27: a street with places. .0003 only forwards saves that had it open.
        self.assertNotIn("trigger_event = kehillah_visit.0003", visit)
        def event(number):
            return visit.split(f"kehillah_visit.{number} = {{", 1)[1].split("\n}\n", 1)[0]
        for option in ("kehillah_visit.0001.house", "kehillah_visit.0001.synagogue", "kehillah_visit.0001.market"):
            self.assertIn(f"name = {option}\n", main)
        for option in ("kehillah_visit.0001.a", "kehillah_visit.0001.b", "kehillah_eldad.visit", "kehillah_petahiah_record_visit"):
            self.assertIn(f"name = {option}\n", event("0006"))
        for option in ("kehillah_visit.0001.c", "kehillah_home_visit_join"):
            self.assertIn(f"name = {option}\n", event("0009"))
        recruit = event("0002")
        self.assertEqual(recruit.count("trigger_event = kehillah_visit.0005"), 3)
        self.assertEqual(recruit.count("trigger_event = kehillah_visit.0006"), 1)
        effects = read("common/scripted_effects/kehillah_eldad_effects.txt")
        self.assertIn("trigger_event = kehillah_visit.0001", effects)
        self.assertNotIn("kehillah_visit.0003", effects)

    def test_every_topic_has_a_plain_and_a_wonder_answer(self):
        events = read("events/kehillah_eldad_events.txt")
        loc = read("localization/english/kehillah_eldad_l_english.yml")
        for topic in ("river", "war", "road", "law"):
            for how, other in (("plain", "wonder"), ("wonder", "plain")):
                self.assertIn(f"TOPIC = {topic} HOW = {how} OTHER = {other}", events)
                self.assertRegex(loc, rf"(?m)^ kehillah_eldad\.0001\.{topic}\.{how}:0 ")

    def test_visit_texts_exist(self):
        import re
        events = read("events/kehillah_visit_events.txt")
        loc = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("kehillah_*.yml"))
        keys = set(re.findall(r"(?:title|desc|name) = (kehillah_visit\.[a-zA-Z0-9_.]+)", events))
        self.assertGreater(len(keys), 20)
        for key in keys:
            self.assertRegex(loc, rf"(?m)^ {re.escape(key)}:0 ")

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
        opening = events.split("kehillah_eldad.0006 = {", 1)[1].split("kehillah_eldad.0007 = {", 1)[0]
        self.assertIn("kehillah_eldad.0006.goal_tt", opening)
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
