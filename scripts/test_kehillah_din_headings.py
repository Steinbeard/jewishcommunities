"""Every heading of the Bet Din's hovers has an effect text and a text (2026-12-29)."""
import glob
import os
import re
import unittest

import kehillah_din_headings as headings

ROOT = headings.ROOT


def defined_effect_texts():
    names = set()
    for path in glob.glob(os.path.join(ROOT, "common", "effect_localization", "*.txt")):
        with open(path, encoding="utf-8-sig") as handle:
            names.update(re.findall(r"^([A-Za-z0-9_]+)\s*=\s*\{", handle.read(), re.M))
    return names


def defined_texts():
    names = set()
    for path in glob.glob(os.path.join(ROOT, "localization", "english", "kehillah_din_*.yml")):
        with open(path, encoding="utf-8-sig") as handle:
            names.update(re.findall(r"^ ([A-Za-z0-9_.]+):", handle.read(), re.M))
    return names


class Headings(unittest.TestCase):
    def test_there_are_headings(self):
        keys = headings.heading_keys()
        self.assertIn("kehillah_din_if_ruled_head", keys)
        self.assertIn("kehillah_din_ans_1_held_head", keys)
        self.assertIn("kehillah_din_arr_a_failed_head", keys)
        self.assertGreater(len(keys), 100)

    def test_each_heading_has_an_effect_text(self):
        missing = sorted(set(headings.heading_keys()) - defined_effect_texts())
        self.assertEqual(missing, [], "run scripts/kehillah_din_headings.py")

    def test_each_heading_has_a_text(self):
        missing = sorted(set(headings.heading_keys()) - defined_texts())
        self.assertEqual(missing, [])

    def test_the_file_is_current(self):
        with open(headings.OUT, "rb") as handle:
            self.assertEqual(handle.read(), b"\xef\xbb\xbf" + headings.text().encode("utf-8"), "run scripts/kehillah_din_headings.py")


if __name__ == "__main__":
    unittest.main()
