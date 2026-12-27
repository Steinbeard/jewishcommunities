"""The first reading's two lines name what each book really teaches and helps with."""
import json
import re
import unittest
from pathlib import Path

import kehillah_book_forms as forms
import kehillah_study_book_intro as intro
from kehillah_reading_traditions import NO_TEACH, PRIMARY

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig")


LOC = dict(re.findall(r'^ ([\w.\-]+):0 "(.*)"$', read(intro.LOC), re.M))
CUSTOM = read(intro.CUSTOM)
DATA = json.loads(read("scripts/kehillah_library_catalog.json"))
BOOKS = [w for w in DATA["order"] if not w.startswith("work_authored_")]
WAY = re.compile(r"\[kehillah_reading_(\w+)\|E\]")


class BookIntroTests(unittest.TestCase):
    def test_every_book_says_what_it_is(self):
        for work in [*BOOKS, "-"]:  # "-" is any book written in play
            self.assertTrue(LOC[f"kehillah_study_about_{work}"], work)
            self.assertIn(f"kehillah_study_gives_{work}", LOC)
            # 2026-12-27: minor books and books written in play had none, and showed the key.
            self.assertIn(f"kehillah_study_gives_core_{work}", LOC)

    def test_tenets_named_are_the_tenets_taught(self):
        text = read(intro.TENET_EFFECTS)
        for work in BOOKS:
            body = re.search(rf"^kehillah_sefer_work_tenets_{work}_effect = \{{\n(.*?)^\}}", text, re.M | re.S)[1]
            taught = set(re.findall(r"TENET = (\w+)", body + "".join(forms.read_reward_lines(work))))
            for key in ("gives_", "gives_core_"):
                line = LOC.get(f"kehillah_study_{key}{work}")
                if line is not None:
                    self.assertEqual(set(re.findall(r"GetTenetType\('(\w+)'\)", line)), taught, (key, work))

    def test_way_taught_and_ways_helped(self):
        for work in BOOKS:
            line = LOC[f"kehillah_study_gives_{work}"]
            taught = re.findall(r"KehillahStudyWayKnown_(\w+)'", line)
            if work in NO_TEACH:
                self.assertEqual(taught, [], work)
            elif work in PRIMARY:
                self.assertEqual(taught, [PRIMARY[work]], work)
            helps = line.split("helps me study#!#!", 1)[1] if "helps me study" in line else ""
            real = {m for _t, ways in forms.COMMENTARY.get(work, ()) for m in ways} | set(forms.FAMILY.get(work, {}))
            self.assertEqual(set(WAY.findall(helps)), real, work)

    def test_a_book_that_does_nothing_leaves_no_gap(self):
        silent = {w for w in BOOKS if not LOC[f"kehillah_study_gives_{w}"]}
        self.assertEqual(silent - {w for w in BOOKS if forms.is_target(w)}, {"work_gezerot_tatnu", "work_massaot_binyamin"})
        for key, line in LOC.items():
            if key.startswith("kehillah_study_gives_") and line and "Authored" not in line:
                self.assertTrue(line.startswith("\\n\\n"), key)
                self.assertNotIn("+[", line, "amounts belong in the hover")

    def test_custom_loc_and_keys_exist(self):
        defined = set(re.findall(r"^(Kehillah\w+) = \{", CUSTOM, re.M))
        used = {name for line in LOC.values() for name in re.findall(r"Custom\('(KehillahStudy\w+)'\)", line)}
        self.assertLessEqual(used, defined)
        self.assertEqual(defined - used, {"KehillahStudyOpeningAbout"})
        gives = read("localization/english/kehillah_book_gives_generated_l_english.yml")
        for key in {k for line in LOC.values() for k in re.findall(r"#tooltip:(\w+) ", line) if not k.endswith("_")}:
            self.assertRegex(gives, rf'(?m)^ {key}:0 "[^"]', "the hover has text")

    def test_event_shows_both_on_a_first_reading_only(self):
        event = read("events/kehillah_study_torah_events.txt").split("kehillah_study_torah.0002 = {", 1)[1].split("\n\timmediate", 1)[0]
        for key, core in (("KEHILLAH_STUDY_GIVES_CORE", "yes"), ("KEHILLAH_STUDY_GIVES", "no")):
            self.assertRegex(event, rf"kehillah_current_first_read_trigger = yes kehillah_current_reading_core_trigger = {core} \}}\s+desc = {key}\n")
        self.assertIn("Custom('KehillahStudyOpeningAbout')", read("localization/english/kehillah_study_flow_l_english.yml"))
        self.assertIn("kehillah_current_first_read_trigger = yes", CUSTOM.split("KehillahStudyOpeningAbout = {")[1][:120])


if __name__ == "__main__":
    unittest.main()
