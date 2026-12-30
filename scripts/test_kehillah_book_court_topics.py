"""The court topics of a book on a line of its own (2026-12-29): every book has one, in the words the library uses."""
import re
import unittest
from pathlib import Path

from kehillah_book_court_record import books
from kehillah_book_court_topics import CUSTOM, LOC, VALUES, build
from kehillah_din_topics import ALL

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def texts(rel):
    return dict(re.findall(r'^ ([\w.\-]+):0 "(.*)"$', read(rel), re.M))


class CourtTopics(unittest.TestCase):
    def test_the_generated_files_are_current(self):
        for rel, lines in build().items():
            self.assertEqual(read(rel), "\n".join(lines) + "\n", rel)

    def test_a_line_shows_when_it_has_words(self):
        """The windows read both values and both texts of any book by its name, "-" for one written in play."""
        order, cited = books()
        loc = texts(LOC)
        for name in ("topics", "readings"):
            value = dict(re.findall(rf"^kehillah_book_court_{name}_(-|work_\w+) = \{{ value = (\d+)", read(VALUES), re.M))
            self.assertEqual(list(value), ["-"] + order)
            text = "kehillah_book_court_" + ("readings_" if name == "readings" else "")
            for f in order:
                self.assertEqual(value[f] != "0", bool(loc[text + f]), f)
        self.assertEqual([f for f in order if loc[f"kehillah_book_court_{f}"]], cited)

    def test_the_words_are_those_of_the_library_card(self):
        gives = texts("localization/english/kehillah_book_gives_generated_l_english.yml")
        loc = texts(LOC)
        for f in books()[1]:
            self.assertTrue(gives[f"kehillah_book_gives_{f}"].endswith(loc[f"kehillah_book_court_{f}"]), f)

    def test_a_book_written_in_play_names_all_a_court_counts(self):
        custom = read(CUSTOM)
        rule = re.search(r"^kehillah_din_authored_covers_book_trigger = \{.*?^\}", read(
            "common/scripted_triggers/kehillah_open_book_generated_triggers.txt"), re.M | re.S)[0]
        orders = set(re.findall(r"kehillah_bk_seder \?= flag:(\w+)", rule))
        self.assertEqual(set(re.findall(r"kehillah_bk_seder \?= flag:(\w+)", custom)), orders)
        self.assertEqual(set(re.findall(r"var:(kehillah_bk_\w+)", rule)), set(re.findall(r"var:(kehillah_bk_\w+)", custom)))
        for n in (1, 2):
            self.assertEqual(re.findall(rf"kehillah_bk_topic_{n} \?= flag:(\w+)", custom), ALL)
        keys = {**texts(LOC), **texts("localization/english/kehillah_din_topics_l_english.yml")}
        for key in re.findall(r"localization_key = (\S+)", custom) + re.findall(r"\$(\w+)\$|#tooltip:(\w+)", read(LOC)):
            for k in [key] if isinstance(key, str) else filter(None, key):
                self.assertIn(k, keys)

    def test_both_windows_show_it_and_hide_it(self):
        line = "text = \"[Localize( Concatenate( 'kehillah_book_court_', Scope.GetFlagName ) )]\""
        for page, rows in (("learning_window", 2), ("sefarim_ledger", 1)):
            gui = read(f"gui/kehillah_{page}.gui")
            self.assertEqual(len(re.findall(r"(?<!\w)" + re.escape(line), gui)), rows, page)
            self.assertEqual(gui.count("'kehillah_book_court_topics_', Scope.GetFlagName"), rows, page)


if __name__ == "__main__":
    unittest.main()
