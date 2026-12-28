"""Work for a lord as a job that is done (2026-12-27): nothing may be missing."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = ["goods", "taxes", "letter", "scripture", "book", "hebrew", "child",
         "physic", "audit", "news", "poem", "post", "debt", "envoy"]
# Their last part, or their first, is one of the older scenes.
SHORT = {"post": {2, 3}, "debt": {1, 2}, "envoy": {1, 2},
         # In kehillah_learned_work_events.txt; the old ids are stubs.
         "scripture": set(), "book": set(), "hebrew": set(), "child": set()}
STUBS = ("14", "15", "16", "17")


def read(path):
    return re.sub(r"#[^\n]*", "", (ROOT / path).read_text(encoding="utf-8-sig"))


class JobTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.events = read("events/kehillah_job_events.txt")
        cls.ids = set(re.findall(r"^kehillah_job\.(\d+) = ", cls.events, re.M))
        cls.draw = read("common/scripted_effects/kehillah_job_draw_effects.txt")
        cls.loc = (ROOT / "localization/english/kehillah_job_l_english.yml").read_text(encoding="utf-8-sig")

    def test_every_part_of_every_kind_has_a_scene(self):
        for number, kind in enumerate(KINDS, 11):
            for part in SHORT.get(kind, {1, 2, 3}):
                with self.subTest(kind=kind, part=part):
                    self.assertTrue([i for i in self.ids if i.startswith(f"{number}{part}")])

    def test_every_scene_is_drawn_and_every_drawn_scene_exists(self):
        drawn = set(re.findall(r"EVENT = kehillah_job\.(\d+)", self.draw))
        scenes = {i for i in self.ids if 1100 < int(i) < 2500 and not i.startswith(STUBS)}
        self.assertEqual(scenes, drawn)

    def test_every_text_exists(self):
        keys = set(re.findall(r"^ ([\w.]+):\d", self.loc, re.M))
        named = set(re.findall(r"\b(?:title|desc|name|KEY) = (kehillah_job\.\d+\.[\w.]+)", self.events))
        rolled = {k + end for k in re.findall(r"KEY = (kehillah_job\.\d+\.\w+)", self.events) for end in (".win", ".lose")}
        self.assertEqual(set(), (named | rolled) - keys)

    def test_learned_work_has_its_windows_and_texts(self):
        events = read("events/kehillah_learned_work_events.txt")
        ids = set(re.findall(r"^kehillah_learned\.(\d+) = ", events, re.M))
        effects = read("common/scripted_effects/kehillah_learned_work_effects.txt")
        played = set(re.findall(r"kehillah_learned\.(\d+)", effects)) | set(re.findall(r"(?:ONE|TWO|THREE|FOUR|END) = (\d+)", effects))
        self.assertEqual(set(), played - ids)
        loc = (ROOT / "localization/english/kehillah_learned_work_l_english.yml").read_text(encoding="utf-8-sig")
        keys = set(re.findall(r"^ ([\w.]+):\d", loc, re.M))
        named = set(re.findall(r"\b(?:title|desc|name|KEY) = (kehillah_learned\.\d+\.[\w.]+)", events))
        rolled = {k + end for k in re.findall(r"KEY = (kehillah_learned\.\d+\.\w+)", events) for end in (".win", ".lose")}
        self.assertEqual(set(), (named | rolled) - keys)

    def test_every_contract_begins_a_job(self):
        text = read("common/task_contracts/kehillah_task_contracts.txt") + read("common/task_contracts/kehillah_more_task_contracts.txt")
        begun = re.findall(r"kehillah_ct_begin\w*_effect = \{ EVENT = (\w+)\.\d+", text)
        self.assertGreaterEqual(len(begun), 13)
        self.assertEqual({"kehillah_job"}, set(begun))


if __name__ == "__main__":
    unittest.main()
