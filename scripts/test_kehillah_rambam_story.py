"""The Rambam's 1178 start and story: files agree with each other."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(os.environ.get("KEHILLAH_MOD_ROOT", Path(__file__).resolve().parents[1]))


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


CYCLE = "common/story_cycles/kehillah_rambam_story_cycle.txt"
EVENTS = "events/kehillah_rambam_story_events.txt"
EFFECTS = "common/scripted_effects/kehillah_rambam_story_effects.txt"
LOC = "localization/english/kehillah_rambam_story_l_english.yml"


def event(number):
    text = read(EVENTS)
    start = text.index("\nkehillah_rambam_story.%s = {" % number)
    return text[start:text.index("\n}", start)]


class RambamStoryTests(unittest.TestCase):
    def test_every_text_exists(self):
        source = "".join(re.sub(r"#.*", "", read(p)) for p in (CYCLE, EVENTS, EFFECTS))
        loc = read(LOC)
        used = set(re.findall(r"(?:title|desc|name|custom_tooltip) = (kehillah_rambam_[\w.]+)", source))
        used = {k for k in used if not re.search(r"_(recent|wait|phase|first_copy|copy_to|modifier|copy_|avraham)$", k)}
        self.assertGreater(len(used), 25)
        for key in used:
            self.assertRegex(loc, r"(?m)^ %s:0 " % re.escape(key))
        for seat in re.findall(r"SEAT = (\w+)", source):
            self.assertRegex(loc, r"(?m)^ kehillah_rambam_copy_%s_tt:0 " % seat)

    def test_every_event_fired_is_defined(self):
        events = read(EVENTS)
        fired = set(re.findall(r"kehillah_rambam_story\.(\d{4})\b", read(CYCLE) + events + read(EFFECTS)))
        for number in fired:
            self.assertIn("\nkehillah_rambam_story.%s = {" % number, events)

    def test_starts_only_for_a_player_and_ends_with_him(self):
        start = read(EFFECTS).split("kehillah_rambam_idea_effect", 1)[0]
        for token in ("this = character:maimonides_1", "is_ai = no", "is_alive = yes"):
            self.assertIn(token, start)
        self.assertIn("on_owner_death = { end_story = yes }", read(CYCLE))
        self.assertIn("end_story = yes", event("0004"))

    def test_every_answer_closes_the_letter(self):
        letter = event("0003")
        self.assertEqual(letter.count("\toption = {"), 3)
        self.assertEqual(letter.count("kehillah_rambam_answered_effect = yes"), 3)

    def test_heavy_effects_stay_out_of_options(self):
        for number in ("0001", "0002", "0003", "0004"):
            for heavy in ("kehillah_rambam_idea_effect", "kehillah_days_give_copy_effect",
                          "kehillah_review_haskamah_effect", "kehillah_review_cherem_effect"):
                self.assertNotIn(heavy, event(number))

    def test_he_knows_what_the_code_asks(self):
        block = read("common/scripted_effects/kehillah_depth_background_effects.txt").split("character:maimonides_1 ?= {", 1)[1]
        block = block[:block.index("\n    }\n")]
        for order in ("zeraim", "moed", "nashim", "nezikin", "kodashim", "tahorot"):
            self.assertIn("W = work_bavli_%s " % order, block)


if __name__ == "__main__":
    unittest.main()
