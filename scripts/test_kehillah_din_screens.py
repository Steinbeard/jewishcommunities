"""The windows of a Bet Din sitting, what their third column reads, and the fixed amounts a ruling settles (2026-12-30).

docs/implementation/2026-12-30-court-large-windows.md. Nothing here runs the game."""
import re
import unittest

import kehillah_generate_din_screens as screens
import kehillah_generate_ruling_cases as cases
from test_kehillah_din_flow import ROOT, body, code
from kehillah_generate_din_flow import read

EFFECTS = "common/scripted_effects/kehillah_din_screen_effects.txt"
COURT = "common/script_values/kehillah_court_values.txt"
COURT_EFFECTS = "common/scripted_effects/kehillah_court_effects.txt"
WINDOWS = ("kehillah_din_court_event", "kehillah_din_recap_event", "kehillah_din_flow_event")
STEPS = ("poor", "narrow", "good", "great", "excellent")


def events():
    """Every event of the mod: its text."""
    out = {}
    for p in (ROOT / "events").glob("*.txt"):
        for m in re.finditer(r"^(kehillah_\w+\.\d+) = \{\n(.*?)^\}", code(p.relative_to(ROOT).as_posix()), re.M | re.S):
            out[m[1]] = m[2]
    return out


class Relief(unittest.TestCase):
    def test_the_amounts_are_fixed(self):
        text = code(COURT)
        amounts = [int(re.search(rf"^kehillah_court_relief_{s} = (\d+)", text, re.M)[1]) for s in STEPS]
        self.assertEqual(amounts, [3, 7, 12, 18, 25])
        for p in list((ROOT / "common").rglob("*.txt")) + list((ROOT / "localization").rglob("*.yml")):
            self.assertNotIn("kehillah_court_relief_share", p.read_text(encoding="utf-8-sig", errors="replace"), p.name)

    def test_authority_is_the_only_modifier(self):
        for s in STEPS:
            b = body(code(COURT), f"kehillah_court_settles_{s}_value")
            self.assertEqual(re.findall(r"kehillah_\w+", b), [f"kehillah_court_relief_{s}", "kehillah_court_relief_scale_value"])

    def test_both_rulings_settle_by_it(self):
        self.assertEqual(code(COURT_EFFECTS).count("name = kc_settles value = kehillah_court_settles_$TIER$_value"), 2)


class Windows(unittest.TestCase):
    def test_every_screen_of_a_sitting_is_large(self):
        all_events = events()
        sitting = {cases.ev(c, k): 2 for c in cases.load_cases() for k in (1, 2, 3, 4)}
        self.assertEqual(len(sitting), 160)
        sitting.update({f"kehillah_bet_din_benches.{n}": k for n, k in (("0002", 1), ("0003", 1), ("0010", 2), ("0021", 2), ("0030", 2), ("0031", 2))})
        sitting["kehillah_din_guest_verdict.0001"] = 2
        for name, kind in sitting.items():
            self.assertIn("window = kehillah_din_court_event\n", all_events[name], name)
            self.assertEqual(re.findall(r"kehillah_din_screen_effect = \{ KIND = (\d) \}", all_events[name]), [str(kind)], name)
        self.assertIn("window = kehillah_din_recap_event\n", all_events["kehillah_bet_din.0099"])
        self.assertIn("kehillah_din_recap_close_effect = yes", all_events["kehillah_bet_din.0099"])

    def test_the_two_places_are_never_the_same_or_the_small_ones(self):
        """The window has two places for people; a third person goes in its column, by the game's three lower places."""
        for name, text in events().items():
            window = re.search(r"window = (\w+)", text)
            if window and window[1] in WINDOWS:
                self.assertIn("left_portrait = {", text, name)
                self.assertNotIn("center_portrait = {", text.replace("lower_center_portrait", ""), name)

    def test_each_window_is_the_frame(self):
        for w in WINDOWS:
            self.assertIn(f'kehillah_din_event_frame = {{\n\tname = "{w}"', read(f"gui/event_windows/{w}.gui"))
        # Asking for an answer's hover in every frame builds its whole list of effects.
        frame = re.sub(r"###.*", "", read("gui/kehillah_din_event_frame.gui"))
        self.assertNotIn("EventOption.GetTooltip", frame)
        self.assertNotIn("button_eventoption", frame)

    def test_braces(self):
        for path in [screens.GUI, EFFECTS, "common/script_values/kehillah_din_screen_values.txt", "gui/kehillah_din_event_frame.gui", *(f"gui/event_windows/{w}.gui" for w in WINDOWS)]:
            text = re.sub(r'"[^"\n]*"', "", re.sub(r"#.*", "", read(path)))
            self.assertEqual(text.count("{"), text.count("}"), path)


class Column(unittest.TestCase):
    def set_names(self):
        names = set(re.findall(r"name = kehillah_din_((?:screen|recap)_[\w$]+)", code(EFFECTS)))
        return {n.replace("$I$", str(i)).replace("$WHEN$", w) for n in names for i in screens.RULINGS for w in ("now", "open")}

    def test_files_are_what_the_generator_writes(self):
        for path, build in screens.OUTPUTS.items():
            self.assertEqual(read(path), build(), path)

    def test_it_reads_only_what_is_set(self):
        text = screens.gui_text() + "".join(screens.texts().values()) + read("localization/english/kehillah_bet_din_convene_l_english.yml")
        self.assertEqual(set(re.findall(r"Var\( ?'kehillah_din_((?:screen|recap)_\w+)' ?\)", text)) - self.set_names(), set())

    def test_the_record_is_cleared_with_each_sitting(self):
        shared = code(EFFECTS)
        cleared = {n.replace("$I$", str(i)) for part in ("recap_forget_ruling", "recap_forget", "screen_open") for n in re.findall(r"remove_variable = kehillah_din_([\w$]+)", body(shared, f"kehillah_din_{part}_effect")) for i in screens.RULINGS}
        self.assertEqual(self.set_names() - cleared, set())
        self.assertIn("kehillah_din_recap_start_effect = yes", body(code(COURT_EFFECTS), "kehillah_court_open_session_effect"))

    def test_every_text_it_can_ask_for_exists(self):
        texts = screens.texts()
        for what, numbers in (("tier", range(4)), ("band", range(4)), ("grade", range(5)), ("docket", range(5)), ("role", range(1, 7)), ("a_strength", range(1, 6)), ("why_votes", range(1, 5)), ("peace", range(1, 4)), ("path", range(1, 5)), ("votes", range(1, 5)), ("strength", range(1, 6)), ("learned", range(4)), ("name", range(1, 5)), ("standing", range(12)), ("manner", range(9)), ("roman", range(1, 4)), ("story", range(80))):
            for n in numbers:
                if what != "story" or n % 10 < 4:
                    self.assertIn(f"kehillah_din_{what}_{n}", texts)
        self.assertEqual({int(k.rsplit("_", 1)[1]) for k in texts if re.match(r"kehillah_din_next_\d+$", k)}, {t * 10 + n for t in range(3) for n in range(1, 5)} | {30})
        for way in range(3):
            for a in range(4):
                for b in range(4):
                    self.assertIn(f"kehillah_din_moved_{way}_{a}{b}", texts)
        loc = set(re.findall(r"^ ([\w.]+):\d", "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("*.yml")), re.M))
        self.assertEqual(set(re.findall(r"\$([\w.]+)\$", "".join(texts.values()))) - loc, {"BULLET_WITH_TAB"})  # the game's own
        self.assertEqual({k for k in re.findall(r'(?:text|tooltip) = "(\w+)"', screens.gui_text())} - loc, set())

    def test_a_number_is_only_in_a_hover(self):
        """The panels show words: no text a widget prints outright reads a number."""
        texts = screens.texts()
        panels = "".join(screens.gui_text().split(f"type kehillah_din_{p}_panel = widget {{")[1].split("\n\ttype ")[0] for p in ("court", "recap"))
        for key in set(re.findall(r'\btext = "(\w+)"', panels)):
            self.assertNotRegex(texts[key], r"\|=?\+?0\]", key)
        for path, keys in (("bet_din_benches", ["kehillah_bet_din_benches.0003.desc.authority"]), ("bet_din_convene", ["kehillah_bet_din_close_summary", "kehillah_bet_din_close_waiting_moved", "kehillah_bet_din_close_standing_same"])):
            loc = read(f"localization/english/kehillah_{path}_l_english.yml")
            for key in keys:
                self.assertNotRegex(re.search(rf"^ {re.escape(key)}:0 (.*)$", loc, re.M)[1], r"\|[^\]]*0\]|\d ?%| of 100", key)

    def test_a_hover_says_what_it_came_to_first(self):
        """The first level has what it came to; Details opens what each part added."""
        texts, gui = screens.texts(), screens.gui_text()
        first = re.findall(r"type kehillah_din_(\w+)_tooltip = widget \{(.*?)\n\t\}", gui, re.S)
        self.assertEqual(len(first), 6)
        parts = r"recap_(?:authority|pesak|settled|xp|iyyun|legit|plain|mark_\w+)_[123]\b"
        for name, b in first:
            self.assertIn(f"tooltipwidget = {{ kehillah_din_{name}_details = {{}} }}", b)
            for key in re.findall(r'text = "kehillah_din_(recap\w+)"', b):
                self.assertNotRegex(key, parts, name)
        for name in ("authority", "waiting", "docket"):
            self.assertIn(f"#tooltip:kehillah_din_{name}_details ", texts[f"kehillah_din_{name}_tt"])
            self.assertRegex(texts[f"kehillah_din_{name}_details"], r"\|=?\+?0\]")

    def test_what_a_ruling_did_is_kept_as_it_is_given(self):
        record = body(code("common/scripted_effects/kehillah_bet_din_scripted_effects.txt"), "kehillah_bet_din_record_case_result_effect")
        self.assertLess(record.index("name = kdr_authority"), record.index("kehillah_bet_din_score_ruling_effect"))
        self.assertGreater(record.index("kehillah_din_recap_ruling_effect"), record.rindex("kehillah_bet_din_score_ruling_effect"))
        self.assertEqual(code("events/kehillah_din_flow_events.txt").count("kehillah_din_recap_flow_effect = yes"), 40)

    def test_the_dockets_bar_is_full_at_a_landmark(self):
        b = body(code("common/script_values/kehillah_din_screen_values.txt"), "kehillah_bet_din_docket_fill_value")
        self.assertIn("max = 8", b)
        self.assertIn("kehillah_bet_din_docket_fill_value", read("gui/activity_window_widgets/kehillah_bet_din_progress.gui"))


if __name__ == "__main__":
    unittest.main()
