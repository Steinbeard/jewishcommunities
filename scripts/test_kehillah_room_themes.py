"""The faith and learning themes show our rooms, and every picture our script names exists."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


class RoomThemes(unittest.TestCase):
    def test_court_comes_first_and_the_church_last(self):
        text = read("common/event_themes/kehillah_room_themes.txt")
        faith, learning = text.split("\nlearning = {")
        order = ["kehillah_bet_din_background", "reference = terrain",
                 "kehillah_synagogue_background", "reference = temple"]
        places = [faith.index(name) for name in order]
        self.assertEqual(places, sorted(places))
        self.assertLess(learning.index("kehillah_bet_din_background"), learning.index("reference = study"))

    def test_named_backgrounds_are_defined(self):
        defined = read("common/event_backgrounds/kehillah_event_backgrounds.txt")
        for name in re.findall(r"reference = (kehillah_\w+)", read("common/event_themes/kehillah_room_themes.txt")):
            self.assertRegex(defined, rf"(?m)^{name} = \{{")

    def test_every_picture_of_ours_exists(self):
        missing = set()
        for folder in ("event_backgrounds", "decisions", "activities/activity_types"):
            for path in (ROOT / "common" / folder).glob("*.txt"):
                for picture in re.findall(r'"(gfx/interface/illustrations/[^"]*/(?:kehillah|activity_kehillah)_[^"]+\.dds)"',
                                          path.read_text(encoding="utf-8-sig")):
                    if not (ROOT / picture).exists():
                        missing.add(picture)
        self.assertEqual(missing, set())


if __name__ == "__main__":
    unittest.main()
