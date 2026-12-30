"""Every Bet Din case has a topic, and every topic of a case has a book (2026-12-21)."""
import json
import re
import unittest
from pathlib import Path

from kehillah_din_ruling_quotes import QUOTES
from kehillah_din_topics import ANSWER_TOPICS, CASE_TOPICS, OLDER_CASE_TOPICS, TOPIC_ORDERS, WITH_ORDER, work_topics
from kehillah_generate_ruling_cases import WAYS, load_cases
from kehillah_generate_verdict_screen import volume_of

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

    def test_an_answers_passage_can_be_cited_on_its_topic(self):
        # A passage is shown only when the judge cited its volume, and he cites on the answer's topic. These
        # passages come from a volume that does not treat the matter: they are not shown.
        known = {(14, 1, "innovative"), (14, 2, "traditional"), (15, 1, "traditional"), (16, 1, "traditional"),
                 (44, 1, "innovative"), (44, 3, "traditional"), (61, 3, "innovative"), (76, 1, "innovative"),
                 (100, 1, "traditional"), (114, 1, "innovative"),
                 (116, 1, "innovative"), (116, 1, "traditional")}
        lost = set()
        for n, answers in QUOTES.items():
            for pos, ways in answers.items():
                for way, line in ways.items():
                    volume = volume_of(re.search(r" \(([^()]*)\)$", line)[1])
                    if ANSWER_TOPICS[n][pos - 1] not in work_topics(volume, WORKS[volume]):
                        lost.add((n, pos, way))
        self.assertEqual(lost, known)

    def test_the_events_pick_books_on_the_answers_topic(self):
        effects = (ROOT / "common/scripted_effects/kehillah_din_citation_generated_effects.txt").read_text(encoding="utf-8-sig")
        for c in load_cases():
            events = (ROOT / c["file"]).read_text(encoding="utf-8-sig")
            topics = ANSWER_TOPICS[c["n"]]
            # What his study adds is measured on each answer's topic, in the way it is argued; an arrangement has none.
            measured = [(str(i), a["topic"], WAYS[a["way"]]) for i, a in enumerate(c["answers"], 1) if WAYS[a["way"]]]
            for k in (1, 2, 3):
                event = re.search(rf"^kehillah_bet_din\.{c['base']}{k} = \{{.*?^\}}", events, re.M | re.S)[0]
                self.assertEqual(re.findall(r"kehillah_din_study_answer_effect = \{ ANSWER = (\d) TOPIC = (\w+) SLOT = (\w+) LETTER = \w \}", event), measured, (c["n"], k))
                for p in (1, 2, 3):
                    self.assertEqual(event.count(f"custom_tooltip = kehillah_din_rests_{c['n']}_{p}\n"), 1, (c["n"], k, p))
            pick = re.search(rf"^kehillah_din_case_{c['n']}_pick_effect = .*", effects, re.M)[0]
            self.assertEqual(re.findall(r"position \?= (\d) \} kehillah_din_answer_on_(\w+)_effect", pick), [(str(i), t) for i, t in enumerate(topics, 1)])

    def test_the_options_show_what_the_answer_does(self):
        effects = (ROOT / "common/scripted_effects/kehillah_din_ruling_cases_generated_effects.txt").read_text(encoding="utf-8-sig")
        for c in load_cases():
            events = (ROOT / c["file"]).read_text(encoding="utf-8-sig")
            for p, a in enumerate(c["answers"], 1):
                name = f"kehillah_din_case{c['n']}_answer_{p}_effect"
                body = re.search(rf"^{name} = \{{\n(.*?)^\}}", effects, re.M | re.S)[1]
                self.assertEqual(body.split("\n\t"), ("\t" + "\n\t".join(a.get("gain", []) + a.get("cost", [])) + "\n").split("\n\t"))
                self.assertEqual(effects.count(f"\t{name} = yes"), 1)  # the ruling runs the same effect
                for k in (1, 2, 3):
                    event = re.search(rf"^kehillah_bet_din\.{c['base']}{k} = \{{.*?^\}}", events, re.M | re.S)[0]
                    call = f"{name} = yes" if k == 1 else f"scope:kbd_head ?= {{ {name} = yes }}"
                    self.assertEqual(event.count("save_temporary_scope_value_as = { name = kbd_outcome_preview value = 1 }\n\t\t\t" + call), 1, (name, k))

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
