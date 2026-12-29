"""A book's record at court (2026-12-29): every book has a value to read, and every citable one is counted."""
import re
import unittest
from pathlib import Path

from kehillah_book_court_record import COUNTS, EFFECTS, VALUES, books, build

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


class CourtRecord(unittest.TestCase):
    def test_the_generated_files_are_current(self):
        for rel, lines in build().items():
            self.assertEqual(read(rel), "\n".join(lines) + "\n", rel)

    def test_every_book_has_both_values(self):
        order, cited = books()
        values = read(VALUES)
        for count in COUNTS:
            self.assertEqual(re.findall(rf"^kehillah_book_{count}_(-|work_\w+) = ", values, re.M), ["-"] + order)
        # The same books as the other values the card's hover reads by name.
        state = read("common/script_values/kehillah_book_read_state_generated_values.txt")
        self.assertEqual(set(re.findall(r"^kehillah_book_read_state_(-|work_\w+) = ", state, re.M)), {"-", *order})
        self.assertEqual(re.findall(r"flag:(work_\w+)", read(EFFECTS)), cited)

    def test_every_book_a_judge_can_log_is_counted(self):
        text = read("common/scripted_effects/kehillah_din_citation_generated_effects.txt")
        log = re.search(r"^kehillah_din_cite_log_dispatch_effect = \{.*?^\}", text, re.M | re.S)[0]
        self.assertEqual(set(re.findall(r"flag:(work_\w+)", log)), set(books()[1]))

    def test_the_panel_counts_and_the_card_shows(self):
        panel = read("common/scripted_effects/kehillah_din_argument_effects.txt")
        self.assertEqual(panel.count("kehillah_din_book_records_effect = yes"), 1)
        self.assertEqual(read("gui/kehillah_domicile_library.gui").count('text = "KEHILLAH_BOOK_CARRIED"'), 1)


if __name__ == "__main__":
    unittest.main()
