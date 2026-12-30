"""The Bet Din argument flow (2026-12-30): its case data, its generated files and its rules.

docs/implementation/2026-12-30-bet-din-argument-flow.md. Nothing here runs the game: the numbers are worked out from
the values file by a small model of the script (Rules), which the tests hold against the script's own text."""
import copy
import re
import unittest

import kehillah_din_headings as headings
import kehillah_generate_din_flow as flow

ROOT = flow.ROOT
SHARED = "common/scripted_effects/kehillah_din_flow_effects.txt"
TRIGGERS = "common/scripted_triggers/kehillah_din_flow_triggers.txt"
VALUES = "common/script_values/kehillah_din_flow_values.txt"
DEBUG = "events/kehillah_din_flow_debug_events.txt"
DRAW = "common/scripted_effects/kehillah_bet_din_scripted_effects.txt"
SCRIPT = [flow.EVENTS, flow.EFFECTS, SHARED, TRIGGERS, VALUES, DEBUG]
COMMENT = re.compile(r"#.*")


def code(path):
    return COMMENT.sub("", flow.read(path))


def body(text, name):
    at = re.search(rf"^{re.escape(name)} = \{{", text, re.M).end()
    level, i = 1, at
    while level:
        level += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[at:i - 1]


class Rules:
    """The argument's and the close's chances, as kehillah_din_flow_measure_effect and _measure_close_effect add them."""
    N = {k: int(v) for k, v in re.findall(r"^kehillah_din_flow_(\w+) = (-?\d+)", code(VALUES), re.M)}

    @classmethod
    def argue(cls, learning, standing, depth=0, fits=False, personal=False, read=False):
        n = cls.N
        win = n["base_points"] + learning + (n["fit_points"] + depth * n["depth_points"] if fits else 0) + (n["personal_points"] if personal else 0)
        if not read and standing < n["standing_everyone"]:
            win += n["surprise_obscure_points"] if standing <= n["standing_least"] else n["surprise_known_points"]
        win = min(max(win, n["win_floor"]), n["win_ceiling"])
        share = n["waver_safe"] if read or standing >= n["standing_everyone"] else n["waver_known"] if standing > n["standing_least"] else n["waver_obscure"]
        waver = round((100 - win) * share / 100)
        return win, waver, 100 - win - waver


class CaseData(unittest.TestCase):
    def test_three_cases_and_no_others(self):
        self.assertEqual([c["n"] for c in flow.flow_cases()], [32, 61, 116])

    def test_colleagues_have_their_own_words_for_every_doubt(self):
        words = [d for c in flow.flow_cases() for a in c["answers"] for d in a["flow"]["doubts"].values()]
        self.assertEqual(len(words), 27)
        self.assertEqual(len(set(words)), 27)

    def test_a_missing_field_is_refused(self):
        c = copy.deepcopy(flow.flow_cases()[1])
        del c["answers"][0]["flow"]["tale"]
        with self.assertRaises(AssertionError):
            flow.check(c)

    def test_an_answer_may_have_no_distinction_and_no_aggrieved_party(self):
        c = copy.deepcopy(flow.flow_cases()[1])
        c["answers"][0]["flow"]["distinction"] = None
        c["answers"][0]["flow"]["party"] = None
        flow.check(c)
        self.assertTrue(any("no_distinction value = 1" in x for x in flow.facts(c["answers"][0])))
        self.assertTrue(any("no_party value = 1" in x for x in flow.facts(c["answers"][0])))
        texts = flow.case_texts(c)
        self.assertNotIn("61_1_distinguish", texts)
        built = "\n".join("\n".join(b(c)) for b in (flow.judgment, flow.doubt, flow.source, flow.argument, flow.close, flow.verdict))
        named = set(re.findall(r"kehillah_din_flow_(61_\d_\w+)", built))
        self.assertEqual(named - set(texts), set())
        self.assertIn("kehillah_din_flow_distinguish_none", built)

    def test_the_other_cases_do_not_know_the_flow(self):
        for path in (ROOT / "events").glob("kehillah_bet_din*.txt"):
            self.assertNotIn("din_flow", path.read_text(encoding="utf-8-sig"), path.name)


class Generated(unittest.TestCase):
    def test_files_are_what_the_generator_writes(self):
        for path, build in flow.OUTPUTS.items():
            self.assertEqual(flow.read(path), build(), path)

    def test_braces(self):
        for path in SCRIPT + [flow.CUSTOM]:
            text = re.sub(r'"[^"\n]*"', "", code(path))
            self.assertEqual(text.count("{"), text.count("}"), path)

    def test_six_screens_for_each_case(self):
        ids = re.findall(r"^kehillah_din_flow\.(\d+) = \{", code(flow.EVENTS), re.M)
        self.assertEqual(ids, [str(n * 10 + s) for n in (32, 61, 116) for s in range(1, 7)])
        self.assertEqual(set(re.findall(r"trigger_event = kehillah_din_flow\.(\d+)", code(flow.EVENTS) + code(flow.EFFECTS))), set(ids))

    def test_every_text_exists_and_is_used(self):
        texts = flow.loc_texts()
        loc = set(re.findall(r"^ ([\w.]+):\d", "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("*.yml")), re.M))
        use = re.compile(r"(?:custom_tooltip|\btext|\bdesc|\bname|\bflavor|\btitle|localization_key) = ([\w.$]+)")
        used = set()
        for path in SCRIPT + [flow.CUSTOM]:
            for key in use.findall(code(path)):
                if path != flow.EVENTS and not key.startswith("kehillah_din_flow_"):
                    continue
                if "$" in key or re.search(rf"(?:variable|_list|value_as) = \{{\s*name = {re.escape(key)}\b", code(path)):  # a variable's or a list's name
                    continue
                used.add(key)
        self.assertEqual({k for k in used if k not in loc and not k.startswith("kehillah_bet_din_")}, set())
        text = "\n".join(code(p) for p in SCRIPT + [flow.CUSTOM]) + "\n".join(texts.values())
        self.assertEqual([k for k in texts if not re.search(rf"\b{k}\b", text) and not k.endswith(("_title_tt", "_none"))], [])

    def test_every_heading_can_be_printed(self):
        written = headings.text()
        self.assertEqual(flow.read("common/effect_localization/kehillah_din_headings_generated_effect_localization.txt"), written.replace("\r\n", "\n"))
        for key in set(re.findall(r"custom_description_no_bullet = \{ text = (\w+)", code(flow.EVENTS))):
            self.assertIn(f"\n{key} = {{", written.replace("\r\n", "\n"))

    def test_a_greyed_button_says_why(self):
        triggers = code(TRIGGERS)
        for o in re.split(r"\n\toption = \{", code(flow.EVENTS))[1:]:
            if "show_as_unavailable" not in o:
                continue
            trigger = body("\n" + re.sub(r"^\t\t", "", o, flags=re.M), "trigger")
            called = re.findall(r"kehillah_din_flow_can_\w+_trigger", trigger)
            reasons = trigger + "".join(body(triggers, t) for t in called)
            self.assertIn("text = kehillah_din_flow_why_", reasons)


class Reach(unittest.TestCase):
    def everything(self):
        for folder in ("common", "events"):
            for p in (ROOT / folder).rglob("*.txt"):
                yield p.relative_to(ROOT).as_posix(), COMMENT.sub("", p.read_text(encoding="utf-8-sig", errors="replace"))

    def test_only_the_console_opens_the_flow(self):
        setters, drawers, firers = set(), set(), set()
        for path, text in self.everything():
            if re.search(r"name = kehillah_din_flow_on\b", text):
                setters.add(path)
            if "kehillah_din_flow_draw_effect = yes" in text:
                drawers.add(path)
            if re.search(r"kehillah_din_flow\.\d|kehillah_din_flow_debug\.\d", text):
                firers.add(path)
        self.assertEqual(setters, {DEBUG})
        self.assertEqual(drawers, {DRAW})
        self.assertEqual(firers, {flow.EVENTS, flow.EFFECTS, DEBUG})

    def test_the_draw_is_guarded_and_the_ordinary_one_kept(self):
        b = re.sub(r"\s+", " ", body(code(DRAW), "kehillah_bet_din_draw_fresh_case_effect"))
        self.assertTrue(b.strip().startswith("if = { limit = { kehillah_din_flow_on_trigger = yes } kehillah_din_flow_draw_effect = yes } else = { kehillah_bet_din_draw_case_effect = yes if ="))
        guard = body(code(TRIGGERS), "kehillah_din_flow_on_trigger")
        for part in ("has_global_variable = kehillah_din_flow_on", "is_ai = no", "judge2 ?= { is_ai = yes", "judge3 ?= { is_ai = yes"):
            self.assertIn(part, guard)


class Script(unittest.TestCase):
    def variables(self):
        """Every kehillah_din_flow_ variable set on the head, with the parameters of the shared effects filled in."""
        text = code(SHARED) + code(flow.EFFECTS) + code(flow.EVENTS)
        names = set(re.findall(r"set_variable = \{\s*name = kehillah_din_flow_([\w$]+)", text))
        fill = {"$SLOT$": list(flow.SLOTS), "$TECH$": ["none", *flow.TECHS], "$SEAT$": ["1", "2", "3"], "$SKILL$": ["learning", "diplomacy", "stewardship"]}
        for p, values in fill.items():
            names = {n.replace(p, v) for n in names for v in (values if p in n else [""])}
        self.assertFalse([n for n in names if "$" in n])
        return {n for n in names if not n.startswith("settled_")}  # those are the community's

    def test_every_variable_is_cleared_with_the_case(self):
        b = body(code(SHARED), "kehillah_din_flow_clear_effect")
        shelf = body(code(SHARED), "kehillah_din_flow_empty_shelf_effect")
        cleared = set(re.findall(r"remove_variable = kehillah_din_flow_(\w+)", b))
        cleared |= {x.replace("$SLOT$", s) for x in re.findall(r"remove_variable = kehillah_din_flow_([\w$]+)", shelf) for s in flow.SLOTS}
        made = {n for n in self.variables() if n not in ("none_fit", "none_study", "none_capped")}
        self.assertEqual(made - cleared, set())

    def test_nothing_is_read_that_is_never_set(self):
        text = "".join(code(p) for p in SCRIPT)
        read = set(re.findall(r"(?<!local_)var:kehillah_din_flow_(\w+)(?![\w$])", text)) | set(re.findall(r"has_variable = kehillah_din_flow_(\w+)(?![\w$])", text))
        read |= {k for v in flow.loc_texts().values() for k in re.findall(r"Var\('kehillah_din_flow_(\w+)'\)", v)}
        self.assertEqual({r for r in read if not r.startswith("settled_") and not r.endswith("_")} 
                         - self.variables() - {"no_distinction", "no_party"}, set())  # none of the three cases lacks either

    def test_the_argument_is_rolled_once_and_only_when_the_reply_opens(self):
        shared = code(SHARED)
        self.assertIn("NOT = { has_variable = kehillah_din_flow_status }", body(shared, "kehillah_din_flow_roll_effect"))
        self.assertEqual(shared.count("random_list = {"), 1)
        events = code(flow.EVENTS)
        self.assertEqual(events.count("kehillah_din_flow_roll_effect = yes"), 3)
        self.assertNotIn("random", events)

    def test_every_book_the_court_can_cite_is_on_the_shelf(self):
        w = flow.works()
        self.assertEqual(len(w), 46)
        effects = code(flow.EFFECTS)
        for slot in flow.SLOTS:
            b = body(effects, f"kehillah_din_flow_shelf_{slot}_effect")
            self.assertEqual(b.count("kehillah_din_flow_weigh_effect"), 47)
            for name in w:
                self.assertIn(f"BOOK = flag:{name} ", b)
        self.assertEqual(w["work_halakhot_gedolot"]["readings"], ["pesak"])
        self.assertIn("iyyun", w["work_bavli_nezikin"]["readings"])

    def test_outcomes_are_todays_with_the_grudge_apart(self):
        for c in flow.flow_cases():
            for k, a in enumerate(c["answers"], 1):
                lines = "\n".join(flow.answer_outcome(c, k))
                for line in a["gain"] + a["cost"]:
                    self.assertEqual(lines.count(line), 1, (c["n"], k, line))


class Numbers(unittest.TestCase):
    LEARNING = 13  # Learning 31 gives 26 points, and half count (kehillah_din_flow_learning_points_value)

    def test_the_chances_add_up_to_a_hundred(self):
        for learning in range(0, 16):
            for standing in range(4, 11):
                for depth in range(0, 6):
                    for fits in (False, True):
                        for read in (False, True):
                            c = Rules.argue(learning, standing, depth, fits, read=read)
                            self.assertEqual(sum(c), 100)
                            self.assertTrue(all(x >= 0 for x in c), c)

    def test_a_technique_that_fits_wins_far_more_surely(self):
        self.assertEqual(Rules.argue(self.LEARNING, 8, 5, True), (78, 15, 7))
        self.assertEqual(Rules.argue(self.LEARNING, 8, 5, False), (23, 54, 23))

    def test_an_obscure_book_wins_more_often_and_fails_worse(self):
        known, obscure = Rules.argue(self.LEARNING, 8), Rules.argue(self.LEARNING, 4)
        self.assertGreater(obscure[0], known[0])
        self.assertGreater(obscure[2], known[2])
        self.assertLess(obscure[1], known[1])
        # Not to a colleague who has read it.
        self.assertEqual(Rules.argue(self.LEARNING, 4, read=True), known)

    def test_the_stakes_follow_the_standing(self):
        n = Rules.N
        self.assertGreater(n["obscure_gain_prestige"], n["known_gain_prestige"])
        self.assertLess(n["obscure_loss_prestige"], n["known_loss_prestige"])
        self.assertGreater(n["obscure_gain_reception"], n["known_gain_reception"])
        self.assertLess(n["obscure_loss_reception"], n["known_loss_reception"])
        self.assertGreater(n["relief_rule"], 0)
        self.assertLess(n["relief_distinguish"], 0)


if __name__ == "__main__":
    unittest.main()
