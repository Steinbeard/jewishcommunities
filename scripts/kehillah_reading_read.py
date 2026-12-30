"""The Read event (docs/spec/2026-12-14-study-rework.md, stage 2).

A first Read of a book below Foundational in the reader's rite offers the reading it
teaches (Decisions, "Reading a book"; H). A player sees kehillah_reading_read.0001:
  - persuaded: he learns the reading, and its track opens on the core texts;
  - persuaded, taking a tenet that favours it (one option per tenet he could take);
  - reading it to answer it (no reward yet: spec G, "reading against the grain");
  - closing the book.
Where the rite's tradition rejects the reading, "persuaded" is an act against the rite
(kehillah_reading_defy_by_id_effect), with its costs in the option. A reread offers it again. The AI is persuaded on a roll (kehillah_read_ai_persuaded_chance).

kehillah_reading_read.0002 offers Religious Scholar to a lay reader who finishes a book
Authoritative or higher in his rite (B1).

kehillah_reading_read.0003 (stage 4, H): finishing a course under his rebbe, where the rebbe is
(kehillah_depth_rebbe_is_here_trigger), a student may learn the rebbe's strongest reading that
is not yet open to him: the one he has gone deepest in across the core texts
(kehillah_reading_strength_<m>). Same options as the Read event. One offer every few years
(kehillah_teach_offer_cd).

2026-12-29 (Daniel): at the end of a course the first of these is asked in the completion event
(kehillah_study_torah.0001, whose options are written here between its GENERATED marks), and the
other two follow it one at a time (kehillah_study_result_effects.txt).

Generated into events/kehillah_reading_read_generated_events.txt; its effects, triggers,
custom loc and loc go into the mastery-methods generated files with the rest.
"""
import os

from kehillah_reading_traditions import FAVOURED_BY

EVENTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "events", "kehillah_reading_read_generated_events.txt")
RESULT = os.path.join(os.path.dirname(EVENTS), "kehillah_study_torah_events.txt")
BEGIN = "\t# BEGIN GENERATED (scripts/kehillah_reading_read.py)\n"
END = "\t# END GENERATED\n"


def tenets_in_order():
    out = []
    for tenets in FAVOURED_BY.values():
        for tenet in tenets:
            if tenet not in out:
                out.append(tenet)
    return out


def tenet_link(tenet):
    # 1.21: tenets are tenet types, not doctrines (GetDoctrine printed a blank, live run 2026-12-15).
    return f"[GetTenetType('{tenet}').GetName( GetPlayer.GetRite )]"


def write_read_event(methods, order, triggers, effects, loc, custom):
    ids = {method: number for method, (number, _) in methods.items()}

    # ---- Reader scope: is the offered reading opposed? (kehillah_reading_know_by_id_effect
    # is generated with the notices, scripts/kehillah_reading_traditions.py.) ----
    # The teacher's offer (.0003) keeps its own variables (kehillah_teach_offer), so that a
    # book's offer and a rebbe's from the same course never overwrite each other.
    for name, var, what in (("kehillah_read_offer_opposed_trigger", "kehillah_read_offer", "the Read event"),
                            ("kehillah_teach_offer_opposed_trigger", "kehillah_teach_offer", "his rebbe")):
        triggers += ["", f"# Reader scope: the rite rejects the reading {what} offers.", f"{name} = {{", "\tOR = {"]
        triggers += [f"\t\tAND = {{ var:{var} ?= {number} rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }}"
                     for method, number in ids.items()]
        triggers += ["\t}", "}"]

    # ---- Custom loc: the offered reading and book ----
    custom += ["KehillahReadOfferReading = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_read_offer ?= {number} }} localization_key = kehillah_reading_name_{method} }}"
               for method, number in ids.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}",
               "KehillahTeachOfferReading = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_teach_offer ?= {number} }} localization_key = kehillah_reading_name_{method} }}"
               for method, number in ids.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}",
               "KehillahReadOfferWork = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_read_offer_work ?= flag:{key} }} localization_key = kehillah_lib_name_{key} }}"
               for key in order]
    custom += ["\ttext = { fallback = yes localization_key = KEHILLAH_LIB_COMMISSION_UNKNOWN_WORK }", "}"]

    reading = "#V [GetPlayer.Custom('KehillahReadOfferReading')]#!"
    work = "#EMP [GetPlayer.Custom('KehillahReadOfferWork')]#!"
    teach = "#V [GetPlayer.Custom('KehillahTeachOfferReading')]#!"
    loc += [
        ' kehillah_reading_read.0001.t:0 "A Way of Reading"',
        f' kehillah_reading_read.0001.desc:0 "You come to the end of {work}. Its pages read the text by way of {reading}, and that way of reading stays with you after the book is closed."',
        ' kehillah_reading_read.0001.opposed:0 "\\n\\nBut my rite rejects this way of reading, and its members do not study by it."',
        ' kehillah_reading_read.0001.defy:0 "It is true, whatever our teachers say."',
        ' kehillah_reading_read.0003.defy:0 "I will study this way, and answer for it."',
        ' kehillah_reading_read.0001.a:0 "Its way of reading has taken hold of me."',
        ' kehillah_reading_read.0001.b:0 "I read it through, to answer it."',
        ' kehillah_reading_read.0001.c:0 "I close the book."',
        f' kehillah_reading_read_learn_tt:0 "You learn a new [kehillah_reading|E], {reading}, and can study the core texts through it."',
        f' kehillah_reading_read_favour_tt:0 "With this [personal_tenet|E], {reading} is a favoured [kehillah_reading|E] for you."',
        ' kehillah_reading_read.0002.t:0 "A Scholar\'s Life"',
        ' kehillah_reading_read.0002.desc:0 "The book you have just finished is one your rite holds among its highest, and you read it as the learned do. No yeshiva has ordained you, but the study has made you a scholar all the same."',
        ' kehillah_reading_read.0002.a:0 "I will give my days to learning."',
        ' kehillah_reading_read.0002.b:0 "It was one book. My life lies elsewhere."',
        # 2026-12-15 (Daniel): no "rebbe" in player text; a teacher passes on a method, not his depth.
        ' kehillah_reading_read.0003.t:0 "A Method of Study"',
        f' kehillah_reading_read.0003.desc:0 "Through the course under [kehillah_read_rebbe.GetTitledFirstName], the discussion kept turning to {teach}, the way of reading [kehillah_read_rebbe.GetFirstName] has given the most years to. By now you know how it works: what it asks of a verse, and what it finds there."',
        f' kehillah_reading_teach_learn_tt:0 "You learn a new [kehillah_reading|E], {teach}, and can study the core texts through it."',
        f' kehillah_reading_teach_favour_tt:0 "With this [personal_tenet|E], {teach} is a favoured [kehillah_reading|E] for you."',
        ' kehillah_reading_read.0003.a:0 "I will study this way myself."',
        ' kehillah_reading_read.0003.b:0 "I learned it well enough to argue against it."',
        ' kehillah_reading_read.0003.c:0 "It is not my way."',
    ]

    # ---- Stage 4 (H): the rebbe's strongest reading not yet open to the student ----
    effects += ["", "# Reader scope, after a successful course (kehillah_library_effects.txt). His rebbe, where",
                "# the rebbe is, may teach him the reading the rebbe has gone deepest in that is not yet open",
                "# to him (study rework H, stage 4). Only a player is offered one his rite rejects.",
                "kehillah_reading_teacher_offer_effect = {",
                "\tsave_temporary_scope_as = kehillah_reading_student",
                "\tif = {",
                "\t\tlimit = {",
                "\t\t\tNOT = { has_variable = kehillah_teach_offer_cd }",
                "\t\t\tany_relation = { type = kehillah_rebbe kehillah_depth_rebbe_is_here_trigger = yes }",
                "\t\t}",
                "\t\trandom_relation = { type = kehillah_rebbe limit = { kehillah_depth_rebbe_is_here_trigger = yes } save_temporary_scope_as = kehillah_teach_rebbe }",
                "\t\tset_variable = { name = kehillah_teach_best value = 0 }",
                "\t\tset_variable = { name = kehillah_teach_pick value = 0 }"]
    for method, number in ids.items():
        effects += ["\t\tscope:kehillah_teach_rebbe = {",
                    f"\t\t\tsave_temporary_scope_value_as = {{ name = kehillah_teach_strength value = kehillah_reading_strength_{method} }}",
                    "\t\t}",
                    "\t\tif = {",
                    f"\t\t\tlimit = {{ scope:kehillah_teach_strength > var:kehillah_teach_best kehillah_reading_known_{method}_trigger = no "
                    # 2026-12-21: a player may be offered one his rite forbids.
                    f"OR = {{ is_ai = no NOT = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }} }} }}",
                    "\t\t\tset_variable = { name = kehillah_teach_best value = scope:kehillah_teach_strength }",
                    f"\t\t\tset_variable = {{ name = kehillah_teach_pick value = {number} }}",
                    "\t\t}"]
    effects += ["\t\tif = {",
                "\t\t\tlimit = { var:kehillah_teach_pick > 0 }",
                "\t\t\tset_variable = { name = kehillah_teach_offer_cd value = yes years = 3 }",
                "\t\t\tif = {",
                "\t\t\t\tlimit = { is_ai = no }",
                "\t\t\t\tset_variable = { name = kehillah_teach_offer value = var:kehillah_teach_pick }",
                "\t\t\t\tset_variable = { name = kehillah_teach_teacher value = scope:kehillah_teach_rebbe }",
                "\t\t\t\tif = {",
                "\t\t\t\t\tlimit = { has_variable = kehillah_study_result_open }",
                "\t\t\t\t\tset_variable = kehillah_study_teacher_in_result",
                "\t\t\t\t}",
                "\t\t\t\telse = { trigger_event = { id = kehillah_reading_read.0003 days = 1 } }",
                "\t\t\t}",
                "\t\t\telse = {",
                "\t\t\t\trandom = { chance = kehillah_read_ai_persuaded_chance kehillah_reading_know_by_id_effect = { ID = var:kehillah_teach_pick } }",
                "\t\t\t}",
                "\t\t}",
                "\t\tremove_variable = kehillah_teach_best",
                "\t\tremove_variable = kehillah_teach_pick",
                "\t}",
                "}"]


    ev = ["﻿namespace = kehillah_reading_read", "",
          "# GENERATED by scripts/kehillah_reading_read.py -- edit the generator, not this file.",
          "# The Read event and the Religious Scholar offer (docs/spec/2026-12-14-study-rework.md, stage 2).", "",
          "# A player's Read of a book below Foundational in his rite, whose reading he has not learned.",
          "# Set by kehillah_reading_read_offer_effect: var:kehillah_read_offer (reading id) and",
          "# var:kehillah_read_offer_work (the book).",
          "kehillah_reading_read.0001 = {", "\ttype = character_event", "\ttitle = kehillah_reading_read.0001.t",
          "\tdesc = {", "\t\tdesc = kehillah_reading_read.0001.desc",
          "\t\ttriggered_desc = { trigger = { kehillah_read_offer_opposed_trigger = yes } desc = kehillah_reading_read.0001.opposed }",
          "\t}", "\ttheme = learning", "\tleft_portrait = { character = root animation = thinking }",
          "\ttrigger = { has_variable = kehillah_read_offer has_variable = kehillah_read_offer_work }", "",
          "\toption = {", "\t\tname = kehillah_reading_read.0001.a",
          "\t\ttrigger = { kehillah_read_offer_opposed_trigger = no }",
          "\t\tkehillah_reading_know_by_id_effect = { ID = var:kehillah_read_offer }",
          "\t\tkehillah_reading_note_source_effect = { ID = var:kehillah_read_offer KIND = book SOURCE = var:kehillah_read_offer_work }",
          "\t\tcustom_tooltip = kehillah_reading_read_learn_tt", "\t}",
          "\toption = {", "\t\tname = kehillah_reading_read.0001.defy",
          "\t\ttrigger = { kehillah_read_offer_opposed_trigger = yes }",
          "\t\tcustom_tooltip = kehillah_reading_read_learn_tt",
          "\t\tkehillah_reading_defy_by_id_effect = { ID = var:kehillah_read_offer }",
          "\t\tkehillah_reading_note_source_effect = { ID = var:kehillah_read_offer KIND = book SOURCE = var:kehillah_read_offer_work }",
          "\t}"]
    def tenet_options(var="kehillah_read_offer", kind="read"):
        out = []
        for tenet in tenets_in_order():
            readings = [m for m, ts in FAVOURED_BY.items() if tenet in ts]
            offered = " ".join(f"var:{var} = {ids[m]}" for m in readings)
            offered = offered if len(readings) == 1 else f"OR = {{ {offered} }}"
            out += ["\toption = {", f"\t\tname = kehillah_reading_read.{'0001' if kind == 'read' else '0003'}.{tenet}",
                    "\t\ttrigger = {", f"\t\t\tkehillah_{kind}_offer_opposed_trigger = no", f"\t\t\t{offered}",
                    "\t\t\tis_playable_character = yes", f"\t\t\tNOT = {{ has_personal_tenet = {tenet} }}",
                    f"\t\t\tNOT = {{ rite ?= {{ rite_has_tenet = {tenet} }} }}", "\t\t}",
                    f"\t\tkehillah_reading_know_by_id_effect = {{ ID = var:{var} }}",
                    f"\t\tkehillah_reading_note_source_effect = {{ ID = var:{var} KIND = {'book' if kind == 'read' else 'teacher'} SOURCE = {'var:kehillah_read_offer_work' if kind == 'read' else 'scope:kehillah_read_rebbe'} }}",
                    f"\t\tcustom_tooltip = kehillah_reading_{kind}_learn_tt",
                    f"\t\tif = {{ limit = {{ NOT = {{ knows_tenet = {tenet} }} }} add_known_tenet = {tenet} }}",
                    f"\t\tkehillah_minds_adopt_tenet_effect = {{ TENET = tenet:{tenet} }}",
                    f"\t\tcustom_tooltip = kehillah_reading_{kind}_favour_tt", "\t}"]
        return out

    for tenet in tenets_in_order():
        loc += [f' kehillah_reading_read.0001.{tenet}:0 "It has taken hold of me, and I will live by {tenet_link(tenet)}."',
                f' kehillah_reading_read.0003.{tenet}:0 "I will study this way, and live by {tenet_link(tenet)}."']
    ev += tenet_options()
    ev += ["\toption = { name = kehillah_reading_read.0001.b }",
           "\toption = { name = kehillah_reading_read.0001.c }", "",
           "\tafter = {", "\t\tremove_variable = kehillah_read_offer", "\t\tremove_variable = kehillah_read_offer_work", "\t}", "}", "",
           "# A player who is neither a rabbi nor a Religious Scholar finishes a book Authoritative",
           "# or higher in his rite (B1). If he later takes semicha, ordination absorbs the trait.",
           "kehillah_reading_read.0002 = {", "\ttype = character_event", "\twindow = big_event_window", "\ttitle = kehillah_reading_read.0002.t",
           "\tdesc = kehillah_reading_read.0002.desc", "\ttheme = learning",
           "\tleft_portrait = { character = root animation = thinking }",
           "\ttrigger = { NOT = { has_trait = lifestyle_scholar } NOT = { has_trait = kehillah_rabbi_trait } }",
           "\toption = { name = kehillah_reading_read.0002.a add_trait = lifestyle_scholar }",
           "\toption = { name = kehillah_reading_read.0002.b }", "",
           "\tafter = { kehillah_study_result_follow_effect = yes }", "}", "",
           "# Stage 4 (H): a course finished under his rebbe. Set by kehillah_reading_teacher_offer_effect:",
           "# var:kehillah_teach_offer (reading id) and var:kehillah_teach_teacher (the rebbe).",
           "kehillah_reading_read.0003 = {", "\ttype = character_event", "\twindow = big_event_window", "\ttitle = kehillah_reading_read.0003.t",
           "\tdesc = {", "\t\tdesc = kehillah_reading_read.0003.desc",
           "\t\ttriggered_desc = { trigger = { kehillah_teach_offer_opposed_trigger = yes } desc = kehillah_reading_read.0001.opposed }",
           "\t}", "\ttheme = learning", "\tleft_portrait = { character = root animation = thinking }",
           "\tright_portrait = { character = scope:kehillah_read_rebbe animation = personality_rational }",
           "\ttrigger = { has_variable = kehillah_teach_offer exists = var:kehillah_teach_teacher }",
           "\timmediate = { var:kehillah_teach_teacher = { save_scope_as = kehillah_read_rebbe } }", "",
           "\toption = {", "\t\tname = kehillah_reading_read.0003.a",
           "\t\ttrigger = { kehillah_teach_offer_opposed_trigger = no }",
           "\t\tkehillah_reading_know_by_id_effect = { ID = var:kehillah_teach_offer }",
           "\t\tkehillah_reading_note_source_effect = { ID = var:kehillah_teach_offer KIND = teacher SOURCE = scope:kehillah_read_rebbe }",
           "\t\tcustom_tooltip = kehillah_reading_teach_learn_tt", "\t}",
           "\toption = {", "\t\tname = kehillah_reading_read.0003.defy",
           "\t\ttrigger = { kehillah_teach_offer_opposed_trigger = yes }",
           "\t\tcustom_tooltip = kehillah_reading_teach_learn_tt",
           "\t\tkehillah_reading_defy_by_id_effect = { ID = var:kehillah_teach_offer }",
           "\t\tkehillah_reading_note_source_effect = { ID = var:kehillah_teach_offer KIND = teacher SOURCE = scope:kehillah_read_rebbe }",
           "\t}",
           *tenet_options("kehillah_teach_offer", "teach"),
           "\toption = { name = kehillah_reading_read.0003.b }",
           "\toption = { name = kehillah_reading_read.0003.c }", "",
           "\tafter = {", "\t\tremove_variable = kehillah_teach_offer", "\t\tremove_variable = kehillah_teach_teacher",
           "\t\tkehillah_study_result_follow_effect = yes", "\t}", "}", ""]
    with open(EVENTS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ev))
    write_result_options(ids)


def write_result_options(ids):
    """The answers to the reading a finished book offers, in the completion event."""
    def option(name, conditions, effect):
        return (f"\toption = {{\n\t\tname = kehillah_reading_read.0001.{name}\n\t\ttrigger = {{\n"
                + "".join(f"\t\t\t{c}\n" for c in ["kehillah_study_reading_offered_trigger = yes", *conditions])
                + "\t\t}\n" + "".join(f"\t\t{e}\n" for e in [*effect, "kehillah_study_result_acknowledge_effect = yes",
                                                              "kehillah_study_result_next_effect = yes"]) + "\t}\n")

    allowed, opposed = "kehillah_read_offer_opposed_trigger = no", "kehillah_read_offer_opposed_trigger = yes"
    out = option("a", [allowed], ["kehillah_study_take_reading_effect = yes"])
    out += option("defy", [opposed], [
        "custom_tooltip = kehillah_reading_read_learn_tt",
        "kehillah_reading_defy_by_id_effect = { ID = var:kehillah_read_offer }",
        "kehillah_reading_note_source_effect = { ID = var:kehillah_read_offer KIND = book SOURCE = var:kehillah_read_offer_work }"])
    for tenet in tenets_in_order():
        offered = [f"var:kehillah_read_offer = {ids[m]}" for m, ts in FAVOURED_BY.items() if tenet in ts]
        offered = offered[0] if len(offered) == 1 else f"OR = {{ {' '.join(offered)} }}"
        out += option(tenet, [allowed, offered, "is_playable_character = yes",
                              f"NOT = {{ has_personal_tenet = {tenet} }}",
                              f"NOT = {{ rite ?= {{ rite_has_tenet = {tenet} }} }}"],
                      [f"kehillah_study_take_reading_tenet_effect = {{ TENET = {tenet} }}"])
    out += option("b", [], [])
    with open(RESULT, encoding="utf-8", newline="") as f:
        text = f.read()
    end = "\r\n" if "\r\n" in text else "\n"
    text = text.replace("\r\n", "\n")
    head, rest = text.split(BEGIN)
    text = head + BEGIN + out + END + rest.split(END, 1)[1]
    with open(RESULT, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace("\n", end))
