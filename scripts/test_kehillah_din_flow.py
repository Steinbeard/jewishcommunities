"""The Bet Din case flow (2026-12-30): its case data, its generated files and its rules.

docs/implementation/2026-12-30-bet-din-argument-flow.md, and 2026-12-31-bet-din-case-flow-default.md. Nothing here runs the game: the numbers are worked out from
the values file by a small model of the script (Rules), which the tests hold against the script's own text."""
import copy
import re
import unittest

import kehillah_din_flow_argued as argued
import kehillah_generate_din_flow as flow

ROOT = flow.ROOT
SHARED = "common/scripted_effects/kehillah_din_flow_effects.txt"
TRIGGERS = "common/scripted_triggers/kehillah_din_flow_triggers.txt"
VALUES = "common/script_values/kehillah_din_flow_values.txt"
DEBUG = "events/kehillah_din_flow_debug_events.txt"
SITTING = "common/activities/activity_types/kehillah_bet_din_conference.txt"
SCRIPT = [flow.EVENTS, flow.EFFECTS, flow.GUIS, flow.VALUES, SHARED, TRIGGERS, VALUES, DEBUG]
PICKER = "gui/kehillah_din_flow_picker.gui"
WINDOW = f"gui/event_windows/{flow.WINDOW}.gui"
PANEL = "gui/kehillah_din_flow_bench_panel.gui"
FRAME = "gui/kehillah_din_event_frame.gui"
GUI = [PICKER, WINDOW, PANEL, FRAME]
COURT = "common/script_values/kehillah_court_values.txt"
# The forty cases that the ordinary draw still has.
CASES = [2, 4, 5, 7, 11, 13, 14, 15, 16, 18, 21, 23, 27, 28, 29, 31, 32, 33, 37, 44, 47, 61, 66, 67, 68, 69, 72, 74, 75, 76, 79, 80,
         100, 105, 106, 109, 114, 115, 116, 117]
COMMENT = re.compile(r"#.*")
# What a colleague says who was not won over: his own line, and two more by temperament.
TEMPERED = [f"{x}{kind}" for x in ("held", "soured") for kind in ("", "_hot", "_soft")]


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
    """The bench's chances and the ruling's strength, as kehillah_din_flow_measure_bench_effect and _strength_effect count them."""
    N = {k: float(v) for k, v in re.findall(r"^kehillah_din_flow_(\w+) = (-?[\d.]+)", code(VALUES), re.M)}

    @classmethod
    def press(cls, learning, standing=None, grades=0, personal=False, read=False, broad=False):
        """won, held, soured. standing None: no book."""
        n = cls.N
        source, share = 0, n["soured_between"]
        if standing is not None:
            if read or standing >= n["standing_everyone"]:
                source, share = n["source_known_points"], n["soured_known"]
            elif standing > n["standing_least"]:
                source = n["source_between_points"]
            else:
                source, share = n["source_obscure_points"], n["soured_obscure"]
        win = n["base_points"] + learning + source + grades * n["depth_points_broad" if broad else "depth_points"] + (n["personal_points"] if personal else 0)
        win = min(max(win, n["win_floor"]), n["win_ceiling"])
        soured = round((100 - win) * share / 100)
        return win, 100 - win - soured, soured

    @staticmethod
    def step(votes, mine, known=False, soured=False):
        return min(max({3: 4, 2: 3, 1: 1}[votes] + (known if mine else -1) - soured, 1), 5)

    @classmethod
    def score(cls, step, case):
        """What a ruling adds to the docket: its strength, moved by one for the case that carried it."""
        n = cls.N
        case = n["score_compelling"] if case >= n["band_compelling"] else n["score_weak"] if case < n["band_fair"] else 0
        return min(max(step - 2 + case, -1), 3)


class CaseData(unittest.TestCase):
    def test_an_answer_fits_its_button(self):
        # About 70 letters fit on the button; past that the game shrinks the text and then cuts it off (Daniel, 2026-12-31).
        for c in flow.flow_cases():
            for a in c["answers"]:
                shown = re.sub(r"\[[^\]]*Get(?:SheHe|HerHis|HerHim)[^\]]*\]", "his", a["line"])
                self.assertLessEqual(len(re.sub(r"\[[^\]]*\]", "Yitzhak", shown)), 70, f"{c['n']}: {a['line']}")

    def test_every_case_of_the_draw_and_no_others(self):
        self.assertEqual([c["n"] for c in flow.flow_cases()], CASES)
        draw = body(code(flow.EFFECTS), "kehillah_din_flow_draw_list_effect")
        self.assertEqual([int(n) for n in re.findall(r"trigger_event = kehillah_din_flow\.(\d+)4\b", draw)], CASES)
        self.assertEqual(len(re.findall(r"^\t\t10 = \{", draw, re.M)), len(CASES))
        self.assertEqual(len(set(re.findall(r"flag:(\w+)|FLAG = (\w+)", draw))), len(CASES))

    def test_nobody_says_the_same_thing_twice(self):
        words = []
        for c in flow.flow_cases():
            for a in c["answers"]:
                f = a["flow"]
                words += f["agrees"] + f["objects"] + [f[x] for x in ("won", "outcome", "would", "ruled", *TEMPERED)]
                words += [f["party"][x] for x in ("accept", "peace", "more", "grief")] + [f["arrange"][x] for x in ("yes", "no", "label")]
        self.assertEqual(len(words), len(CASES) * 3 * 21)
        self.assertEqual(len(set(words)), len(words))

    def test_no_one_in_the_case_speaks_of_the_rules(self):
        for c in flow.flow_cases():
            for a in c["answers"]:
                f = a["flow"]
                said = f["agrees"] + f["objects"] + [f[x] for x in ("won", "outcome", "would", "ruled", *TEMPERED)] + [f["party"][x] for x in ("accept", "peace", "more", "grief")] + [f["arrange"][x] for x in ("yes", "no")]
                for line in said:
                    self.assertIsNone(re.search(r"\b(Pesak|Iyyun|Aggadah|authority|depth|pressure|chance)\b", line, re.I), line)

    def test_the_dispute_is_told_again_and_named(self):
        for c in flow.flow_cases():
            self.assertTrue(12 <= len(c["recall"].split()) <= 50, c["n"])
            self.assertTrue(c["recall"].endswith((".", "”")), c["n"])
            self.assertNotIn("case", c["matter"].split())
            for a in c["answers"]:
                # Both are the middle of a sentence.
                for x in ("would", "ruled"):
                    self.assertFalse(a["flow"][x].endswith("."), (c["n"], x))

    def test_an_answer_to_an_argument_never_judges_the_judge(self):
        """The pools of kehillah_din_flow_argued.py: every kind of argument, every temperament, nobody's line twice."""
        self.assertEqual(set(argued.HOW), {(k, s) for k in argued.ARGUED for s in argued.STATUS.values()})
        self.assertEqual(set(argued.OPEN), {(k, t) for k in argued.ARGUED for t in argued.TEMPERS.values()})
        lines = [x for pool in (argued.HOW, argued.OPEN) for v in pool.values() for x in v]
        self.assertEqual(len(set(lines)), len(lines))
        for (what, _), pool in argued.HOW.items():
            for line in pool:
                self.assertEqual("BOOK" in line, what != 0, line)
        for pool in argued.OPEN.values():
            for line in pool:
                self.assertIsNone(re.search(r"\b(you are|you were|you like|you enjoy|proud|vain)\b", line, re.I), line)

    def test_a_missing_field_is_refused(self):
        for field in flow.FIELDS:
            c = copy.deepcopy(flow.flow_cases()[1])
            del c["answers"][0]["flow"][field]
            with self.assertRaises(AssertionError):
                flow.check(c)


class Generated(unittest.TestCase):
    def test_files_are_what_the_generator_writes(self):
        for path, build in flow.OUTPUTS.items():
            self.assertEqual(flow.read(path), build(), path)

    def test_braces(self):
        for path in SCRIPT + GUI + [flow.CUSTOM]:
            text = re.sub(r'"[^"\n]*"', "", code(path))
            self.assertEqual(text.count("{"), text.count("}"), path)

    def test_a_hearing_and_three_screens_for_each_case(self):
        ids = re.findall(r"^kehillah_din_flow\.(\d+) = \{", code(flow.EVENTS), re.M)
        self.assertEqual(ids, [str(n * 10 + s) for n in CASES for s in range(1, 5)])
        self.assertEqual(set(re.findall(r"trigger_event = kehillah_din_flow\.(\d+)", code(flow.EVENTS) + code(flow.EFFECTS))) | set(re.findall(r"id = kehillah_din_flow\.(\d+)", code(flow.EVENTS))), set(ids))

    def test_every_text_exists_and_is_used(self):
        texts = flow.loc_texts()
        loc = set(re.findall(r"^ ([\w.]+):\d", "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "localization/english").glob("*.yml")), re.M))
        use = re.compile(r"(?:custom_tooltip|\btext|\bdesc|\bname|\bflavor|\btitle|localization_key) = ([\w.$]+)")
        used = set()
        for path in SCRIPT + [flow.CUSTOM]:
            script = code(path)
            names = set(re.findall(r"(?:variable|_list|value_as) = \{\s*name = (\w+)", script))
            for key in set(use.findall(script)):
                if path != flow.EVENTS and not key.startswith("kehillah_din_flow_"):
                    continue
                if "$" in key or key in names:  # a variable's or a list's name
                    continue
                used.add(key)
        self.assertEqual({k for k in used if k not in loc and not k.startswith("kehillah_bet_din_")}, set())
        text = "\n".join(code(p) for p in SCRIPT + [flow.CUSTOM]) + "\n".join(flow.read(p) for p in GUI) + "\n".join(texts.values())
        text += flow.read("localization/english/kehillah_din_screens_l_english.yml")  # the rows under Details
        words = set(re.findall(r"\w+", text))
        # A group's gain or loss: the outcome gives the group's name (kehillah_din_gain_group_effect).
        self.assertEqual([k for k in texts if k not in words and re.sub(r"kehillah_din_group_(\w+)_(?:gain|cost)_tt", r"\1", k) not in words and re.sub(r"_[123]_", "_$GRADE$_", k) not in text and not k.endswith("_title_tt") and not re.search(r"_strength_\d$|_(?:depths|reads|acts|study|casework|move|style|style_why|band|band_lower|quality|capped|rests|bench|mark|panel_votes|how|how_word|how_note|gives_\w+|row|chance|ruling_moves|docket_moves)_-?\d+$|_(?:topics|topic|mark|marked|first|cover|says|answer|tip|arrange_tip|arrange_price|arrange_answer|tip_\w+)(?:_\d+)+$|_side_\d+_\d$|_d_(?:aggadah|arrange_\w+|price|price_v)(?:_\d+)+$|_modifier(_desc)?$", k)], [])

    def test_the_hearing_asks_every_player_before_it_rules(self):
        """Root is the head. A colleague who is a player answers first, then the head, or the bench without one."""
        for ev in re.split(r"^(?=kehillah_din_flow\.\d)", code(flow.EVENTS), flags=re.M)[1:]:
            at = re.match(r"kehillah_din_flow\.(\d+)4 =", ev)
            if not at:
                continue
            n = at[1]
            steps = [f"SEAT = 2 }} }} involved_activity.var:kehillah_bet_din_judge2 = {{ trigger_event = kehillah_din_flow.{n}1 }}",
                     f"SEAT = 3 }} }} involved_activity.var:kehillah_bet_din_judge3 = {{ trigger_event = kehillah_din_flow.{n}1 }}",
                     f"is_ai = no }} trigger_event = kehillah_din_flow.{n}1", f"scope:kbd_flow_centre = {{ trigger_event = kehillah_din_flow.{n}3 }}",
                     f"kehillah_din_flow_case{n}_quiet_effect = yes"]
            self.assertEqual(sorted(ev.index(x) for x in steps), [ev.index(x) for x in steps], n)
            self.assertIn("hidden = yes", ev)
            self.assertNotIn("window", ev)

    def test_the_first_level_of_a_hover_has_the_chance_and_the_price_only(self):
        """What feeds a chance is under Details. No likelihood is told in a word: the percentage stands there."""
        texts = flow.loc_texts()
        self.assertNotRegex("\n".join(texts.values()), r"(?i)\b(?:un)?likely\b")
        seen, todo = set(), [k for k in texts if re.match(r"kehillah_din_flow_(?:face_all|judge_about|panel_docket_tt|tip_|arrange_tip_|arrange_price_)", k)]
        while todo:
            k = todo.pop()
            if k in seen or k not in texts:
                continue
            seen.add(k)
            self.assertNotRegex(texts[k], r"_flow_(?:my_case|his_case|even_points|arrange_base_points|score_ruling|score_case)'", k)
            todo += re.findall(r"\$(kehillah_din_flow_\w+)\$", texts[k])
        for k in ("answer_2_1", *(f"tip_press_{p}" for p in range(3))):
            self.assertIn("kehillah_din_flow_win'", texts[f"kehillah_din_flow_{k}"])
        for n, k in ((c["n"], k) for c in flow.cases_gen.load_cases() if c["n"] in {int(m) for t in texts for m in re.findall(r"^kehillah_din_flow_arrange_tip_(\d+)_", t)} for k in (1, 2, 3)):
            self.assertRegex(texts[f"kehillah_din_flow_arrange_tip_{n}_{k}"], r"_arrange_\w+'\)\.GetValue\|0\]%")
            self.assertRegex(texts[f"kehillah_din_flow_arrange_price_{n}_{k}"], r"costs \[")

    def test_a_greyed_button_says_why(self):
        for o in re.split(r"\n\toption = \{", code(flow.EVENTS))[1:]:
            if "show_as_unavailable" not in o:
                continue
            trigger = body("\n" + re.sub(r"^\t\t", "", o, flags=re.M), "trigger")
            self.assertRegex(trigger, r"text = kehillah_din_(?:flow_why_|ordinance_cannot_pay_tt)")

    def test_never_more_than_four_buttons(self):
        """The game hides a button beyond four. On the bench, one of the three arrangements belongs to his answer."""
        for ev in re.split(r"^kehillah_din_flow\.", code(flow.EVENTS), flags=re.M)[1:]:
            options = ev.count("\n\toption = {")
            own = re.findall(r"trigger_if = \{ limit = \{ var:kehillah_din_flow_pos \?= (\d)", ev)
            self.assertIn(own, ([], ["1", "2", "3"]))
            self.assertLessEqual(options - (2 if own else 0), 4, ev[:4])

    def test_headings_name_no_one_by_a_saved_scope(self):
        """A heading cannot resolve kbd_judge2 and its like: 44,000 errors in the last play-test."""
        texts = flow.loc_texts()
        for key in set(re.findall(r"custom_description_no_bullet = \{ text = (kehillah_din_flow_\w+)", code(flow.EVENTS))):
            self.assertNotIn("kbd_", texts[key], key)


class Reach(unittest.TestCase):
    def everything(self):
        for folder in ("common", "events"):
            for p in (ROOT / folder).rglob("*.txt"):
                yield p.relative_to(ROOT).as_posix(), COMMENT.sub("", p.read_text(encoding="utf-8-sig", errors="replace"))

    def test_every_sitting_draws_from_the_flow(self):
        drawers, firers = set(), set()
        for path, text in self.everything():
            if "kehillah_din_flow_draw_effect = yes" in text:
                drawers.add(path)
            if re.search(r"kehillah_din_flow\.\d", text):
                firers.add(path)
        self.assertEqual(drawers, {SITTING, flow.BENCHES})
        self.assertEqual(firers, {flow.EVENTS, flow.EFFECTS})

    def test_no_switch_is_left(self):
        """Until 2026-12-31 a global variable, set from the console, turned the flow on and lifted the charter's limit."""
        clean_up = body(code(SHARED), "kehillah_din_flow_old_save_effect")
        self.assertEqual(clean_up.count("kehillah_din_flow_on\n") + clean_up.count("kehillah_din_flow_on }"), 2)
        for path, text in self.everything():
            self.assertNotRegex(text.replace(clean_up, ""), r"\bkehillah_din_flow_on(?:_trigger)?\b", path)
        self.assertNotIn("global_variable", body(code(COURT), "kehillah_court_authority_cap_value"))

    def test_the_wait_between_sittings_is_lifted_by_the_cheat_only(self):
        lifts = {path for path, text in self.everything() if re.search(r"remove_variable = kehillah_bet_din_sat_recently", text)}
        self.assertEqual(lifts, {DEBUG})


class Removed(unittest.TestCase):
    """What went with the old screens on 2026-12-31: kehillah_din_removed_names.txt, one name a line (events, effects, triggers,
    values, custom localization and text keys). None of them may be named again without being written again."""
    NAME = re.compile(r"\w+(?:\.\w+)*")

    def test_nothing_removed_is_still_named(self):
        gone = set((ROOT / "scripts/kehillah_din_removed_names.txt").read_text(encoding="utf-8").split())
        self.assertGreater(len(gone), 4500)
        for folder in ("common", "events", "gui", "localization", "history"):
            for p in (ROOT / folder).rglob("*"):
                if p.suffix in (".txt", ".gui", ".yml"):
                    text = re.sub(r"(?m)#[^!\n\"]*$|^\s*#.*$", "", p.read_text(encoding="utf-8-sig", errors="replace"))
                    self.assertEqual(gone & set(self.NAME.findall(text)), set(), p.name)

    def test_what_was_ruled_is_read_where_it_is_kept(self):
        """Each case had a variable of its own for its ruling. The town's rule and the closing read kehillah_din_panel_winner now."""
        for path, text in Reach.everything(self):
            self.assertNotRegex(text, r"kehillah_bet_din_case\S*_direction", path)
        self.assertIn("var:kehillah_din_panel_winner ?= $POSITION$", code("common/scripted_triggers/kehillah_din_ordinance_triggers.txt"))

    def test_every_call_of_the_courts_has_what_it_calls(self):
        """Effects, triggers and events of the court that are called by name are defined somewhere."""
        script = [text for path, text in Reach.everything(self) if path.endswith(".txt")]
        defined = {n for t in script for n in re.findall(r"^([\w.]+) = ", t, re.M)}
        for t in script:
            calls = set(re.findall(r"\b(kehillah_(?:bet_din|din|court)_\w+_(?:effect|trigger)) = (?:yes|no|\{)", t))
            calls |= set(re.findall(r"(?:trigger_event = |\bid = )(kehillah_(?:bet_din|din|court|sheelah)\w*\.\d+)", t))
            self.assertEqual(calls - defined, set())


class Script(unittest.TestCase):
    def variables(self):
        """Every kehillah_din_flow_ variable set on the head, with the parameters of the shared effects filled in."""
        text = code(SHARED) + code(flow.EFFECTS) + code(flow.EVENTS)
        names = set(re.findall(r"set_variable = \{\s*name = kehillah_din_flow_([\w$]+)", text))
        fill = {"$SEAT$": ["1", "2", "3"], "$ANSWER$": ["1", "2", "3"], "$READING$": list(flow.READINGS), "$CELL$": ["1", "2", "3"], "$PLACE$": ["2", "3"], "$SKILL$": ["diplomacy", "stewardship"]}
        for p, values in fill.items():
            names = {n.replace(p, v) for n in names for v in (values if p in n else [""])}
        self.assertFalse([n for n in names if "$" in n])
        # What is worked out on a colleague is cleared on him.
        return names - self.theirs() - self.sittings()

    def sittings(self):
        """What a hearing keeps on the sitting itself."""
        return set(re.findall(r"remove_variable = kehillah_din_flow_(\w+)", body(code(SHARED), "kehillah_din_flow_close_effect"))) | {"asked_1", "studied_1", "studied_2", "studied_3"}
        # asked_1 is never set (the head is seat 1); studied_ goes again as the colleague has leaned.

    def theirs(self):
        text = code(SHARED)
        cleared = set(re.findall(r"remove_variable = kehillah_din_flow_(\w+)", body(text, "kehillah_din_flow_colleague_clear_effect")))
        for part in ("kehillah_din_flow_colleague_open_effect", "kehillah_din_flow_colleague_book_effect"):
            self.assertEqual(set(re.findall(r"set_variable = \{ ?\s*name = kehillah_din_flow_(\w+)", body(text, part))) - cleared, set())
        return {n for n in cleared if n in ("best", "seat") or n.startswith("try")}

    def test_every_variable_is_cleared_with_the_case(self):
        b = body(code(SHARED), "kehillah_din_flow_clear_effect")
        self.assertIn("kehillah_din_flow_forget_rows_effect = yes", b)
        b += body(code(flow.EFFECTS), "kehillah_din_flow_forget_rows_effect")
        cleared = set(re.findall(r"remove_variable = kehillah_din_flow_(\w+)", b))
        self.assertEqual(self.variables() ^ cleared, set())

    def test_nothing_is_read_that_is_never_set(self):
        text = "".join(code(p) for p in SCRIPT)
        read = set(re.findall(r"(?<!local_)var:kehillah_din_flow_(\w+)(?![\w$])", text)) | set(re.findall(r"has_variable = kehillah_din_flow_(\w+)(?![\w$])", text))
        read |= {k for v in flow.loc_texts().values() for k in re.findall(r"Var\('kehillah_din_flow_(\w+)'\)", v)}
        self.assertEqual({r for r in read if not r.endswith("_")} - self.variables() - self.theirs() - self.sittings(), set())

    def test_the_bench_is_rolled_once_and_only_when_the_verdict_opens(self):
        shared = code(SHARED)
        self.assertIn("NOT = { has_variable = kehillah_din_flow_status }", body(shared, "kehillah_din_flow_roll_effect"))
        self.assertEqual(shared.count("random_list = {"), 1)
        events = code(flow.EVENTS)
        self.assertEqual(len(re.findall(r"kehillah_din_flow_case\d+_roll_effect = yes", events)), len(CASES))
        # A first screen may roll what is true in the case; nothing after it rolls.
        for id, rest in re.findall(r"^kehillah_din_flow\.(\d+) = \{(.*?)^\}", events, re.M | re.S):
            if not id.endswith("1"):
                self.assertNotIn("random", rest, id)

    def test_the_lists_are_cleared_with_the_case(self):
        lists = {n.replace("$ANSWER$", k) for n in re.findall(r"add_to_variable_list = \{ name = kehillah_din_flow_([\w$]+)", code(SHARED)) if "debug" not in n for k in "123"}
        self.assertEqual(lists, {"shelf", "on_1", "on_2", "on_3", "side_1", "side_2", "side_3", "side_none"})
        sides = {n for n in lists if n.startswith("side_")}
        for name, cleared in (("clear", lists), ("shelf_start", lists - sides), ("sides", sides)):
            name = f"kehillah_din_flow_{name}_effect"
            self.assertEqual(set(re.findall(r"clear_variable_list = kehillah_din_flow_(\w+)", body(code(SHARED), name))), cleared, name)

    def test_every_book_the_court_can_cite_is_offered(self):
        w = flow.works()
        self.assertEqual(len(w), 46)
        b = body(code(flow.EFFECTS), "kehillah_din_flow_shelf_effect")
        self.assertEqual(b.count("kehillah_din_flow_offer_effect"), 47)
        guis, values = code(flow.GUIS), code(flow.VALUES)
        for name in w:
            self.assertIn(f"BOOK = flag:{name} }}", b)
        for name in list(w) + ["-"]:
            self.assertEqual(guis.count(f"kehillah_din_flow_pick_{name} = {{"), 1)
            for row in ("bears", "depths", "cited"):
                self.assertEqual(values.count(f"kehillah_din_flow_{row}_{name} = {{"), 1)
        self.assertEqual(list(w["work_halakhot_gedolot"]), ["pesak"])
        self.assertEqual(set(w["work_bavli_nezikin"]), set(flow.READINGS))
        # Tradition works exactly as Pesak.
        self.assertEqual(w["work_kitab_alkafi"]["pesak"], "kehillah_reading_work_kitab_alkafi_tradition_depth")

    def test_the_readings_that_act_are_those_of_the_book_cited(self):
        for name, book, standing, depth, own in flow.books():
            pick = body(code(flow.GUIS), f"kehillah_din_flow_pick_{name}")
            self.assertEqual(pick.count("take_up_effect"), 1)
            self.assertIn(f"BOOK = {book} ST = {standing} {flow.depths(depth)} OWN = {own}", pick)
            if name != "-":  # no other book's depth
                self.assertEqual(set(re.findall(r"kehillah_reading_(work_\w+?)_(?:pesak|iyyun|aggadah|tradition)_depth", pick)) - {name}, set())
        self.assertNotIn("know_", re.sub(r"_know_tt", "", code(SHARED) + code(flow.EFFECTS) + code(flow.EVENTS)))

    def test_the_slot_is_filled_only_before_he_answers_and_only_from_the_list(self):
        shared = code(SHARED)
        guard = body(shared, "kehillah_din_flow_take_up_effect")
        self.assertIn("NOT = { has_variable = kehillah_din_flow_pos }", guard)
        self.assertIn("name = kehillah_din_flow_shelf target = $BOOK$", guard)
        self.assertIn("NOT = { has_variable = kehillah_din_flow_pos }", body(code(flow.GUIS), "kehillah_din_flow_pick_none"))
        # A book that does not cover the answer he gives is put down.
        choose = body(shared, "kehillah_din_flow_choose_effect")
        self.assertIn("NOT = { var:kehillah_din_flow_bears_$ANSWER$ ?= 1 }", choose)
        self.assertIn("kehillah_din_flow_put_down_effect = yes", choose)

    def test_the_window_knows_its_screen_and_the_list_opens_on_the_first_only(self):
        for ev in re.split(r"^(?=kehillah_din_flow\.\d)", code(flow.EVENTS), flags=re.M)[1:]:
            number = re.match(r"kehillah_din_flow\.\d+(\d) =", ev)[1]
            self.assertEqual(re.findall(r"name = kehillah_din_flow_screen value = (\d)", ev), [number] if number != "4" else [], ev[:24])
            if number == "4":  # the hidden hearing
                continue
            self.assertIn(f"window = {flow.WINDOW}\n", ev)
        books = flow.read(PICKER).split("type kehillah_din_flow_book_list")[1]
        self.assertIn("Var( 'kehillah_din_flow_screen' ).GetValue, '(CFixedPoint)1' )", books[:600])

    def test_the_window_reads_only_what_the_script_sets(self):
        text = "\n".join(re.sub(r"###.*", "", flow.read(p)) for p in GUI)
        read = set(re.findall(r"Var\( 'kehillah_din_flow_(\w+)' \)", text))
        self.assertEqual(read - self.variables() - {"seat"}, set())  # which colleague he is, kept on him
        self.assertIn("GetList( 'kehillah_din_flow_shelf' )", text)

    def test_the_panel_and_the_chance_read_one_number(self):
        case = "kehillah_din_flow_case_value"
        chance = body(code(SHARED), "kehillah_din_flow_measure_bench_effect")
        self.assertIn(f"name = kehillah_din_flow_my_case value = {case}", chance)
        self.assertIn(f"var:kehillah_din_flow_listener.{case}", chance)
        win = chance[chance.index("name = kehillah_din_flow_win"):].split("\n\t}\n")[0]
        self.assertEqual(set(re.findall(r"(?:add|subtract) = (\S+)", win)), {"var:kehillah_din_flow_my_case", "var:kehillah_din_flow_his_case"})
        self.assertIn(f"GetScriptValueBreakdown( '{case}' )", flow.read(PANEL))
        self.assertIn(f"ScriptValue( '{case}' )", flow.loc_texts()["kehillah_din_flow_case_score"])

    def test_every_row_has_its_words(self):
        texts = flow.loc_texts()
        for p in range(4):
            for i in range(4):
                for a in range(4):
                    self.assertIn(f"kehillah_din_flow_depths_{p * 100 + i * 10 + a}", texts)
                    self.assertIn(f"kehillah_din_flow_acts_{p * 100 + i * 10 + a}", texts)
        for c in flow.flow_cases():
            for bits in range(1, 8):
                self.assertIn(f"kehillah_din_flow_topics_{c['n']}_{bits}", texts)
            for k in (1, 2, 3):
                for seat in (2, 3):
                    self.assertIn(f"kehillah_din_flow_says_{c['n']}_{k}_{seat}", texts)
        for what, last in (("band", range(1, 5)), ("style", range(9)), ("style_why", range(9)), ("bench", range(4)), ("rests", range(2))):
            for i in last:
                self.assertIn(f"kehillah_din_flow_{what}_{i}", texts)

    def test_every_answer_has_both_levels_of_its_hover(self):
        picker = flow.read(PICKER)
        tip = picker.split("type kehillah_din_flow_answer_tooltip")[1].split("\n\ttype ")[0]
        self.assertIn('block "details_link"', tip)
        self.assertNotIn("EVENT_TOOLTIP_SHORTCUT", tip)  # the second level is rows, not the game's list of effects
        details = flow.read("gui/kehillah_din_screens_generated.gui")
        texts = flow.loc_texts()
        for k in range(1, 5):
            self.assertIn(f'text = "kehillah_din_flow_tip_{k}"', picker)
            self.assertIn(f"kehillah_din_flow_tip_{k}", texts)
            self.assertIn(f"kehillah_din_flow_details_link_{k} = {{}}", picker)
            self.assertIn(f"type kehillah_din_flow_details_link_{k} = hbox", details)

    def test_a_broad_book_counts_for_less(self):
        self.assertLess(Rules.N["depth_points_broad"], Rules.N["depth_points"])
        self.assertEqual(sum(flow.is_broad(b) for b in flow.works()), 15)
        self.assertFalse(flow.is_broad("work_bavli_nezikin"))
        self.assertTrue(flow.is_broad("work_mishnah"))

    def test_the_bench_gives_only_the_objections(self):
        self.assertFalse([k for k in flow.loc_texts() if "_leans_" in k])
        for ev in re.split(r"^(?=kehillah_din_flow\.\d)", code(flow.EVENTS), flags=re.M)[1:]:
            if re.match(r"kehillah_din_flow\.\d+2 =", ev):
                for seat in (2, 3):
                    self.assertEqual(len(re.findall(rf"desc = kehillah_din_flow_\d+_\d_objects_by_{seat}\b", ev)), 3)
                    self.assertNotIn(f"_agrees_{seat}", ev)

    def test_the_bench_and_the_verdict_can_be_read_alone(self):
        """The bench opens with the dispute and who would have what; the verdict says what was ruled before what came of it."""
        texts = flow.loc_texts()
        for ev in re.split(r"^(?=kehillah_din_flow\.\d)", code(flow.EVENTS), flags=re.M)[1:]:
            at = re.match(r"kehillah_din_flow\.(\d+)([23]) =", ev)
            if at and at[2] == "2":
                n = re.search(r"desc = \{\s*desc = kehillah_din_flow_(\d+)_recall", ev)[1]
                for k in (1, 2, 3):
                    for key in ("mine", "mine_2", "mine_3", "theirs", "theirs_2", "theirs_3"):
                        self.assertEqual(ev.count(f"desc = kehillah_din_flow_{n}_{k}_{key} }}"), 1, (n, k, key))
                self.assertLess(ev.index("_theirs_3 }"), ev.index("_objects_by_2 }"))
            elif at and "_told_alone" in ev:
                for k in (1, 2, 3):
                    ruled, outcome = re.search(rf"desc = kehillah_din_flow_\d+_{k}_ruled", ev), re.search(rf"desc = kehillah_din_flow_\d+_{k}_outcome", ev)
                    self.assertLess(ruled.start(), outcome.start())
        # One who was put off answers and goes on in one breath: the opener begins the quotation, his own line ends it.
        for k, t in texts.items():
            if re.search(r"flow_\d+_\d_soured(_hot|_soft)?$", k):
                self.assertEqual((t.count("“") - t.count("”"), t[-1]), (-1, "”"), k)
            elif re.search(r"_open_\d_\w+$", k):
                self.assertEqual(t.count("“") - t.count("”"), 1, k)
                self.assertNotIn("MATTER", t)

    def test_every_screen_names_only_people_it_has_saved(self):
        texts = flow.loc_texts()
        ours = {"kbd_litigant_a", "kbd_litigant_b", "kbd_judge2", "kbd_judge3"}  # kehillah_din_flow_scopes_effect
        self.assertIn("save_scope_as = kbd_flow_head", body(code(SHARED), "kehillah_din_flow_people_effect"))
        ours.add("kbd_flow_head")  # saved by the hearing, which every screen follows
        for ev in re.split(r"^(?=kehillah_din_flow\.\d)", code(flow.EVENTS), flags=re.M)[1:]:
            named = {s for k in set(re.findall(r"kehillah_din_flow_\w+", ev)) for s in re.findall(r"\[(kbd_\w+)\.", texts.get(k, ""))}
            self.assertLessEqual(named, ours | set(re.findall(r"save_scope_as = (kbd_\w+)", ev)), ev[:30])

    def test_temperament_goes_by_real_traits(self):
        b = body(code(VALUES), "kehillah_din_flow_temper_value")
        self.assertEqual(re.findall(r"has_trait = (\w+) \} add = 1", b), ["wrathful", "impatient", "arrogant", "stubborn", "vengeful"])
        self.assertEqual(re.findall(r"has_trait = (\w+) \} subtract = 1", b), ["compassionate", "craven", "shy", "humble", "forgiving"])

    def test_outcomes_are_todays_with_the_grudge_apart(self):
        for c in flow.flow_cases():
            for k, a in enumerate(c["answers"], 1):
                lines = "\n".join(flow.answer_outcome(c, k))
                for line in a["gain"] + a["cost"]:
                    self.assertEqual(lines.count(line), 1, (c["n"], k, line))

    def test_every_grade_of_every_reading_has_its_action(self):
        b = body(code(SHARED), "kehillah_din_flow_aftermath_effect")
        for r in ("pesak", "iyyun"):
            self.assertEqual(re.findall(rf"kehillah_din_flow_{r}_effect = \{{ GRADE = (\d) \}}", b), ["1", "2", "3"])
        self.assertIn("kehillah_din_flow_parties_effect = yes", b)
        parties = body(code(SHARED), "kehillah_din_flow_parties_effect")
        self.assertIn("grade_aggadah >= 2", parties)
        self.assertIn("grade_aggadah >= 3", parties)

    def test_the_bet_din_pays_dayyanut(self):
        for path in ("common/scripted_effects/kehillah_bet_din_scripted_effects.txt", "common/scripted_effects/kehillah_bet_din_benches_effects.txt"):
            self.assertEqual(set(re.findall(r"track = (\w+)", code(path))), {"dayyanut"}, path)
        self.assertRegex(code("common/traits/kehillah_traits.txt"), r"dayyanut = \{\s*30 = ")
        self.assertIn("TRACK = dayyanut", code("common/scripted_effects/kehillah_scholar_effects.txt"))


class Numbers(unittest.TestCase):
    LEARNING = 13  # Learning 31 gives 26 points, and half count (kehillah_din_flow_learning_points_value)

    def test_the_chances_add_up_to_a_hundred(self):
        for learning in range(0, 16):
            for standing in (None, *range(4, 11)):
                for grades in range(0, 10):
                    for read in (False, True):
                        c = Rules.press(learning, standing, grades, read=read)
                        self.assertEqual(sum(c), 100)
                        self.assertTrue(all(x >= 0 for x in c), c)

    def test_a_little_known_book_wins_more_often_and_fails_worse(self):
        known, between, obscure = (Rules.press(self.LEARNING, s, 3) for s in (8, 6, 4))
        self.assertEqual((known, between, obscure), ((53, 38, 9), (58, 25, 17), (68, 10, 22)))
        self.assertTrue(known[0] < between[0] < obscure[0] and known[2] < between[2] < obscure[2])
        self.assertEqual(Rules.press(self.LEARNING, 4, 3, read=True), known)  # not to one who has read it

    def test_each_grade_does_more_of_the_same(self):
        n = Rules.N
        for what in ("pesak_authority", "iyyun_xp"):
            self.assertTrue(0 < n[f"{what}_1"] < n[f"{what}_2"] < n[f"{what}_3"])

    def test_the_known_book_pays_the_ruling_and_the_little_known_one_the_judge(self):
        n = Rules.N
        self.assertEqual(Rules.step(2, True, known=True), Rules.step(2, True) + 1)
        for what in ("gain_prestige", "gain_reception"):
            self.assertGreater(n[f"obscure_{what}"], n[f"between_{what}"])
        for what in ("loss_prestige", "loss_reception"):
            self.assertLess(n[f"obscure_{what}"], n[f"between_{what}"])

    def test_yielding_gives_no_strong_ruling_and_no_ruling_is_free_of_risk(self):
        self.assertLess(Rules.step(3, False), 4)
        n = Rules.N
        self.assertLessEqual(n["arrange_base_points"] + 30 * n["arrange_skill_factor"], 65)

    def test_no_ruling_leaves_the_dockets_scale(self):
        """kehillah_bet_din_case_score_*: -1 to 3 a case, so -3 to 9 for a docket of three."""
        scores = {Rules.score(step, case) for step in range(1, 6) for case in range(0, 101)}
        self.assertEqual(scores, {-1, 0, 1, 2, 3})
        self.assertEqual((Rules.score(3, 77), Rules.score(2, 25), Rules.score(5, 77), Rules.score(2, 52)), (2, -1, 3, 0))  # as played, 2026-12-30

    def test_authority_settles_more_at_each_tier(self):
        v = [int(re.search(rf"^kehillah_court_relief_percent_{t} = (\d+)", code(COURT), re.M)[1]) for t in ("ignored", "heeded", "respected", "revered")]
        self.assertEqual(v, sorted(set(v)))
        self.assertIn("kehillah_court_relief_percent_value", body(code(COURT), "kehillah_court_relief_scale_value"))


if __name__ == "__main__":
    unittest.main()
