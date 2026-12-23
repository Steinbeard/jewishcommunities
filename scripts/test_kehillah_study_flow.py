"""Exercise outcome routing, reply identity and continuation boundaries from script."""
import re
import unittest
from pathlib import Path
from kehillah_track_chance import parse, tokenize
from kehillah_study_narrative import TEXT, cultural_hovers, first_person

ROOT = Path(__file__).resolve().parents[1]
def read(rel):
    return ROOT.joinpath(rel).read_text(encoding="utf-8-sig")
def tree(rel):
    return dict((k, v) for k, op, v in parse(tokenize(read(rel)))[0])
def matches(nodes, state):
    for key, op, value in nodes:
        if key == "OR":
            if not any(matches([n], state) for n in value): return False
        elif key == "AND":
            if not matches(value, state): return False
        elif key == "NOT":
            if matches(value, state): return False
        elif key == "has_variable":
            if value not in state: return False
        else:
            actual = state.get(key.removeprefix("var:"))
            expected = state.get(value.removeprefix("var:")) if value.startswith("var:") else state.get(value, value)
            if op in ("<", "<=", ">", ">="):
                if actual is None: return False
                a, b = float(actual), float(expected)
                if not {"<": a < b, "<=": a <= b, ">": a > b, ">=": a >= b}[op]: return False
            elif str(actual) != str(expected): return False
    return True

def route(name, state):
    for key, _, nodes in tree("common/customizable_localization/kehillah_study_flow_custom_loc.txt")[name]:
        if key != "text": continue
        body = dict((k,v) for k,op,v in nodes)
        if body.get("fallback") == "yes" or matches(body["trigger"], state):
            return body["localization_key"]

class FlowTests(unittest.TestCase):
    def test_result_preserves_attempt_before_resolving_and_offers_planning_separately(self):
        scheme = read("common/schemes/scheme_types/kehillah_study_torah_scheme.txt")
        phase = scheme.split("on_phase_completed = {", 1)[1].split("on_start = {", 1)[0]
        capture = phase.index("kehillah_study_capture_depth_attempt_effect = yes")
        snapshot = phase.index("name = kehillah_study_finished_result value = var:kehillah_study_scheme_result")
        resolve = phase.index("kehillah_study_torah_resolve_current_work_effect = yes")
        self.assertLess(capture, snapshot)
        self.assertLess(snapshot, resolve)
        self.assertLess(resolve, phase.index("trigger_event = kehillah_study_torah.0001"))

        events = tree("events/kehillah_study_torah_events.txt")
        result = events["kehillah_study_torah.0001"]
        player_next = next(v for k, _, v in result if k == "option" and
                           "KEHILLAH_STUDY_RESULT_NEXT" in repr(v) and
                           ("is_ai", "=", "no") in dict((a, c) for a, _, c in v)["trigger"])
        player_close = next(v for k, _, v in result if k == "option" and
                            ("name", "=", "KEHILLAH_STUDY_RESULT_CLOSE") in v)
        self.assertIn("kehillah_study_guidance.0001", repr(player_next))
        self.assertNotIn("trigger_event", repr(player_close))
        self.assertIn("kehillah_study_close_result_course_effect", repr(player_close))
        # 2026-12-22: on a book visit, closing the book gives way to the shelves.
        self.assertIn(("kehillah_on_book_visit_trigger", "=", "no"), dict((a, c) for a, _, c in player_close)["trigger"])
        shelves = next(v for k, _, v in result if k == "option" and
                       ("name", "=", "kehillah_study_torah.0001.other_book") in v)
        self.assertIn("kehillah_learn_torah_journey.0001", repr(shelves))

    def test_real_completion_prefers_authored_passages(self):
        event = tree("events/kehillah_study_torah_events.txt")["kehillah_study_torah.0001"]
        desc = next(v for k, _, v in event if k == "desc")
        first_valid = next(v for k, _, v in desc if k == "first_valid")
        branches = [dict((k,v) for k,_,v in nodes) for k,_,nodes in first_valid if k == "triggered_desc"]
        authored = next(i for i,b in enumerate(branches) if b["desc"] == "KEHILLAH_STUDY_AUTHORED_RESULT")
        self.assertEqual(branches[authored]["trigger"], [("kehillah_study_has_authored_result_trigger", "=", "yes")])
        for generic in ("kehillah_study_torah.0001.depth_step_desc", "kehillah_study_track_failure_desc"):
            self.assertLess(authored, next(i for i,b in enumerate(branches) if b["desc"] == generic))
        guard = tree("common/scripted_triggers/kehillah_study_result_triggers.txt")["kehillah_study_has_authored_result_trigger"]
        for kind in ("torah", "core"):
            custom = tree(f"common/customizable_localization/kehillah_{kind}_breakthrough_custom_loc.txt")
            cases = [dict((k,v) for k,_,v in n) for k,_,n in next(iter(custom.values())) if k == "text"]
            for case in cases:
                cond = case.get("trigger", [])
                state = {k.removeprefix("var:"): v for k,_,v in cond if k.startswith("var:")}
                if state.get("kehillah_study_finished_result") != "1": continue
                self.assertTrue(matches(guard,state), state)
                state["kehillah_study_finished_result"] = "0"
                self.assertTrue(matches(guard,state), state)
                self.assertTrue(any(matches(c.get("trigger", []),state) for c in cases if "trigger" in c), state)
        # Unsupported methods, tiers and outcomes need the generic text instead of an empty passage.
        state = {"kehillah_study_finished_work": "flag:work_tanakh_torah", "kehillah_study_finished_depth": "2", "kehillah_study_finished_method": "3", "kehillah_study_finished_result": "1"}
        self.assertFalse(matches(guard,state))
        state["kehillah_study_finished_method"] = "2"
        self.assertTrue(matches(guard,state))
        state["kehillah_study_finished_depth"] = "6"
        self.assertFalse(matches(guard,state))

    def test_completion_title_and_reward_localization(self):
        loc = read("localization/english/kehillah_study_completion_l_english.yml")
        self.assertRegex(loc, r'(?m)^ kehillah_study_title_depth_level:0 "')
        rewards = read("localization/english/kehillah_study_result_l_english.yml")
        for key in ("XP", "LEARNING", "PIETY", "FULFILLMENT"):
            line = next(l for l in rewards.splitlines() if f"KEHILLAH_STUDY_RESULT_{key}_EARNED:" in l)
            self.assertIn("[GetPlayer.MakeScope.ScriptValue(",line)
            self.assertNotIn("ROOT.Char",line)

    def test_torah_tiers_have_distinct_passages_and_glossaries(self):
        rel = "common/customizable_localization/kehillah_torah_breakthrough_custom_loc.txt"
        routes = tree(rel)["KehillahTorahBreakthrough"]
        loc = read("localization/english/kehillah_torah_breakthrough_l_english.yml")
        for method in ("peshat", "remez", "midrash", "sod"):
            for tier in range(1, 6):
                stem = f"kehillah_torah_breakthrough_{method}_{tier}"
                self.assertIn(stem, repr(routes))
                self.assertRegex(loc, rf"(?m)^ {stem}:0 ")
                self.assertRegex(loc, rf"(?m)^ {stem}_glossary:0 ")

    def test_reading_and_interpretation_results_are_distinct(self):
        for kind,result,step,expected in [
            (1,1,False,"FUNDAMENTALS_PASS"),(1,0,False,"FUNDAMENTALS_FAIL"),
            (2,2,True,"DEPTH_PASS"),(2,0,False,"DEPTH_FAIL"),
            (3,1,False,"READ_PASS"),(3,2,False,"REREAD_PASS"),(3,0,False,"READ_FAIL")]:
            state={"kehillah_study_finished_kind":kind,"kehillah_study_torah_last_result":result}
            if step: state["kehillah_study_depth_step"]=1
            self.assertEqual(route("KehillahStudyFinishedGoal",state),"KEHILLAH_STUDY_GOAL_"+expected)

    def test_participants_require_actual_agent_snapshot(self):
        base={"kehillah_study_chavrusa": "legacy cached partner"}
        self.assertEqual(route("KehillahStudyFinishedParticipants",base),"KEHILLAH_STUDY_EMPTY")
        base["kehillah_study_finished_partner"]="Anshel"
        self.assertEqual(route("KehillahStudyFinishedParticipants",base),"KEHILLAH_STUDY_FINISHED_PARTNER")
        base["kehillah_study_finished_teacher"]="Teacher"
        self.assertEqual(route("KehillahStudyFinishedParticipants",base),"KEHILLAH_STUDY_FINISHED_BOTH")

    def test_difficulty_warning_boundary(self):
        nodes=tree("common/scripted_effects/kehillah_study_flow_generated_effects.txt")["kehillah_study_prepare_continuation_effect"]
        warning=next(v for k,op,v in nodes if k=="if" and any(a=="set_variable" and b=="=" and c=="kehillah_study_next_difficult" for a,b,c in v))
        condition=next(v for k,op,v in warning if k=="limit")
        for chance,expected in [(0,True),(39,True),(40,False),(99,False)]:
            self.assertEqual(matches(condition,{"kehillah_study_continue_method":2,"kehillah_study_continue_chance":chance}),expected)
        self.assertFalse(matches(condition,{"kehillah_study_continue_chance":-1}))

    def test_reply_must_match_work_and_method_with_legacy_fallback(self):
        trigger=tree("common/scripted_triggers/kehillah_study_reply_triggers.txt")["kehillah_study_reply_matches_course_trigger"]
        state={"kehillah_study_help_work":1,"kehillah_study_current_work_id":1,"kehillah_reading_current_method":2}
        self.assertTrue(matches(trigger,state))
        state["kehillah_study_help_method"]=1
        self.assertFalse(matches(trigger,state))
        state["kehillah_study_help_method"]=2
        self.assertTrue(matches(trigger,state))
        state["kehillah_study_current_work_id"]=3
        self.assertFalse(matches(trigger,state))

    def test_curated_hovers_resolve_and_are_idempotent(self):
        loc="\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT/"localization/english").rglob("*.yml"))
        keys=set(re.findall(r"^\s*([\w.]+):",loc,re.M))
        for text in TEXT.values():
            self.assertEqual(cultural_hovers(cultural_hovers(text)),cultural_hovers(text))
            for term,key in re.findall(r"Glossary\('([^']*)',\s*'([^']*)'\)",text):
                self.assertIn(key,keys)
        self.assertEqual(first_person("Its stories are yours. It taught you a lesson."),"Its stories are mine. It taught me a lesson.")

    def test_alternatives_keep_two_books_and_prioritize_relevant_commentary(self):
        nodes=tree("common/scripted_effects/kehillah_study_flow_generated_effects.txt")["kehillah_study_select_alternatives_effect"]
        def run(body,state):
            previous=False
            for key,op,value in body:
                if key == "remove_variable": state.pop(value,None)
                elif key == "set_variable":
                    setting=dict((k,v) for k,op,v in value)
                    state[setting["name"]]=int(setting["value"])
                elif key in ("if","else_if"):
                    condition=next(v for k,op,v in value if k=="limit")
                    active=matches(condition,state) and (key=="if" or not previous)
                    if active: run([n for n in value if n[0]!="limit"],state)
                    previous=active if key=="if" else previous or active
        for mask in range(1,8):
            for commentary in (None,1,2,3):
                state={"kehillah_study_offer_"+str(g):g for g in (1,2,3) if mask & (1 << (g-1))}
                if commentary: state["kehillah_study_commentary_offer_"+str(commentary)]=1
                run(nodes,state)
                chosen=[state[k] for k in ("kehillah_study_offer_primary","kehillah_study_offer_secondary") if k in state]
                self.assertEqual(len(chosen),min(2,mask.bit_count()))
                self.assertEqual(len(chosen),len(set(chosen)))
                if commentary and mask & (1 << (commentary-1)): self.assertEqual(chosen[0],commentary)

    def test_new_tooltip_expressions_are_balanced(self):
        for expression in re.findall(r"\[([^\]]*)\]",read("localization/english/kehillah_study_flow_l_english.yml")):
            depth=0
            for char in re.sub(r"'[^']*'", "",expression):
                depth += (char=="(")-(char==")")
                self.assertGreaterEqual(depth,0,expression)
            self.assertEqual(depth,0,expression)

if __name__ == "__main__": unittest.main()
