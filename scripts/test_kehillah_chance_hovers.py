"""2026-12-22: the study chance's rows that explain themselves on hover change no odds."""
import itertools
import re
import unittest
from pathlib import Path

import kehillah_chance_hovers as hovers

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


VALUES, CUSTOM, LOC = read(hovers.VALUES_OUT), read(hovers.CUSTOM_OUT), read(hovers.LOC_OUT)
CHANCES = read("common/script_values/kehillah_library_language_values.txt")
TRACKS = read("common/script_values/kehillah_track_chance_generated_values.txt")
KEYS = set()
for path in (ROOT / "localization/english").rglob("*.yml"):
    KEYS |= set(re.findall(r"^\s+([\w.\-]+):\d* ", path.read_text(encoding="utf-8-sig"), re.M))


class ChanceHovers(unittest.TestCase):
    def test_study_row_pays_what_the_two_rows_paid(self):
        for rabbinic, rite, personal in itertools.product((0, 1), repeat=3):
            bonus = 6 if personal else 3 if rite else 0
            truth = {hovers.FOLLOWER: 1, hovers.RABBINIC: rabbinic, hovers.PERSONAL: personal,
                     f"NOT = {{ {hovers.RABBINIC} }}": 1 - rabbinic, "kehillah_has_scholarly_study_trigger = yes": rite or personal}
            old = {"law": 8 * rabbinic + bonus * rabbinic, "scripture": 8 + bonus * (1 - rabbinic), "torah": 8}
            for kind, want in old.items():
                total, chained = 0, False
                for line in hovers.tradition_terms(kind):
                    word, limit, value = re.match(r"\s*(if|else_if) = \{ limit = \{ (.*?) \} add = \{ value = (\w+)", line).groups()
                    rest = limit
                    met = True
                    for cond in sorted(truth, key=len, reverse=True):
                        if cond in rest:
                            rest = rest.replace(cond, "")
                            met = met and bool(truth[cond])
                    self.assertEqual("", rest.strip(), limit)
                    if word == "if":
                        chained = False
                    if met and not chained:
                        total += 8 if value.endswith("talmud_torah") else bonus
                    chained = chained or met
                self.assertEqual(want, total, (kind, rabbinic, rite, personal))

    def test_a_written_book_of_law_gives_a_karaite_no_torah_row(self):
        body = re.search(r"^kehillah_lib_chance_g1_work_authored_01 = \{\n(.*?)^\}", CHANCES, re.S | re.M).group(1)
        self.assertRegex(body, r"if = \{\s*limit = \{ kehillah_lib_genre_work_authored_01 = 2 \}\s*if = \{ limit = \{ kehillah_study_tradition_law_value > 0 \}")
        self.assertRegex(body, r"else = \{\s*if = \{ limit = \{ kehillah_study_tradition_torah_value > 0 \}")

    def test_every_label_key_exists(self):
        for text in (CHANCES, TRACKS):
            for key in set(re.findall(r"desc = (KEHILLAH_(?:STUDY_TRADITION|STANDING|TEACHER|RECEIVED|BOOKS|FAMILY)_ROW_\w+)", text)):
                self.assertIn(key, KEYS)
        for key in set(re.findall(r"localization_key = (\w+)", CUSTOM)) | set(re.findall(r"#tooltip:(\w+)", LOC)) | set(re.findall(r"desc = (KEHILLAH_\w+)", VALUES)):
            self.assertIn(key, KEYS)
        named = set(re.findall(r"^(Kehillah\w+) = \{", CUSTOM, re.M))
        self.assertLessEqual(set(re.findall(r"Custom\('(\w+)'\)", LOC)), named)
        for key in set(re.findall(r"'(KEHILLAH_TEACHER_KNOWS_\w+)'", LOC)):
            self.assertIn(key, KEYS)

    def test_the_old_static_labels_are_gone(self):
        for text in (CHANCES, TRACKS):
            self.assertNotRegex(text, r"KEHILLAH_LIB_CHANCE_(STANDING|TALMUD_TORAH|SCHOLARLY)|KEHILLAH_READ_STANDING|KEHILLAH_DEPTH_CHANCE_(REBBE|TEACHER|RECEIVED|BOOKS|FAMILY)")

    def test_standing_and_limit_answer_for_every_book(self):
        books = set(re.findall(r"^kehillah_lib_chance_g1_(work_\w+?) = ", CHANCES, re.M))
        for book in books:
            self.assertIn(f"\nkehillah_study_at_limit_{book} = ", VALUES)
            self.assertIn(f"KEHILLAH_STANDING_ROW_{book}", KEYS)
        for book in re.findall(r"^kehillah_study_at_limit_(\w+) = \{", VALUES, re.M):
            self.assertIn(f"KEHILLAH_CHANCE_YOU_LIMIT_{book}", KEYS)

    def test_book_rows_list_exactly_the_books_that_count(self):
        methods = read("common/script_values/kehillah_mastery_methods_generated_values.txt")
        bodies = dict(re.findall(r"^(kehillah_reading_work_\w+_(?:books|family)_line) = \{\n(.*?)^\}", methods, re.S | re.M))
        texts = dict(re.findall(r'^ (KEHILLAH_\w+):0 "(.*)"$', LOC, re.M))
        counted = lambda body: sorted(re.findall(r"flag:(\w+) \} \} add = kehillah_study_bonus_(\w+)", body))
        listed = lambda text: sorted(re.findall(r"KehillahBookAid_(\w+)_(small|medium|large)'", text))
        rows = re.findall(r"^ KEHILLAH_BOOKS_LIST_(work_\w+)_([a-z]+):0 ", LOC, re.M)
        self.assertGreater(len(rows), 50)
        for work, method in rows:
            text = texts[f"KEHILLAH_BOOKS_LIST_{work}_{method}"]
            self.assertEqual(counted(bodies[f"kehillah_reading_{work}_{method}_books_line"]), listed(text), (work, method))
            family = bodies.get(f"kehillah_reading_{work}_{method}_family_line")
            self.assertEqual(family is not None, f"$KEHILLAH_FAMILY_LIST_{method}$" in text, (work, method))
            if family:
                self.assertEqual(counted(family), listed(texts[f"KEHILLAH_FAMILY_LIST_{method}"]), (work, method))
        for key in set(re.findall(r"\$(KEHILLAH_\w+|kehillah_lib_name_\w+)\$", LOC)):
            self.assertIn(key, KEYS)

    def test_teacher_hover_covers_the_whole_quality(self):
        base, skills, traits, opinion = hovers.quality_terms(read(hovers.QUALITY))
        for who in hovers.TEACHERS:
            body = re.search(rf"^{hovers.shown(who)} = \{{\n(.*?)^\}}", VALUES, re.S | re.M).group(1)
            self.assertEqual(1 + len(skills) + len(traits) + 2, body.count("desc = "))


if __name__ == "__main__":
    unittest.main()
