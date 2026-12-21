"""Every Bet Din case has a topic, and every topic of a case has a book (2026-12-21)."""
import json
import re
import unittest
from pathlib import Path

from kehillah_din_topics import CASE_TOPICS, TOPIC_ORDERS, WITH_ORDER, work_topics

ROOT = Path(__file__).resolve().parents[1]
WORKS = json.loads((ROOT / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8"))["works"]


class DinTopics(unittest.TestCase):
    def test_every_case_in_the_docket_has_a_topic(self):
        text = "".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "common/scripted_effects").glob("kehillah_bet_din*.txt"))
        text += "".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "events").glob("kehillah_bet_din*.txt"))
        cases = {int(n) for n in re.findall(r"CASE = (\d+)", text)}
        self.assertGreater(len(cases), 100)
        self.assertEqual(cases - set(CASE_TOPICS), set())

    def test_case_topics_exist_and_some_book_covers_each_case(self):
        for n, topics in CASE_TOPICS.items():
            self.assertIn(topics[0], TOPIC_ORDERS, n)
            self.assertTrue(topics[1] is None or topics[1] in TOPIC_ORDERS, n)
            self.assertTrue(any(set(work_topics(f, w)) & set(topics) for f, w in WORKS.items()), n)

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
