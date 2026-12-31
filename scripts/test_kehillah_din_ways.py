"""How each Bet Din answer is argued (2026-12-29): docs/implementation/2026-12-29-bet-din-ways-of-arguing.md."""
import re
import unittest
from pathlib import Path

import kehillah_generate_answer_tooltips as tooltips
from kehillah_din_topics import TOPIC_ORDERS
from kehillah_generate_ruling_cases import WAYS, ev, letter, load_cases, rests_line

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def event(c, k):
    return re.search(rf"^{re.escape(ev(c, k))} = \{{.*?^\}}", read(c["file"]), re.M | re.S)[0]


def options(text):
    return re.findall(r"^\toption = \{\n(.*?)^\t\}", text, re.M | re.S)


class Ways(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = load_cases()
        cls.loc = "".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("kehillah_din_*.yml"))

    def test_every_answer_has_a_way_and_the_skill_that_goes_with_it(self):
        self.assertEqual(len(self.cases), 40)
        for c in self.cases:
            ways = [a["way"] for a in c["answers"]]
            self.assertEqual(set(ways) - {"law", "reading", "arrangement"}, set(), c["n"])
            self.assertGreaterEqual(len(set(ways)), 2, c["n"])
            self.assertEqual({a["skill"] for a in c["answers"]}, {"learning", "diplomacy", "stewardship"}, c["n"])
            for a in c["answers"]:
                if a["way"] == "arrangement":
                    self.assertIn(a["skill"], ("diplomacy", "stewardship"), c["n"])
                if a["way"] == "reading":  # only a volume of the Talmud can be read another way
                    self.assertTrue(TOPIC_ORDERS[a["topic"]], c["n"])

    def test_the_answer_screens_show_the_way_and_cite_the_book(self):
        for c in self.cases:
            for k in (1, 2, 3):
                text = event(c, k)
                for p, (a, body) in enumerate(zip(c["answers"], options(text), strict=True), 1):
                    where = (c["n"], k, p)
                    self.assertIn(f"POSITION = {p} LETTER = {letter(a)} }}", body, where)
                    # The first effect clears the book, the chance and the style; the second sets them. An arrangement has none.
                    cite = f"kehillah_din_cite_answer_effect = {{ ANSWER = {p} SLOT = {WAYS[a['way']]} }}"
                    self.assertEqual(body.count("kehillah_din_cite_answer_effect"), a["way"] != "arrangement", where)
                    if a["way"] != "arrangement":
                        self.assertLess(body.index("kehillah_din_choose_argument_effect"), body.index(cite), where)
                    # What kind of argument, how likely, what it does.
                    odds = f"kehillah_din_arrangement_preview_effect = {{ LETTER = {letter(a)[-1]} }}" if a["way"] == "arrangement" else f"kehillah_din_answer_preview_effect = {{ ANSWER = {p} LETTER = {letter(a)} SLOT = {WAYS[a['way']]} }}"
                    order = [body.index(x) for x in (f"kehillah_din_rests_{c['n']}_{p} ", odds, "kehillah_din_if_ruled_", f"_answer_{p}_effect")]
                    self.assertEqual(order, sorted(order), where)
                    self.assertEqual(f"kehillah_din_note_{c['n']}_{p}\n" in body, "note" in a, where)
                    self.assertNotIn("random_list", body, where)
                    self.assertEqual("kehillah_din_ai_study_weight" in body, a["way"] != "arrangement", where)
                # One screen a judge: the roll, then the next judge or the ruling.
                after = text[text.index("\tafter = {"):]
                self.assertEqual(after.count("kehillah_din_roll_argument_effect = yes"), 1, (c["n"], k))
                self.assertEqual(re.findall(r"trigger_event = \{ id = ([\w.]+) \}", after), [ev(c, k + 1)], (c["n"], k))

    def test_the_forty_cases_have_no_source_screen(self):
        events = "".join(read(f"events/{p.name}") for p in (ROOT / "events").glob("*.txt"))
        named = set(re.findall(r"kehillah_bet_din\.\d+", events))
        self.assertEqual({ev(c, 5) for c in self.cases} & named, set())
        self.assertEqual(events.count("kehillah_din_prepare_argument_citations_effect"), 77)  # the older cases
        self.assertNotRegex(self.loc, r"(?m)^ kehillah_bet_din\.\w+\.argue:")

    def test_what_the_hover_shows_is_what_he_argues_with(self):
        effects = read("common/scripted_effects/kehillah_din_ways_effects.txt")
        cite = re.search(r"^kehillah_din_cite_answer_effect = \{.*?^\}", effects, re.M | re.S)[0]
        for name, shown in (("argument_final_chance", "chance"), ("argument_final_exc", "exc"), ("argument_cited_work", "work")):
            self.assertIn(f"name = kehillah_din_{name} value = root.var:kehillah_din_ans_$ANSWER$_{shown} ", cite)
        self.assertIn("name = kehillah_din_argument_style value = flag:$SLOT$", cite)
        # For AI judges too: they cite by it.
        study = re.search(r"^kehillah_din_study_answer_effect = \{.*?^\}", effects, re.M | re.S)[0]
        self.assertNotIn("is_ai", study)

    def test_an_ordinance_can_be_reached(self):
        for c in self.cases:
            if c.get("ordinance"):
                way = c["answers"][c["ordinance"]["pos"] - 1]["way"]
                self.assertEqual("kehillah_din_ordinance_offered_strong_trigger" in event(c, 4), way == "arrangement", c["n"])
                self.assertEqual("kehillah_din_ordinance_strong_tt" in event(c, 4), way == "arrangement", c["n"])

    def test_the_hovers_have_their_words(self):
        for c in self.cases:
            for p, a in enumerate(c["answers"], 1):
                self.assertIn(f' kehillah_din_rests_{c["n"]}_{p}:0 "{rests_line(a)}"', self.loc)
        effects = read("common/scripted_effects/kehillah_din_ways_effects.txt")
        self.assertNotIn("random_list", effects[effects.index("kehillah_din_answer_preview_effect = {"):])
        for key in set(re.findall(r"(?:custom_tooltip|text) = (kehillah_din_ans_\$ANSWER\$_[\w$]+|kehillah_din_\w+)\s", effects)):
            for p in (1, 2, 3):
                for x in "abc" if "$LETTER$" in key and "_arr_" not in key else "a":
                    self.assertIn(f" {key.replace('$ANSWER$', str(p)).replace('$LETTER$', x)}:0 ", self.loc)

    def test_what_feeds_a_chance_is_one_level_down(self):
        """The hover has the chances and what they bring; every part of them is a line of Details, and every line has its text."""
        effects = read("common/scripted_effects/kehillah_din_ways_effects.txt")
        self.assertNotRegex(effects, r"= kehillah_din_f_\w+_tt")
        for name, lines in tooltips.parts().items():
            for _, key in lines:
                self.assertIn(f" {key}:0 ", self.loc, name)
                self.assertIn(f" {key}_why:0 ", self.loc, name)
        shown = {n for k, t in tooltips.details().items() if k.endswith("_details") for n in re.findall(r"Custom\('(KehillahDinWhy\w+)'\)", t)}
        self.assertEqual(shown, set(tooltips.parts()) | {f"KehillahDinWhyExceptional{p}" for p in (1, 2, 3)})

    def test_the_generated_tooltips_are_current(self):
        for rel, text in (("common/customizable_localization/kehillah_din_answer_custom_loc.txt", tooltips.custom_loc()),
                          ("localization/english/kehillah_din_answer_tooltips_generated_l_english.yml", tooltips.loc())):
            self.assertEqual(read(rel), text.lstrip("\ufeff"), rel)

    def test_every_book_an_answer_can_name_has_a_link(self):
        # The hover makes the key kehillah_din_link_<flag> from the variable's flag.
        links = set(re.findall(r"^ kehillah_din_link_(\w+):", self.loc, re.M))
        named = read("common/scripted_effects/kehillah_din_citation_generated_effects.txt") + read("common/scripted_effects/kehillah_din_ways_effects.txt")
        flags = set(re.findall(r"flag:(work_\w+|mishnah_broad)", named))
        self.assertGreater(len(flags), 100)
        self.assertEqual(flags - links, set())


if __name__ == "__main__":
    unittest.main()
