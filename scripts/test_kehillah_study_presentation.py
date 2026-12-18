"""Course labels distinguish a first Read from an interpretation depth."""
import unittest
from pathlib import Path

from kehillah_mastery_methods import METHODS
from kehillah_study_presentation import suffix_lines
from kehillah_track_chance import parse, tokenize


def choose(custom, state):
    """Evaluate the small flat first-valid custom-loc blocks in these scenarios."""
    tree, _ = parse(tokenize(custom))
    body = tree[0][2]
    for name, _, value in body:
        if name != "text":
            continue
        trigger = next((v for k, _, v in value if k == "trigger"), [])
        if all(state.get(k, "no") == expected for k, _, expected in trigger):
            return next(v for k, _, v in value if k == "localization_key")


class PresentationTests(unittest.TestCase):
    def test_unread_core_is_fundamentals_even_with_default_midrash(self):
        custom, _ = suffix_lines(METHODS)
        self.assertEqual(choose("\n".join(custom), {
            "kehillah_current_reading_core_trigger": "yes",
            "kehillah_current_first_read_trigger": "yes",
            "kehillah_reading_current_method": "1",
        }), "kehillah_reading_suffix_fundamentals")

    def test_lesser_book_has_no_method_suffix(self):
        custom, _ = suffix_lines(METHODS)
        self.assertEqual(choose("\n".join(custom), {
            "kehillah_current_reading_core_trigger": "no",
            "kehillah_current_first_read_trigger": "yes",
            "kehillah_reading_current_method": "9",
        }), "kehillah_reading_suffix_none")

    def test_read_core_names_the_selected_track(self):
        custom, _ = suffix_lines(METHODS)
        self.assertEqual(choose("\n".join(custom), {
            "kehillah_current_reading_core_trigger": "yes",
            "kehillah_current_first_read_trigger": "no",
            "kehillah_reading_current_method": "2",
        }), "kehillah_reading_suffix_pshat")

    def test_first_read_completion_title_does_not_claim_track_success(self):
        custom = (Path(__file__).resolve().parents[1] / "common/customizable_localization/kehillah_study_presentation_custom_loc.txt").read_text()
        custom = custom[custom.index("KehillahStudyResultTitle ="):]
        for result, expected in [("1", "fundamentals_success"), ("0", "fundamentals_failure")]:
            with self.subTest(result=result):
                self.assertEqual(choose(custom, {
                    "var:kehillah_study_torah_last_result": result,
                    "kehillah_current_reading_core_trigger": "yes",
                    # After success the Read has already been recorded.
                    "kehillah_current_tracks_open_trigger": "yes",
                }), "kehillah_study_title_" + expected)


if __name__ == "__main__":
    unittest.main()
