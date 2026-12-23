"""The option tooltip's group copies keep the roll's values and show numbers in each line."""
import re
import unittest
from pathlib import Path

from kehillah_study_option_tooltips import LINE_FORMAT, with_line_format
from kehillah_track_chance import parse, tokenize


def strip_formats(nodes):
    return [(k, op, strip_formats(v) if isinstance(v, list) else v) for k, op, v in nodes if k != "format"]


class OptionTooltipTests(unittest.TestCase):
    TREE = ('value = 0 add = { value = 12 desc = base } '
            'if = { limit = { a = yes } add = { value = { value = x multiply = y } desc = lead format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT" } } '
            'subtract = { value = 3 desc = penalty format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT" } add = plain')

    def test_only_formats_change(self):
        tree = parse(tokenize(self.TREE))[0]
        self.assertEqual(strip_formats(with_line_format(tree)), strip_formats(tree))

    def test_every_described_term_gets_the_text_format(self):
        text = repr(with_line_format(parse(tokenize(self.TREE))[0]))
        self.assertEqual(text.count(LINE_FORMAT), 3)
        self.assertNotIn("KEHILLAH_LIB_CHANCE_TERM_FORMAT", text)

    def test_each_reading_has_a_whole_factors_tooltip(self):
        """The option, its hover and every line the hover names exist, for all 11 readings."""
        root = Path(__file__).resolve().parents[1]
        read = lambda path: (root / path).read_text(encoding="utf-8-sig")
        event = read("events/kehillah_study_torah_events.txt")
        custom = read("common/customizable_localization/kehillah_reading_option_custom_loc.txt")
        shared = read("common/customizable_localization/kehillah_study_flow_custom_loc.txt")
        loc = "".join(p.read_text(encoding="utf-8-sig") for p in (root / "localization/english").glob("kehillah_*.yml"))
        entries = dict(re.findall(r'^ ([\w.]+):\d* "(.*)"', loc, re.M))
        methods = re.findall(r"option_tt_effect = \{ METHOD = (\d+)", event)
        self.assertEqual(len(methods), 11)
        for m in methods:
            self.assertIn(f"#tooltip:kehillah_reading_option_factors_{m} ", entries[f"kehillah_reading_option_mastery_{m}"])
            hover = entries[f"kehillah_reading_option_factors_{m}"]
            for name in re.findall(r"Custom\('(\w+)'\)", hover):
                self.assertIn(f"{name} = {{", custom + shared)
            for key in re.findall(r"\$(\w+)\$", hover) + re.findall(r"localization_key = (\w+)", custom):
                self.assertIn(key, entries)


if __name__ == "__main__":
    unittest.main()
