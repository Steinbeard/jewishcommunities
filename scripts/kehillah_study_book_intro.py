"""The first reading of a book (kehillah_study_torah.0002): what it is about, and what it does.

2026-12-23 (Daniel, trying Emunot ve-Deot: "it felt like it was missing one line about what the
book is about and one line about what it can do mechanically in game").

  kehillah_study_about_<work>       under the title: what the book is (the library's own line)
  kehillah_study_gives_<work>       what reading it does: the way of reading and the tenets it
                                    teaches, and the texts it helps with
  kehillah_study_gives_core_<work>  the same for a core text of the reader's rite, which can be
                                    studied for depth. Any book can be core in some rite (Targum
                                    Onkelos in Sepharad), so every book has one, and "-" (a book
                                    written in play) too. Until 2026-12-27 only the texts every rite
                                    shares had one, and the others showed the raw key.

Everything here is read from what the book really does: its reading (PRIMARY, less NO_TEACH), the
tenets its generated effect teaches, and its study bonuses (kehillah_book_forms). The amounts stay in
the hover on "helps me study", the library card's own text (kehillah_book_gives_<work>). A way or a
tenet the reader already has is marked, since the book adds nothing there. Each gives text opens with
its own paragraph break, so a book with nothing to say leaves no gap.
"""
import json
import re
from pathlib import Path

import kehillah_book_forms as forms
from kehillah_din_topics import court_line
from kehillah_reading_read import tenet_link
from kehillah_reading_traditions import FAMILY, NO_TEACH, PRIMARY

ROOT = Path(__file__).resolve().parents[1]
LOC = "localization/english/kehillah_study_book_intro_generated_l_english.yml"
CUSTOM = "common/customizable_localization/kehillah_study_book_intro_generated_custom_loc.txt"
TENET_EFFECTS = "common/scripted_effects/kehillah_library_study_generated_effects.txt"

# Where the library's line names the book but not its subject. Used for the historical book only: one
# written in play by somebody else keeps the library's line, which names its author.
ABOUT = {
    "work_emunot_vedeot": "Saadia Gaon defends Jewish belief by reason: creation, revelation, human choice "
                          "and the world to come.",
}

# What each way of reading is learned for (kehillah_reading_traditions.WAY_CELLS). Pesak is also taught
# by Karaite codes, and Tradition by Samaritan and Priestly books, so neither names the Talmud.
READS = {
    "pshat": "Scripture", "midrash": "Scripture", "remez": "Scripture", "esoteric": "Scripture",
    "iyyun": "the Talmud", "aggadah": "the Talmud", "pesak": "books of law", "tradition": "inherited law",
    "philosophy": "books of thought", "mysticism": "books of thought",
    "devotion": "Scripture and books of thought",
}

# A form that trains the reader (kehillah_book_forms.TRAITS).
TRAINS = {"mysticism": "a mystic", "poetry": "a poet", "science": "a physician"}

# Effects of single books (kehillah_book_read_extras_effects.txt, kehillah_book_forms.gives_lines).
EXTRA = {
    "work_iggeret_rav_sherira": "The Gaon and the Exilarch think better of those who read it.",
    "work_josephus_jewish_war": "Learned Christians at my lord's court think better of those who read it.",
    "work_sefer_haberit": "The head of our faith and the rabbis of my court think better of those who read it.",
    "work_sefer_haqabbalah": "Rabbanite rabbis think better of those who read it, and my reviews of Karaite "
                             "books will carry more weight.",
    "work_toldot_yeshu": "Its readers have answers ready when a priest comes to argue, but under a Christian "
                         "lord, owning it makes an accusation likelier.",
    "work_cochin_copper_plates": "It helps my Shtadlan win a better charter.",
}


def taught_tenets(root):
    """Work -> the tenets its first successful reading teaches."""
    text = (root / TENET_EFFECTS).read_text(encoding="utf-8-sig")
    out = {work: re.findall(r"TENET = (\w+)", body) for work, body in
           re.findall(r"^kehillah_sefer_work_tenets_(work_\w+?)_effect = \{\n(.*?)^\}", text, re.M | re.S)}
    for work in out:
        for line in forms.read_reward_lines(work):
            out[work] += re.findall(r"TENET = (\w+)", line)
    return out


def teaches(work):
    """The way of reading a book teaches where it is not a core text."""
    if work in NO_TEACH:
        return None
    if work in PRIMARY:
        return PRIMARY[work]
    return "iyyun" if work.startswith(("work_bavli_", "work_yerushalmi_")) else None


def way(method):
    return f"[kehillah_reading_{method}|E]"


def known_way(method):
    return f"{way(method)}[GetPlayer.Custom('KehillahStudyWayKnown_{method}')]"


def reads(method):
    return f"read {READS[method]} through {known_way(method)}"


def tenets_text(tenets):
    names = [f"{tenet_link(t)}[GetPlayer.Custom('KehillahStudyTenetKnown_{t}')]" for t in tenets]
    return ("the tenet " if len(names) == 1 else "the tenets ") + forms.name_list(names)


def helps_text(work):
    """The texts whose study the book helps, and by which ways: one phrase per kind of help."""
    by_ways = {}
    for targets, readings in forms.COMMENTARY.get(work, ()):
        by_ways.setdefault(tuple(readings), []).extend(targets)  # sizes differ only in the hover
    parts = [f"{forms.target_names(targets)} through {forms.name_list([way(m) for m in ways])}"
             for ways, targets in by_ways.items()]
    family = forms.FAMILY.get(work, {})
    if family:
        parts.append(f"every core text through {forms.name_list([way(m) for m in family])}")
    if forms.FORMS.get(work) == "grammar":
        parts.append("every Hebrew book")
    return forms.name_list(parts) if parts else ""


def hover(work, words):
    return f"#tooltip:kehillah_book_gives_{work} #L {words}#!#!"


def paragraph(sentences):
    return "\\n\\n" + " ".join(sentences) if sentences else ""


def gives_text(work, tenets, court):
    method, out = teaches(work), []
    if method and tenets:
        out.append(f"It can teach me to {reads(method)}, and {tenets_text(tenets)}.")
    elif method:
        out.append(f"It can teach me to {reads(method)}.")
    elif tenets:
        out.append(f"It can teach me {tenets_text(tenets)}.")
    if forms.FORMS.get(work) in TRAINS:
        out.append(f"Reading it trains me as {TRAINS[forms.FORMS[work]]}.")
    if work in EXTRA:
        out.append(EXTRA[work])
    helps = helps_text(work)
    if helps:
        out.append(f"Once read, it {hover(work, 'helps me study')} {helps}.")
    elif court:
        out.append(f"I can {hover(work, 'cite it at court')}.")
    return paragraph(out)


def rite_core_text(work, methods, tenets, court):
    """A book that only some rites hold as core: what it gives anyone, then its own study."""
    names = [f"{way(m)}[GetPlayer.Custom('KehillahStudyWayClosed_{m}')]" for m in methods]
    study = f" Once I know it, I can study it further through {forms.name_list(names)}." if names else ""
    given = gives_text(work, tenets, court)
    return given + study if given else paragraph([study.strip()] if study else [])


def core_text(work, methods, tenets, court):
    names = [f"{way(m)}[GetPlayer.Custom('KehillahStudyWayClosed_{m}')]" for m in methods]
    out = [f"Once I know it, I can study it through {forms.name_list(names)}."]
    if tenets:
        out.append(f"It can teach me {tenets_text(tenets)}.")
    helps = helps_text(work)
    if helps:
        out.append(f"It also {hover(work, 'helps me study')} {helps}.")
    if court:
        out.append(f"I can {hover(work, 'cite it at court')}.")
    return paragraph(out)


def mark(name, trigger, key):
    return [f"{name} = {{", "\ttype = character", f"\ttext = {{ trigger = {{ {trigger} }} localization_key = {key} }}",
            "\ttext = { fallback = yes localization_key = KEHILLAH_STUDY_EMPTY }", "}"]


def generate(root=ROOT):
    from kehillah_mastery_methods import METHODS
    from kehillah_track_chance import track_profiles
    root = Path(root)
    data = json.loads((root / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8-sig"))
    works, order = data["works"], data["order"]
    tenets, tracks = taught_tenets(root), track_profiles(root, METHODS)
    core_ways = {m for work in order for m in tracks.get(work, ())}

    loc = ["l_english:", " # GENERATED by scripts/kehillah_study_book_intro.py -- edit the generator, not this file.",
           " KEHILLAH_STUDY_ABOUT:0 \"\\n#weak [Localize(Concatenate('kehillah_study_about_', "
           "GetPlayer.MakeScope.Var('kehillah_study_current_work').GetFlagName))]#!\"",
           " KEHILLAH_STUDY_GIVES:0 \"[Localize(Concatenate('kehillah_study_gives_', "
           "GetPlayer.MakeScope.Var('kehillah_study_current_work').GetFlagName))]\"",
           " KEHILLAH_STUDY_GIVES_CORE:0 \"[Localize(Concatenate('kehillah_study_gives_core_', "
           "GetPlayer.MakeScope.Var('kehillah_study_current_work').GetFlagName))]\"",
           ' KEHILLAH_STUDY_MARK_KNOWN:0 " #weak (known)#!"',
           ' KEHILLAH_STUDY_MARK_CLOSED:0 " #weak (not open to me yet)#!"']
    custom = ["# GENERATED by scripts/kehillah_study_book_intro.py -- edit the generator, not this file.",
              "# The first reading of a book: what it is about, and what the reader already has of what it teaches."]
    custom += mark("KehillahStudyOpeningAbout", "kehillah_current_first_read_trigger = yes", "KEHILLAH_STUDY_ABOUT")
    for work, line in ABOUT.items():
        loc.append(f' kehillah_study_about_{work}_historical:0 "{line}"')
        custom += [f"KehillahStudyAbout_{work} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ exists = global_var:kehillah_wk_{work}_author }} localization_key = kehillah_lib_desc_{work} }}",
                   f"\ttext = {{ fallback = yes localization_key = kehillah_study_about_{work}_historical }}", "}"]
    for method in FAMILY:
        custom += mark(f"KehillahStudyWayKnown_{method}", f"kehillah_reading_known_{method}_trigger = yes",
                       "KEHILLAH_STUDY_MARK_KNOWN")
        if method in core_ways:
            custom += mark(f"KehillahStudyWayClosed_{method}", f"NOT = {{ kehillah_reading_known_{method}_trigger = yes }}",
                           "KEHILLAH_STUDY_MARK_CLOSED")
        loc.append(f' kehillah_study_gives_authored_{method}:0 "\\n\\nIt can teach me to {reads(method)}."')
    for tenet in sorted({t for work in order for t in tenets.get(work, ())}):
        custom += mark(f"KehillahStudyTenetKnown_{tenet}", f"knows_tenet = {tenet}", "KEHILLAH_STUDY_MARK_KNOWN")
    # A book written in the campaign carries its author's way of reading, found by the event's preview.
    custom += ["KehillahStudyGivesAuthored = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_reading_preview_default ?= {number} }} "
               f"localization_key = kehillah_study_gives_authored_{method} }}" for method, (number, _label) in METHODS.items()]
    custom += ["\ttext = { fallback = yes localization_key = KEHILLAH_STUDY_EMPTY }", "}"]

    for work in order:
        about = f"[GetPlayer.Custom('KehillahStudyAbout_{work}')]" if work in ABOUT else f"$kehillah_lib_desc_{work}$"
        court = bool(court_line(work, works[work]))
        gives = ("[GetPlayer.Custom('KehillahStudyGivesAuthored')]" if work.startswith("work_authored_")
                 else gives_text(work, tenets.get(work, []), court))
        loc += [f' kehillah_study_about_{work}:0 "{about}"', f' kehillah_study_gives_{work}:0 "{gives}"']
        if work.startswith("work_authored_"):
            core = gives
        elif forms.is_target(work):
            core = core_text(work, tracks[work], tenets.get(work, []), court)
        else:
            core = rite_core_text(work, tracks.get(work, ()), tenets.get(work, []), court)
        loc.append(f' kehillah_study_gives_core_{work}:0 "{core}"')
    for rel, lines in ((LOC, loc), (CUSTOM, custom)):
        (root / rel).write_bytes(("\ufeff" + "\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    generate()
