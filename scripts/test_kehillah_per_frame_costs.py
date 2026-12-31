"""2026-12-30: heavy numbers are worked out once, not every frame
(docs/implementation/2026-12-30-per-frame-costs.md)."""
import re
import unittest
from pathlib import Path

import kehillah_economy_figures as figures
import kehillah_study_shelf as shelf

ROOT = Path(__file__).resolve().parent.parent


def read(rel):
    return re.sub(r"#.*", "", raw(rel))


def raw(rel):
    return (ROOT / rel).read_text(encoding="utf-8-sig")


def body(text, name):
    start = text.index("{", re.search(rf"^{re.escape(name)} = \{{", text, re.M).start())
    depth = 0
    for i in range(start, len(text)):
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        if not depth:
            return text[start:i + 1]
    raise AssertionError(name)


def loc(rel):
    return dict(re.findall(r'^ (\w+):\d* "(.*)"\s*$', raw(rel), re.M))


class Danger(unittest.TestCase):
    values = read("common/script_values/kehillah_danger_values.txt")
    views = read("common/script_values/kehillah_safety_view_values.txt")

    def test_the_year_asks_for_the_quarter_once(self):
        year = body(self.values, "kehillah_incident_quiet_year_value")
        self.assertEqual(year.count("kehillah_incident_quiet_quarter_value"), 1)
        self.assertEqual(year.count("multiply = scope:kehillah_quiet_quarter"), 3)

    def test_the_band_asks_for_the_year_once(self):
        band = body(self.views, "kehillah_safety_band_index_value")
        self.assertEqual(len(re.findall(r"\bkehillah_incident_\w*yearly\w*", band)), 1)

    def test_each_term_is_worked_out_once_and_keeps_its_row(self):
        cats = "".join(body(self.views, name) for name in re.findall(r"^(kehillah_safety_cat_\w+) = \{", self.views, re.M))
        for text in (body(self.values, "kehillah_danger_value"), cats):
            terms = re.findall(r"name = kehillah_danger_term value = (\w+)", text)
            self.assertGreater(len(terms), 30)
            self.assertEqual(len(terms), len(re.findall(r"add = \{ value = scope:kehillah_danger_term desc = \w+", text)))
            for term in terms:
                self.assertEqual(len(re.findall(rf"\b{term}\b", text)), terms.count(term), term)


class Shelf(unittest.TestCase):
    gui = read("gui/decision_view_widgets/kehillah_decision_widget_study_library.gui")

    def test_rows_read_the_kept_chance(self):
        rows = [line for line in self.gui.splitlines() if re.search(r"\btext = ", line)]
        self.assertTrue(any("kehillah_study_shelf_chance_" in line for line in rows))
        self.assertFalse(any("kehillah_lib_mastery_chance" in line for line in rows))
        # Asked on hover only.
        for line in self.gui.splitlines():
            if "kehillah_lib_mastery_chance" in line:
                self.assertIn("GetScriptValueBreakdown", line)

    def test_every_input_compared_is_also_kept(self):
        name = r"INPUT = (kehillah_\w+)"
        compared = re.findall(name, read("common/scripted_triggers/kehillah_study_shelf_triggers.txt"))
        kept = re.findall(name, read("common/scripted_effects/kehillah_study_shelf_effects.txt"))
        self.assertEqual(sorted(compared), sorted(kept))
        for needed in ("kehillah_study_method", "kehillah_study_teacher_agent"):
            self.assertIn(needed, kept)

    def test_kept_on_picking_a_library_and_generated_file_is_current(self):
        guis = read("common/scripted_guis/kehillah_study_pick_gui.txt")
        self.assertIn("kehillah_study_shelf_keep_effect = yes", body(guis, "kehillah_study_pick_library"))
        text = raw(shelf.OUT)
        self.assertEqual(text, shelf.effect())
        for work in shelf.works():
            self.assertIn(f"kehillah_study_shelf_chance_{work} value = kehillah_lib_mastery_chance_{work} ", text)


class EconomyFigures(unittest.TestCase):
    def test_generated_effect_is_current_and_keeps_every_figure(self):
        text = raw(figures.OUT)
        self.assertEqual(text, figures.effect())
        for value in figures.FIGURES:
            self.assertIn(f"{figures.variable(value)} value = scope:kh_figures_leader.{value} ", text)

    def test_what_the_windows_show_is_a_variable(self):
        heavy = re.compile(r"ScriptValue\('(?:%s)'\)" % "|".join(figures.FIGURES))
        texts = {}
        for name in ("employment", "budget_panel", "newcomers_ui"):
            texts.update(loc(f"localization/english/kehillah_{name}_l_english.yml"))
        shown = set()
        for name in ("employment", "budget", "newcomers"):
            gui = read(f"gui/kehillah_{name}.gui")
            shown |= set(re.findall(r'\btext = "(\w+)"', gui))
            for line in gui.splitlines():
                if heavy.search(line):
                    self.assertIn("tooltip", line)
        # The breakdown's own footer is part of a tooltip.
        shown.discard("kehillah_newcomers_chance_total")
        for key in shown & texts.keys():
            self.assertIsNone(heavy.search(texts[key]), key)
        for key in ("kehillah_wp_net", "kehillah_wp_market_money", "kehillah_budget_window_cost", "kehillah_budget_affluence_usual_cost"):
            self.assertIn("_kept').GetValue", texts[key])
        kept = set(re.findall(r"Var\('(\w+_kept)'\)", "".join(texts.values())))
        self.assertLessEqual(kept, {figures.variable(v) for v in figures.FIGURES})
        self.assertNotIn("kehillah_newcomers_fill_chance_value", body(
            read("common/customizable_localization/kehillah_newcomers_custom_loc.txt"), "KehillahNewcomersPace"))

    def test_both_windows_carry_the_keeper(self):
        for name in ("employment", "budget"):
            self.assertIn("kehillah_economy_figures_keeper = {", read(f"gui/kehillah_{name}.gui"))

    def test_changes_forget_the_figures(self):
        forget = "kehillah_economy_figures_forget_effect = yes"
        for path, effect in (("employment", "kehillah_employment_refresh_effect"), ("budget", "kehillah_budget_set_effect"),
                             ("newcomers", "kehillah_newcomers_set_policy_effect")):
            self.assertIn(forget, body(read(f"common/scripted_effects/kehillah_{path}_effects.txt"), effect))
        self.assertIn(forget, body(read("common/on_action/kehillah_on_actions.txt"), "kehillah_on_domicile_building_completed"))


class TalmudBurned(unittest.TestCase):
    effects = read("common/scripted_effects/kehillah_incident_scene_effects.txt")

    def test_what_an_option_runs_is_light_and_says_what_happens(self):
        burned = body(self.effects, "kehillah_talmud_burned_effect")
        self.assertNotIn("kehillah_library_lose_work_effect", burned)
        self.assertNotIn("kehillah_lib_refresh_cache_effect", burned)
        self.assertIn("custom_tooltip = kehillah_incident_talmud_burned_tt", burned)
        self.assertIn("trigger_event = kehillah_incident.0091", burned)

    def test_the_books_go_in_a_hidden_event_with_one_count(self):
        library = body(self.effects, "kehillah_talmud_library_burned_effect")
        works = re.findall(r"WORK = (\w+)", library)
        self.assertEqual(len(set(works)), 10)
        self.assertEqual(library.count("kehillah_lib_refresh_cache_effect"), 1)
        self.assertGreater(library.index("kehillah_lib_refresh_cache_effect"), library.rindex("WORK ="))
        self.assertNotIn("refresh_cache", body(self.effects, "kehillah_library_lose_work_effect"))
        events = read("events/kehillah_incident_events.txt")
        event = body(events, "kehillah_incident.0091")
        self.assertIn("hidden = yes", event)
        self.assertEqual(events.count("kehillah_talmud_library_burned_effect"), 1)
        self.assertIn("kehillah_talmud_library_burned_effect = yes", event)


if __name__ == "__main__":
    unittest.main()
