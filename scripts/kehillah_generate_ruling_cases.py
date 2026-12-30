"""Rewrite the doc's Bet Din cases in the game (2026-12-22, the ruling rework, phase 6).

Run from the mod root: python scripts/kehillah_generate_ruling_cases.py

The cases are kept in scripts/kehillah_din_ruling_cases_data*.py (CASES, a list of dicts; see
kehillah_din_ruling_cases_data.py for the fields), written from the "Forty Bet Din cases" doc. For each case
this rewrites, in the case's own events file:
  base+1, +2, +3  (the presiding judge, the second and the third): desc, the three answers and after; trigger,
                  immediate and portraits are kept.
  base+4          (the ruling): everything but its trigger; its titles are in kehillah_din_ruling_verdict_titles.py.
  base+5          (the citation screen): desc, immediate, options and after (the judge's argument from
                  kehillah_din_ruling_argue_lines.py). The source his answer is argued from comes first.
How an answer is argued (its "way", 2026-12-29): docs/implementation/2026-12-29-bet-din-ways-of-arguing.md.
It writes every case's text to localization/english/kehillah_din_ruling_cases_l_english.yml (removing the
same keys from the other English files) and the gains and costs to
common/scripted_effects/kehillah_din_ruling_cases_generated_effects.txt.
"""
import importlib
import re
import sys
from pathlib import Path

from kehillah_din_ruling_argue_lines import argue_line
from kehillah_din_ruling_verdict_titles import VERDICTS
from kehillah_din_topics import TOPIC_ORDERS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

LETTER = {"diplomacy": "a", "learning": "b", "stewardship": "c"}
POS_KEY = {1: "a", 2: "b", 3: "c"}
# How an answer is argued, and the place on the source screen that carries it (None: he cites nothing).
WAYS = {"law": "grounded", "reading": "innovative", "arrangement": None}
TRAITS = {
    "ambitious", "arrogant", "brave", "callous", "calm", "compassionate", "content", "craven", "cynical",
    "diligent", "forgiving", "generous", "greedy", "gregarious", "honest", "humble", "impatient", "just",
    "lazy", "paranoid", "patient", "shy", "stubborn", "temperate", "trusting", "vengeful", "wrathful", "zealous",
    "deceitful", "sadistic", "fickle", "gluttonous", "chaste", "lustful",
}


def load_cases():
    cases = []
    for p in sorted((ROOT / "scripts").glob("kehillah_din_ruling_cases_data*.py")):
        mod = importlib.import_module(p.stem)
        cases += mod.CASES
    seen = set()
    for c in cases:
        assert c["n"] not in seen, f"case {c['n']} twice"
        seen.add(c["n"])
        assert len(c["answers"]) == 3, c["n"]
        for a in c["answers"]:
            assert a["skill"] in LETTER, (c["n"], a["skill"])
            assert a.get("topic") in TOPIC_ORDERS, (c["n"], a.get("topic"))
            assert a.get("way") in WAYS, (c["n"], a.get("way"))
            # An arrangement counts its skill several times, and Learning is what the texts are for.
            assert a["way"] != "arrangement" or a["skill"] != "learning", c["n"]
            # Another reading needs a volume of the Talmud: a topic known only from codes has none.
            assert a["way"] != "reading" or TOPIC_ORDERS[a["topic"]], (c["n"], a["topic"])
            for t in a.get("plus", []) + a.get("minus", []):
                assert t in TRAITS, (c["n"], t)
        assert {a["skill"] for a in c["answers"]} == set(LETTER), f"case {c['n']}: not one answer for each skill"
        assert len({a["way"] for a in c["answers"]}) > 1, f"case {c['n']}: every answer is argued the same way"
    return cases


def letter(a):
    """The chance an answer starts from (kehillah_din_argument_<letter>_chance_value)."""
    return ("arr_" if a["way"] == "arrangement" else "") + LETTER[a["skill"]]


def block(s, start):
    i = s.index("{", start)
    d = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            d += 1
        elif s[j] == "}":
            d -= 1
            if d == 0:
                return i, j + 1
    raise ValueError("unbalanced")


def event_span(s, eid):
    m = re.search(r"^" + re.escape(eid) + r" = \{", s, re.M)
    if not m:
        raise KeyError(eid)
    _a, b = block(s, m.start())
    return m.start(), b


def field_span(body, name):
    """The span of a top-level field (one tab deep) of an event body, value included."""
    m = re.search(r"\n\t" + name + r" = ", body)
    if not m:
        return None
    if body[m.end()] == "{":
        _a, b = block(body, m.end())
        return m.start() + 1, b
    return m.start() + 1, body.index("\n", m.end())


def drop_fields(body, names):
    """Remove every top-level field of these names, with the comment lines right above each."""
    for name in names:
        while True:
            sp = field_span(body, name)
            if not sp:
                break
            a, b = sp
            lines = body[:a].split("\n")  # the last item is the field's own indent
            indent = lines.pop()
            while lines and lines[-1].strip().startswith("#"):
                lines.pop()
            end = b + 1 if body[b:b + 1] == "\n" else b
            body = "\n".join(lines) + "\n" + body[end:]
    return body


def insert_before_close(body, text):
    k = body.rstrip().rfind("}")
    return body[:k] + text + body[k:]


def ev(c, k):
    return f"kehillah_bet_din.{c['base']}{k}"


def outcome_preview(c, pos, seat):
    """What the answer gives and costs if it becomes the ruling (2026-12-29), unscaled, as the closing option shows it.

    The gains and costs are the head of the court's, who is not the root in seats 2 and 3."""
    line = f"kehillah_din_case{c['n']}_answer_{pos}_effect = yes"
    out = ["\t\tcustom_tooltip = " + ("kehillah_din_if_ruled_tt" if seat == 1 else "kehillah_din_if_ruled_guest_tt"),
           "\t\tshow_as_tooltip = {",
           "\t\t\tsave_temporary_scope_value_as = { name = kbd_outcome_preview value = 1 }",
           "\t\t\t" + (line if seat == 1 else f"scope:kbd_head ?= {{ {line} }}"),
           "\t\t}",
           "\t\tcustom_tooltip = kehillah_din_if_ruled_strength_tt"]
    return out


def answer_options(c, seat):
    b1 = ev(c, 1)
    out = []
    for pos, a in enumerate(c["answers"], 1):
        lines = ["\toption = {", f"\t\tname = {b1}.{POS_KEY[pos]}", f"\t\tflavor = {b1}.{POS_KEY[pos]}.flavor",
                 f"\t\tkehillah_din_choose_argument_effect = {{ SEAT = {seat} POSITION = {pos} LETTER = {letter(a)} }}",
                 f"\t\tkehillah_din_argue_way_effect = {{ WAY = {a['way']} }}"]
        if seat > 1:
            lines.append(f"\t\tkehillah_din_follow_effect = {{ SEAT = {seat} POSITION = {pos} }}")
        # The hover, in order: what kind of argument it is, how likely it is to persuade and why, what it does.
        lines.append(f"\t\tcustom_tooltip = kehillah_din_rests_{c['n']}_{pos}")
        if a["way"] == "arrangement":
            lines.append(f"\t\tkehillah_din_arrangement_preview_{LETTER[a['skill']]}_effect = yes")
        else:
            lines.append(f"\t\tkehillah_din_answer_preview_effect = {{ CASE = {c['n']} ANSWER = {pos} LETTER = {letter(a)} SKILL = {a['skill']} }}")
        if a.get("minus"):
            lines.append("\t\tstress_impact = { " + " ".join(f"{t} = minor_stress_impact_gain" for t in a["minus"]) + " }")
        lines += outcome_preview(c, pos, seat)
        ai = ["\t\tai_chance = {", "\t\t\tbase = 30"]
        for t in a.get("plus", []):
            ai.append(f"\t\t\tmodifier = {{ add = 20 has_trait = {t} }}")
        # 2026-12-29: he has studied its topic in the way it is argued (kehillah_din_study_answer_effect).
        if a["way"] != "arrangement":
            ai.append(f"\t\t\tmodifier = {{ add = kehillah_din_ai_study_weight has_variable = kehillah_din_ans_{pos}_studied }}")
        # 2026-12-29: an earlier judge who persuaded for this answer. Before the factors, so that a judge whose
        # temperament is against it stays hard to sway.
        for earlier in range(1, seat):
            ai.append(f"\t\t\tkehillah_din_sway_modifier = {{ SEAT = {earlier} POSITION = {pos} }}")
        for t in a.get("minus", []):
            ai.append(f"\t\t\tmodifier = {{ factor = 0.25 has_trait = {t} }}")
        ai.append("\t\t}")
        lines += ai + ["\t}"]
        out.append("\n".join(lines))
    return "\n".join(out) + "\n"


def desc_variants(c):
    """The case's desc as (trigger or None, text) pairs, the last one the default."""
    d = c["desc"]
    return [(None, d)] if isinstance(d, str) else list(d)


def main_desc(c, indent):
    v = desc_variants(c)
    if len(v) == 1:
        return f"{indent}desc = {ev(c, 1)}.desc\n"
    out = [f"{indent}first_valid = {{"]
    for i, (trig, _t) in enumerate(v[:-1], 1):
        out.append(f"{indent}\ttriggered_desc = {{ trigger = {{ {trig} }} desc = {ev(c, 1)}.desc_{i} }}")
    out += [f"{indent}\tdesc = {ev(c, 1)}.desc", f"{indent}}}"]
    return "\n".join(out) + "\n"


def answer_desc(c, k):
    n = c["n"]
    if k == 1:
        return f"\tdesc = {{\n{main_desc(c, chr(9) * 2)}\t\tdesc = kehillah_din_bench_desc\n\t}}\n"
    tri = "\n".join(
        f"\t\t\ttriggered_desc = {{ trigger = {{ involved_activity.var:kehillah_bet_din_case{n}_direction ?= {p} }} desc = kehillah_din_proposed_{n}_{p} }}"
        for p in (1, 2, 3))
    return (f"\tdesc = {{\n{main_desc(c, chr(9) * 2)}\t\tfirst_valid = {{\n{tri}\n\t\t\tdesc = kehillah_din_proposed_none\n"
            f"\t\t}}\n\t\tdesc = kehillah_din_third_desc\n\t}}\n")


CAST_BEGIN = "\t\t# cast (generated by scripts/kehillah_generate_ruling_cases.py)"
CAST_END = "\t\t# cast end"


def extra_saves(c, indent="\t\t"):
    return [f"{indent}involved_activity.var:kehillah_din_cast_{x} ?= {{ save_scope_as = kbd_{x} }}" for x in c.get("extras", [])]


def recast_immediate(body, c, k):
    sp = field_span(body, "immediate")
    if not sp:
        return body
    a, b = sp
    imm = body[a:b]
    imm = re.sub(re.escape(CAST_BEGIN) + r".*?" + re.escape(CAST_END) + r"\n", "", imm, flags=re.S)
    lines = []
    if k == 1 and c.get("cast"):
        lines += ["\t\t" + x for x in c["cast"]]
        lines += ["\t\tinvolved_activity.var:kehillah_bet_din_litigant_a ?= { save_scope_as = kbd_litigant_a }",
                  "\t\tinvolved_activity.var:kehillah_bet_din_litigant_b ?= { save_scope_as = kbd_litigant_b }"]
    if k == 1:
        # The judges' panel on the ruling screen names the answers through custom loc, which cannot see saved
        # scopes; it reads the parties from the leader instead (live test, 2026-12-22).
        lines += ["\t\tif = { limit = { exists = scope:kbd_litigant_a } set_variable = { name = kehillah_court_cast_a value = scope:kbd_litigant_a } }",
                  "\t\tif = { limit = { exists = scope:kbd_litigant_b } set_variable = { name = kehillah_court_cast_b value = scope:kbd_litigant_b } }"]
        lines += [f"\t\tinvolved_activity.var:kehillah_din_cast_{x} ?= {{ save_scope_as = kbd_{x} }}" for x in c.get("extras", [])]
        lines += [f"\t\tif = {{ limit = {{ exists = scope:kbd_{x} }} set_variable = {{ name = kehillah_din_cast_{x} value = scope:kbd_{x} }} }}" for x in c.get("extras", [])]
    else:
        lines += extra_saves(c)
        lines.append("\t\tinvolved_activity.var:kehillah_bet_din_convening_title.holder ?= { save_scope_as = kbd_head }")
    # 2026-12-29: what his study adds to each answer, for the options' tooltips and for an AI judge's choice.
    # Hidden: the tooltip of an immediate block is built before the block runs.
    lines += ["\t\thidden_effect = {", "\t\t\tkehillah_din_study_open_effect = yes"]
    lines += [f"\t\t\tkehillah_din_study_answer_effect = {{ ANSWER = {p} TOPIC = {a['topic']} SLOT = {WAYS[a['way']]} LETTER = {letter(a)} }}"
              for p, a in enumerate(c["answers"], 1) if WAYS[a["way"]]]
    lines += ["\t\t\tkehillah_din_study_close_effect = yes", "\t\t}"]
    if lines:
        block = CAST_BEGIN + "\n" + "\n".join(lines) + "\n" + CAST_END + "\n"
        k2 = imm.rstrip().rfind("}")
        imm = imm[:k2].rstrip("\t") + block + "\t" + imm[k2:]
    return body[:a] + imm + body[b:]


def next_judge(c, seat):
    """Where the case goes once this judge's argument is rolled."""
    who = {1: "kehillah_bet_din_judge2", 2: "kehillah_bet_din_judge3", 3: "kehillah_bet_din_convening_title.holder"}[seat]
    return f"involved_activity.var:{who} ?= {{ trigger_event = {{ id = {ev(c, seat + 1)} }} }}"


def answer_after(c, seat):
    """To the source screen; or, for an arrangement, which cites nothing, straight to the roll and the next judge.

    The way is read with ?=: this is also evaluated for the options' tooltips, before any answer is given."""
    source = f"trigger_event = {{ id = {ev(c, 5)} }}"
    if all(WAYS[a["way"]] for a in c["answers"]):
        return f"\tafter = {{ {source} }}\n"
    return ("\tafter = {\n"
            "\t\tif = {\n"
            "\t\t\tlimit = { involved_activity ?= { var:kehillah_din_argument_way ?= flag:arrangement } }\n"
            "\t\t\tkehillah_din_roll_argument_effect = yes\n"
            f"\t\t\t{next_judge(c, seat)}\n"
            "\t\t}\n"
            f"\t\telse = {{ {source} }}\n"
            "\t}\n")


def rewrite_answer_event(s, c, k):
    a, b = event_span(s, ev(c, k))
    body = s[a:b]
    body = drop_fields(body, ["option", "desc", "after"])
    body = recast_immediate(body, c, k)
    # put the new desc after the title, the options before after (or at the end)
    t = field_span(body, "title")
    body = body[:t[1] + 1] + answer_desc(c, k) + body[t[1] + 1:]
    body = insert_before_close(body, answer_options(c, k) + answer_after(c, k))
    return s[:a] + body + s[b:]


# What the source screen's two readings of the law are called there: its text key, its failure line, its greyed twin.
SLOTS = {"grounded": ("kehillah_din_argument_grounded_citation", "kehillah_din_no_source_tt", "kehillah_din_argument_no_traditional"),
         "innovative": ("kehillah_din_argument_innovative_citation", "kehillah_din_no_iyyun_tt", "kehillah_din_argument_no_innovative")}
# An AI judge's weights: the source his answer is argued from, the other reading, no book.
AI_OWN, AI_OTHER, AI_NONE = 50, 10, 25


def source_options(c):
    """The source his answer is argued from, then the other reading, a lesser book, and no book.

    The game shows options in the order they are written, so a case with answers of both kinds has the two in both
    orders, each pair for its own kind of answer."""
    out = []
    for way in ("law", "reading"):
        if way not in {a["way"] for a in c["answers"]}:
            continue
        other = "innovative" if way == "law" else "grounded"
        for slot, line, weight in ((WAYS[way], f"kehillah_din_own_way_{way}_tt", AI_OWN), (other, f"kehillah_din_other_way_{way}_tt", AI_OTHER)):
            name, missing, greyed = SLOTS[slot]
            argued = f"involved_activity.var:kehillah_din_argument_way ?= flag:{way}"
            cite = f"involved_activity.var:kehillah_din_cite_{slot}"
            out += ["\toption = {", f"\t\tname = {name}", "\t\ttrigger = {", f"\t\t\t{argued}",
                    f"\t\t\tcustom_description = {{ text = {missing} exists = {cite} }}", "\t\t}",
                    f"\t\tcustom_tooltip = {line}",
                    f"\t\tkehillah_din_choose_argument_citation_effect = {{ SLOT = {slot} }}",
                    f"\t\tkehillah_din_source_preview_effect = {{ VAR = kehillah_din_argument_{slot}_chance SUCCESS = kehillah_din_preview_{slot}_success_effect FAILURE = kehillah_din_preview_{slot}_failure_effect }}",
                    f"\t\tai_chance = {{ base = {weight} }}", "\t}",
                    "\toption = {", f"\t\tname = {greyed}",
                    f"\t\ttrigger = {{ custom_description = {{ text = {missing} always = no }} }}",
                    f"\t\tshow_as_unavailable = {{ {argued} NOT = {{ exists = {cite} }} }}", "\t}"]
    slot = "conciliatory"
    out += ["\toption = {", "\t\tname = kehillah_din_argument_conciliatory_citation",
            f"\t\ttrigger = {{ custom_description = {{ text = kehillah_din_no_aggadah_tt exists = involved_activity.var:kehillah_din_cite_{slot} }} }}",
            f"\t\tkehillah_din_choose_argument_citation_effect = {{ SLOT = {slot} }}",
            f"\t\tkehillah_din_source_preview_effect = {{ VAR = kehillah_din_argument_{slot}_chance SUCCESS = kehillah_din_preview_{slot}_success_effect FAILURE = kehillah_din_preview_{slot}_failure_effect }}",
            "\t\tai_chance = { base = 10 modifier = { add = 15 has_trait = ambitious } modifier = { add = 15 has_trait = arrogant } modifier = { add = 15 learning >= 20 } }",
            "\t}",
            "\toption = {", "\t\tname = kehillah_din_argument_no_citation", "\t\tkehillah_din_uncited_preview_effect = yes",
            f"\t\tai_chance = {{ base = {AI_NONE} }}", "\t}"]
    return "\n".join(out) + "\n"


def source_after(c):
    return ("\tafter = {\n\t\tkehillah_din_roll_argument_effect = yes\n"
            + "".join(f"\t\t{kw} = {{ limit = {{ involved_activity.var:kehillah_din_argument_seat = {seat} }} {next_judge(c, seat)} }}\n"
                      for kw, seat in (("if", 1), ("else_if", 2)))
            + f"\t\telse = {{ {next_judge(c, 3)} }}\n\t}}\n")


def rewrite_citation_event(s, c):
    """The source screen (base+5): what the judge has just argued, and how, then the books (2026-12-22)."""
    n = c["n"]
    a, b = event_span(s, ev(c, 5))
    body = drop_fields(s[a:b], ["desc", "option", "after"])
    tri = "\n".join(
        f"\t\t\ttriggered_desc = {{ trigger = {{ involved_activity.var:kehillah_din_argument_position ?= {p} }} desc = {ev(c, 1)}.{POS_KEY[p]}.argue }}"
        for p in (1, 2, 3))
    desc = (f"\tdesc = {{\n\t\tfirst_valid = {{\n{tri}\n\t\t\tdesc = kehillah_din_argument_argued\n\t\t}}\n"
            "\t\tfirst_valid = {\n"
            "\t\t\ttriggered_desc = { trigger = { involved_activity.var:kehillah_din_argument_way ?= flag:reading } desc = kehillah_din_argument_ask_reading }\n"
            "\t\t\tdesc = kehillah_din_argument_ask_law\n\t\t}\n\t}\n")
    saves = ["involved_activity.var:kehillah_bet_din_litigant_a ?= { save_scope_as = kbd_litigant_a }",
             "involved_activity.var:kehillah_bet_din_litigant_b ?= { save_scope_as = kbd_litigant_b }"]
    saves += [x.strip() for x in extra_saves(c)]
    imm = ("\timmediate = {\n" + "".join(f"\t\t{x}\n" for x in saves)
           + f"\t\tkehillah_din_prepare_argument_citations_effect = {{ CASE = {n} }}\n\t}}\n")
    assert "kehillah_din_prepare_argument_citations_effect" in body[slice(*field_span(body, "immediate"))], n
    body = drop_fields(body, ["immediate"])
    t = field_span(body, "title")
    body = body[:t[1] + 1] + desc + imm + body[t[1] + 1:]
    body = insert_before_close(body, source_options(c) + source_after(c))
    return s[:a] + body + s[b:]


# The third person a case is about, shown small beside the parties. The judges' three events
# (base+1 to +3) are edited by hand and carry the same portraits.
THIRD_PEOPLE = {
    5: ("son",), 7: ("captive",), 16: ("girl1", "girl2"), 23: ("girl",), 28: ("lord",), 44: ("reader",), 47: ("carter",),
    68: ("partner",), 79: ("levi",), 80: ("levi",), 100: ("lord",), 105: ("husband",), 106: ("boy",), 114: ("bride",), 117: ("bride",),
}


def ruling_event(c, old_body):
    n = c["n"]
    trig = old_body[slice(*field_span(old_body, "trigger"))]
    out = [f"{ev(c, 4)} = {{", "\ttype = character_event", "\ttitle = {", "\t\tfirst_valid = {"]
    for p in (1, 2):
        out.append(f"\t\t\ttriggered_desc = {{ trigger = {{ involved_activity.var:kehillah_bet_din_case{n}_direction ?= {p} }} desc = {ev(c, 4)}.verdict_{p} }}")
    out += [f"\t\t\tdesc = {ev(c, 4)}.verdict_3", "\t\t}", "\t}", "\tdesc = {", "\t\tfirst_valid = {"]
    for p in (1, 2):
        out.append(f"\t\t\ttriggered_desc = {{ trigger = {{ involved_activity.var:kehillah_bet_din_case{n}_direction ?= {p} }} desc = {ev(c, 4)}.outcome_{p} }}")
    out += [f"\t\t\tdesc = {ev(c, 4)}.outcome_3", "\t\t}", "\t\tdesc = kehillah_din_argument_panel_agreed", "\t\tdesc = kehillah_din_argument_panel_votes", "\t}",
            "\ttheme = faith",
            "\tleft_portrait = { character = root animation = thinking }"]
    if c.get("litigants", True):
        out += ["\tright_portrait = { character = scope:kbd_litigant_a animation = worry }",
                "\tlower_right_portrait = { character = scope:kbd_litigant_b animation = disapproval }"]
    for slot, name in zip(("lower_left_portrait", "lower_center_portrait"), THIRD_PEOPLE.get(n, ())):
        out.append(f"\t{slot} = {{ trigger = {{ exists = scope:kbd_{name} }} character = scope:kbd_{name} }}")
    out += [f"\t{trig.strip()}",
            "\timmediate = {",
            "\t\tinvolved_activity.var:kehillah_bet_din_litigant_a ?= { save_scope_as = kbd_litigant_a }",
            "\t\tinvolved_activity.var:kehillah_bet_din_litigant_b ?= { save_scope_as = kbd_litigant_b }"] + extra_saves(c) + [
            "\t\t# Hidden: the \"has happened\" list of an immediate block is built before the block runs.",
            "\t\thidden_effect = {",
            f"\t\t\tkehillah_din_count_argument_panel_effect = {{ CASE = {n} FACT = none }}",
            f"\t\t\tkehillah_din_ruling_close_effect = {{ CASE = {n} }}",
            f"\t\t\tkehillah_din_case{n}_outcome_effect = yes",
            "\t\t}", "\t}",
            "\toption = {", "\t\tname = kehillah_din_record",
            "\t\tkehillah_din_ruling_strength_tt_effect = yes",
            f"\t\tshow_as_tooltip = {{ kehillah_din_case{n}_outcome_effect = yes }}",
            "\t\tai_chance = { base = 30 }", "\t}"]
    o = c.get("ordinance")
    if o:
        # An arrangement cites no book, so it is never exceptional: a strong ruling is enough for it (2026-12-29).
        strong = c["answers"][o["pos"] - 1]["way"] == "arrangement"
        offered = f"kehillah_din_ordinance_offered{'_strong' if strong else ''}_trigger = {{ CASE = {n} POSITION = {o['pos']} }}"
        out += [f"\t# A local ordinance, after {'a strong' if strong else 'an exceptional'} ruling for answer {o['pos']} (phase 5).",
                "\toption = {", "\t\tname = kehillah_din_ordinance_option", "\t\ttrigger = {",
                f"\t\t\t{offered}",
                "\t\t\tcustom_description = { text = kehillah_din_ordinance_cannot_pay_tt prestige >= kehillah_din_ordinance_prestige_cost }",
                "\t\t}",
                f"\t\tshow_as_unavailable = {{ {offered} }}",
                *(["\t\tcustom_tooltip = kehillah_din_ordinance_strong_tt"] if strong else []),
                f"\t\tkehillah_din_ordinance_make_effect = {{ KEY = {o['key']} }}",
                "\t\tai_chance = { base = 20 }", "\t}"]
    out += ["\tafter = { kehillah_din_clear_argument_case_effect = yes kehillah_bet_din_advance_docket_effect = yes }", "}"]
    return "\n".join(out)


def outcome_effects(cases):
    out = ["# Generated by scripts/kehillah_generate_ruling_cases.py from scripts/kehillah_din_ruling_cases_data*.py.",
           "# What each rewritten case's ruling does (2026-12-22, phase 6). Scope: the presiding judge.", ""]
    for c in cases:
        n = c["n"]
        out.append(f"# {n}. {c['title']}")
        # Each answer alone, for the answer options' tooltips too (outcome_preview).
        for p, a in enumerate(c["answers"], 1):
            out.append(f"kehillah_din_case{n}_answer_{p}_effect = {{")
            out += ["\t" + line for line in a.get("gain", []) + a.get("cost", [])]
            out.append("}")
        out.append(f"kehillah_din_case{n}_outcome_effect = {{")
        for p, a in enumerate(c["answers"], 1):
            kw = "if" if p == 1 else "else_if"
            if p == 3:
                out.append("\telse = {")
            else:
                out.append(f"\t{kw} = {{")
                out.append(f"\t\tlimit = {{ involved_activity.var:kehillah_bet_din_case{n}_direction ?= {p} }}")
            out.append(f"\t\tkehillah_din_case{n}_answer_{p}_effect = yes")
            out.append("\t}")
        out.append("}")
        out.append("")
    return "\n".join(out)


def esc(t):
    return t.replace('"', '\\"').replace("\n", "\\n")


def panel_text(t):
    """An answer line as the judges' panel shows it: through the leader's variables, not saved scopes."""
    t = t.replace("[kbd_litigant_a.", "[ROOT.Char.MakeScope.Var('kehillah_court_cast_a').Char.")
    t = t.replace("[kbd_litigant_b.", "[ROOT.Char.MakeScope.Var('kehillah_court_cast_b').Char.")
    return re.sub(r"\[kbd_(\w+)\.", lambda m: f"[ROOT.Char.MakeScope.Var('kehillah_din_cast_{m.group(1)}').Char.", t)


def topic_name(a):
    return f"$kehillah_din_topic_name_{a['topic']}$"


def rests_line(a):
    """The first line of an answer's hover: what kind of argument it is, and on what matter."""
    if a["way"] == "arrangement":
        return "Rests on [Concept('kehillah_din_arrangement','an arrangement')|E], and on no book"
    name, words = {"law": ("settled_law", "settled law"), "reading": ("another_reading", "another reading")}[a["way"]]
    return f"Rests on [Concept('kehillah_din_{name}','{words}')|E]: {topic_name(a)}"


def unstudied_line(a):
    """What he lacks, and so what would help."""
    if a["way"] == "reading":
        return f"You have not studied [kehillah_reading_iyyun|E] or [kehillah_reading_aggadah|E] on {topic_name(a)}"
    if not TOPIC_ORDERS[a["topic"]]:
        return f"You have read no code of law on {topic_name(a)}, which the Talmud does not treat at length"
    return f"You have not studied [kehillah_reading_pesak|E] on {topic_name(a)}, or read a code of law on it"


def loc_lines(c):
    n = c["n"]
    b1, b4 = ev(c, 1), ev(c, 4)
    v = desc_variants(c)
    L = {f"{b1}.t": c["title"], f"{b1}.desc": v[-1][1]}
    for i, (_trig, text) in enumerate(v[:-1], 1):
        L[f"{b1}.desc_{i}"] = text
    for p, a in enumerate(c["answers"], 1):
        k = POS_KEY[p]
        L[f"{b1}.{k}"] = a["line"]
        if "[kbd_" in a["line"]:
            L[f"{b1}.{k}.panel"] = panel_text(a["line"])
        L[f"{b1}.{k}.flavor"] = a["flavor"]
        L[f"{b1}.{k}.argue"] = argue_line(n, p)
        L[f"kehillah_din_rests_{n}_{p}"] = rests_line(a)
        if WAYS[a["way"]]:
            L[f"kehillah_din_unstudied_{n}_{p}"] = unstudied_line(a)
        L[f"{b4}.outcome_{p}"] = a["outcome"]
        L[f"{b4}.verdict_{p}"] = "Verdict: " + VERDICTS[n][p - 1]
        L[f"kehillah_din_proposed_{n}_{p}"] = f"\n\nThe ruling proposed so far: #italic ${b1}.{k}$#!"
    L.update(c.get("loc", {}))
    return L


def check(cases):
    """--check: validate the data and show what would be written, writing nothing."""
    known = set(re.findall(r"^(kehillah_din_\w+_effect) = \{",
                           "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "common/scripted_effects").glob("*.txt")), re.M))
    bad = 0
    for c in cases:
        s = (ROOT / c["file"]).read_text(encoding="utf-8-sig")
        for k in (1, 2, 3, 4, 5):
            event_span(s, ev(c, k))
        for a in c["answers"]:
            for line in a.get("gain", []) + a.get("cost", []):
                m = re.match(r"(kehillah_din_\w+_effect) = ", line)
                if m and m.group(1) not in known:
                    print(f"case {c['n']}: unknown effect {m.group(1)}")
                    bad += 1
    print(f"{len(cases)} cases checked, {bad} problems")


DRAW_FILE = "common/scripted_effects/kehillah_bet_din_scripted_effects.txt"
OLD_LINE = "NOT = { scope:activity = { has_variable = kehillah_din_doc_case_left } }\t# the rewritten cases come first"
DRAW_MARK = "# draw (generated by scripts/kehillah_generate_ruling_cases.py)"


# Whose court hears a case (2026-12-29). A case that is not here is heard by every Jewish community.
# The triggers are in common/scripted_triggers/kehillah_din_tradition_triggers.txt; the sources are in
# docs/implementation/2026-12-29-whose-court-hears-a-case.md.
TRADITIONS = {
    "rabbinic": {
        4: "a wife stays bound until the husband writes the bill; a Karaite court could end the marriage",
        11: "the doubt about the notch is the Talmud's",
        14: "the needle in the gizzard is a Rabbinic defect",
        15: "the measure of water in the mikvah",
        16: "daughters fed from the estate by the terms of the ketubah",
        21: "the sages fixed the words of the blessings; Karaites pray from the Psalms",
        44: "a new rabbi, and the vowels of the Torah reading",
        66: "wine that a gentile has handled, and the festival blessing over wine",
        67: "Karaites and Samaritans blow no shofar",
        69: "a ban lasts thirty days",
        76: "the Ninth of Av; Karaites fast on the tenth",
        114: "a convert is received by three judges and immerses",
    },
    "rabbinic_or_karaite": {
        72: "the seder",
        75: "a sukkah in the courtyard; Samaritans build theirs indoors",
    },
    "not_samaritan": {
        13: "let it wait for Elijah",
        32: "the flour lasts until Purim",
    },
    "not_beta_israel": {
        61: "a Hebrew Torah scroll",
        74: "a Hebrew Torah scroll and the Name in it",
        115: "the portion of a priest of Aaron's line",
        116: "a priest of Aaron's line",
        117: "a priest of Aaron's line",
    },
}


def tradition_lines(n):
    return [f"kehillah_din_{who}_case_trigger = yes" for who, ns in TRADITIONS.items() if n in ns]


def write_draw(cases):
    """A case's extra draw conditions ("draw": trigger lines), inside its docket entry's trigger."""
    p = ROOT / DRAW_FILE
    s = p.read_text(encoding="utf-8-sig")
    s = re.sub(r"[ \t]*" + re.escape(DRAW_MARK) + r"\n(?:[^\n]*\n)*?[ \t]*# draw end\n", "", s)
    for c in cases:
        m = re.search(r"set_variable = \{ name = kehillah_din_case value = %d \}" % c["n"], s)
        assert m, c["n"]
        t = s.rfind("trigger = {", 0, m.start())
        lines = c.get("draw", []) + tradition_lines(c["n"])
        if not lines:
            continue
        nl = s.index("\n", t)
        block = "\t\t\t\t" + DRAW_MARK + "\n" + "".join("\t\t\t\t" + x + "\n" for x in lines) + "\t\t\t\t# draw end\n"
        s = s[:nl + 1] + block + s[nl + 1:]
    s = write_first(s, {c["n"] for c in cases})
    p.write_text("\ufeff" + s, encoding="utf-8")


def docket_entries(s):
    """case number -> (start, end) of its entry in the docket's random_list."""
    a = s.index("\nkehillah_bet_din_draw_case_effect = {")
    k = s.index("{", s.index("\trandom_list = {", a)) + 1
    out, depth, start = {}, 0, None
    while True:
        ch = s[k]
        if ch == "#":
            k = s.index("\n", k)
            continue
        if ch == "{":
            if depth == 0:
                start = s.rindex("\n", 0, k) + 1
            depth += 1
        elif ch == "}":
            if depth == 0:
                return out
            depth -= 1
            if depth == 0:
                out[int(re.search(r"name = kehillah_din_case value = (\d+)", s[start:k])[1])] = (start, k + 1)
        k += 1


def write_first(s, rewritten):
    """The docket draws the rewritten cases first. Before each draw the sitting is marked
    (kehillah_din_doc_case_left) while the community can still draw one of them, and an older case waits until it
    cannot. The test is the rewritten entries' own triggers, copied here so the two cannot drift apart."""
    s = re.sub(r"[ \t]*" + re.escape(OLD_LINE) + r"\n", "", s)
    spans = docket_entries(s)
    assert rewritten <= set(spans), rewritten - set(spans)
    tests = []
    for n in sorted(rewritten):
        x, y = spans[n]
        i = s.index("trigger = {", x) + len("trigger = {")
        k, depth = i, 1
        while depth:
            if s[k] == "#":
                k = s.index("\n", k)
                continue
            depth += {"{": 1, "}": -1}.get(s[k], 0)
            k += 1
        body = " ".join(re.sub(r"#[^\n]*", "", s[i:k - 1]).split())
        # A single condition needs no AND around it.
        depth = 0
        whole = True
        for i, ch in enumerate(body):
            depth += {"{": 1, "}": -1}.get(ch, 0)
            if ch == "}" and depth == 0 and i < len(body) - 1:
                whole = False
        # 2026-12-28: always wrapped. "a = yes NOT = { ... }" closes its only brace at the end and was
        # taken for a single condition; inside the OR its first half then counted alone, and once all
        # forty rewritten cases were heard no older case could be drawn (tester, Mainz).
        tests.append(f"\t\tAND = {{ {body} }}\t# {n}\n")
    (ROOT / "common/scripted_triggers/kehillah_din_docket_generated_triggers.txt").write_text(
        "\ufeff# Generated by scripts/kehillah_generate_ruling_cases.py from the docket (kehillah_bet_din_draw_case_effect).\n"
        "# Scope: the convening leader, with scope:activity. A case rewritten from the doc can still be drawn.\n"
        "kehillah_din_doc_case_left_trigger = {\n\tOR = {\n" + "".join(tests) + "\t}\n}\n", encoding="utf-8")
    for n, (x, y) in sorted(spans.items(), key=lambda e: -e[1][0]):
        if n in rewritten:
            continue
        nl = s.index("\n", s.index("trigger = {", x))
        s = s[:nl + 1] + "\t\t\t\t" + OLD_LINE + "\n" + s[nl + 1:]
    return s


def main():
    cases = load_cases()
    if "--check" in sys.argv:
        check(cases)
        return
    by_file = {}
    for c in cases:
        by_file.setdefault(c["file"], []).append(c)
    for f, cs in by_file.items():
        p = ROOT / f
        s = p.read_text(encoding="utf-8-sig")
        crlf = "\r\n" in s
        s = s.replace("\r\n", "\n")
        for c in cs:
            for k in (1, 2, 3):
                s = rewrite_answer_event(s, c, k)
            a, b = event_span(s, ev(c, 4))
            s = s[:a] + ruling_event(c, s[a:b]) + s[b:]
            s = rewrite_citation_event(s, c)
        if crlf:
            s = s.replace("\n", "\r\n")
        p.write_text("\ufeff" + s if not s.startswith("\ufeff") else s, encoding="utf-8")
    write_draw(cases)
    (ROOT / "common/scripted_effects/kehillah_din_ruling_cases_generated_effects.txt").write_text(
        "\ufeff" + outcome_effects(cases), encoding="utf-8")
    # text
    allloc = {}
    for c in cases:
        allloc.update(loc_lines(c))
    keys = set(allloc)
    locdir = ROOT / "localization/english"
    target = locdir / "kehillah_din_ruling_cases_l_english.yml"
    for y in locdir.glob("*.yml"):
        if y == target:
            continue
        t = y.read_text(encoding="utf-8-sig")
        lines = t.split("\n")
        kept = [ln for ln in lines if not (re.match(r"^ ([\w.]+):\d* ", ln) and re.match(r"^ ([\w.]+):", ln).group(1) in keys)]
        if len(kept) != len(lines):
            y.write_text("\n".join(kept), encoding="utf-8-sig")
    out = ["l_english:", " # Generated by scripts/kehillah_generate_ruling_cases.py from scripts/kehillah_din_ruling_cases_data*.py."]
    for c in cases:
        out.append(f" # {c['n']}. {c['title']}")
        for k, v in loc_lines(c).items():
            out.append(f' {k}:0 "{esc(v)}"')
    target.write_text("\n".join(out) + "\n", encoding="utf-8-sig")
    print(f"{len(cases)} cases")


if __name__ == "__main__":
    main()
