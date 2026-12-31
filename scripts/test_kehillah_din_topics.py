"""Every Bet Din case has a topic, and every topic of a case has a book (2026-12-21)."""
import json
import re
import unittest
from pathlib import Path

from kehillah_din_topics import ANSWER_TOPICS, CASE_TOPICS, OLDER_CASE_TOPICS, TOPIC_ORDERS, WITH_ORDER, work_topics
from kehillah_din_cases import load_cases

ROOT = Path(__file__).resolve().parents[1]
WORKS = json.loads((ROOT / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8"))["works"]


class DinTopics(unittest.TestCase):
    def test_case_topics_exist_and_some_book_covers_each_case(self):
        for n, topics in CASE_TOPICS.items():
            self.assertIn(len(topics), (1, 2, 3), n)
            self.assertEqual(set(topics) - set(TOPIC_ORDERS), set(), n)
            self.assertTrue(any(set(work_topics(f, w)) & set(topics) for f, w in WORKS.items()), n)

    # 2026-12-29: each answer of the forty rewritten cases rests on a topic.
    def test_every_answer_of_the_forty_has_a_topic_some_book_covers(self):
        cases = load_cases()
        self.assertEqual(len(cases), 40)
        self.assertEqual({c["n"] for c in cases}, set(ANSWER_TOPICS))
        self.assertEqual(set(ANSWER_TOPICS) & set(OLDER_CASE_TOPICS), set())
        for c in cases:
            topics = [a.get("topic") for a in c["answers"]]
            self.assertEqual(len(topics), 3, c["n"])
            self.assertEqual(set(CASE_TOPICS[c["n"]]), set(topics), c["n"])
            for t in topics:
                self.assertIn(t, TOPIC_ORDERS, c["n"])
                self.assertTrue(any(t in work_topics(f, w) for f, w in WORKS.items()), (c["n"], t))

    def test_a_ruling_is_remembered_by_its_topics(self):
        """kehillah_din_recent_topics: a judge who ruled on taxes may be moved to write a law about them."""
        effects = (ROOT / "common/scripted_effects/kehillah_din_flow_generated_effects.txt").read_text(encoding="utf-8-sig")
        self.assertEqual(effects.count("kehillah_din_set_topics_effect = {"), 40)
        for n, topics in ANSWER_TOPICS.items():
            three = (list(dict.fromkeys(topics)) + ["none", "none"])[:3]
            call = "kehillah_din_set_topics_effect = { " + " ".join(f"T{i} = {x}" for i, x in enumerate(three, 1)) + " }"
            self.assertIn(call, effects, n)

    def test_every_book_of_law_carries_topics(self):
        for f, w in WORKS.items():
            if w.get("form") in ("code", "responsa", "oral_torah"):
                self.assertTrue(work_topics(f, w), f)

    def test_tax_cases_need_a_book_of_law(self):
        covered = [f for f, w in WORKS.items() if "taxes" in work_topics(f, w)]
        self.assertNotIn("taxes", WITH_ORDER)
        self.assertTrue(covered)
        self.assertFalse([f for f in covered if "bavli" in f or "mishnah" in f])


if __name__ == "__main__":
    unittest.main()
