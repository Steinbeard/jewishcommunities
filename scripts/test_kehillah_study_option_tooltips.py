"""The option tooltip's group copies keep the roll's values and show numbers in each line."""
import unittest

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


if __name__ == "__main__":
    unittest.main()
