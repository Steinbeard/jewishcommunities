"""The forty cases of the Bet Din: their data, read and checked, and what every generator of the court needs to know of them.

The cases themselves are in scripts/kehillah_din_ruling_cases_data*.py: the case as the judge reads it, three answers, who is
in it (cast, extras), what each answer gives and costs, and its texts for the case flow (flow=, scripts/kehillah_generate_din_flow.py).
Of an answer's fields, skill, way and outcome belong to the court before the case flow and nothing reads them any more.
The older cases that were taken out of the draw are kept as text in scripts/kehillah_din_undrawn_cases.py.
"""
import importlib
from pathlib import Path

from kehillah_din_ruling_verdict_titles import VERDICTS
from kehillah_din_topics import TOPIC_ORDERS

ROOT = Path(__file__).resolve().parents[1]

# On a button a name must not open that person's own hover over the button's.
NAME, PLAIN_NAME = ".GetFirstName]", ".GetFirstNameNoTooltip]"
TRAITS = {
    "ambitious", "arrogant", "brave", "callous", "calm", "compassionate", "content", "craven", "cynical",
    "diligent", "forgiving", "generous", "greedy", "gregarious", "honest", "humble", "impatient", "just",
    "lazy", "paranoid", "patient", "shy", "stubborn", "temperate", "trusting", "vengeful", "wrathful", "zealous",
    "deceitful", "sadistic", "fickle", "gluttonous", "chaste", "lustful",
}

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

# A case is remembered by a flag, in the sitting and on the community (kehillah_bet_din_cases_heard, _cases_seen). The first
# ones have flags of their own, which saved games hold.
HEARD = {2: "kehillah_bet_din_case_agunah", 4: "kehillah_bet_din_case_recalcitrant", 5: "kehillah_bet_din_case_amulet", 7: "kehillah_bet_din_case_ransom"}
# Two parties for the case, before its own casting. The wife whose husband is lost is looked for first.
LITIGANTS = {2: "kehillah_bet_din_pick_agunah_litigants_effect"}
# What the community must have beyond two people to bring before the court (and "draw" in the case's data).
NEEDS = {
    2: ["any_courtier = { count >= 1 is_adult = yes is_imprisoned = no }"],
    14: ["kehillah_court_has_shochet_party_trigger = yes"],
    15: ["domicile ?= { has_domicile_building_or_higher = kehillah_mikvah_01 }"],
    18: ["domicile ?= { has_domicile_building_or_higher = kehillah_hekdesh_01 }"],
}


# These bring the people they need with them, so they may be drawn where nobody has a quarrel.
NO_DISPUTANTS = {2, 4, 7}


def load_cases():
    cases = []
    for p in sorted((ROOT / "scripts").glob("kehillah_din_ruling_cases_data*.py")):
        cases += importlib.import_module(p.stem).CASES
    seen = set()
    for c in cases:
        assert c["n"] not in seen, f"case {c['n']} twice"
        seen.add(c["n"])
        assert len(c["answers"]) == 3, c["n"]
        for a in c["answers"]:
            assert a.get("topic") in TOPIC_ORDERS, (c["n"], a.get("topic"))
            for t in a.get("plus", []) + a.get("minus", []):
                assert t in TRAITS, (c["n"], t)
    return cases


def esc(t):
    return t.replace('"', '\\"').replace("\n", "\\n")


def desc_variants(c):
    """The case's desc as (trigger or None, text) pairs, the last one the default."""
    d = c["desc"]
    return [(None, d)] if isinstance(d, str) else list(d)


def key(n, what):
    """The localization key of one of a case's own texts: title, desc, answer_1, verdict_1, note_1."""
    return f"kehillah_din_flow_{n}_{what}"


def desc_lines(c):
    """The case as the judge reads it, for an event's desc block."""
    v = desc_variants(c)
    if len(v) == 1:
        return [f"desc = {key(c['n'], 'desc')}"]
    return (["first_valid = {"] + [f"\ttriggered_desc = {{ trigger = {{ {trigger} }} desc = {key(c['n'], f'desc_{i}')} }}" for i, (trigger, _) in enumerate(v[:-1], 1)]
            + [f"\tdesc = {key(c['n'], 'desc')}", "}"])


def own_texts(c):
    """The case's own texts: what does not depend on how it is heard."""
    n, v = c["n"], desc_variants(c)
    t = {key(n, "title"): c["title"], key(n, "desc"): v[-1][1]}
    t |= {key(n, f"desc_{i}"): text for i, (_, text) in enumerate(v[:-1], 1)}
    for k, a in enumerate(c["answers"], 1):
        if NAME not in a["line"]:  # Such a line stands on a button, where a name must not link: <n>_<k>_label.
            t[key(n, f"answer_{k}")] = a["line"]
        t[key(n, f"verdict_{k}")] = "Verdict: " + VERDICTS[n][k - 1]
        if a.get("note"):
            t[key(n, f"note_{k}")] = a["note"]
    return t | c.get("loc", {})


def extras(c):
    """The lines that name whoever else is in the case, for each of its screens."""
    return [f"involved_activity.var:kehillah_din_cast_{x} ?= {{ save_scope_as = kbd_{x} }}" for x in c.get("extras", [])]


def heard_flag(n):
    return HEARD.get(n, f"kehillah_din_case{n}")


def needs(c):
    """The trigger lines of its place in the draw."""
    n = c["n"]
    return (["kehillah_has_dispute_candidates_trigger = yes"] * (n not in NO_DISPUTANTS) + [f"kehillah_din_{who}_case_trigger = yes" for who, ns in TRADITIONS.items() if n in ns]
            + NEEDS.get(n, []) + c.get("draw", []))
