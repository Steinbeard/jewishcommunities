"""The Ledger of Sefarim's Future Works page (2026-12-24; it was the Room to Write list).

Daniel: "Could you try improving room to write also? That name is a little weak and so is the
layout there. Maybe future works". The page is a grid of kinds of book, each with the number of
lasting works of that kind, and a card for the kind chosen: who has written one, what the player
still needs to write one, and the historical work it could be. No kind is ever full
(docs/spec/2026-12-24-books-as-objects-and-open-genres.md).

A work of thought argues for any tenet (section 7 of that spec), so those have a table of their own:
a row for each tenet the player or his rite holds, then for any other a lasting work argues for, and
a column for each form. The rows are the flags in the player's list kehillah_fw_tenets.

Who else has an inspiration (2026-12-29): every living scholar in the global list
kehillah_inspired_writers (scripts/kehillah_writing_sparks.py keeps it). A kind one of them has in mind
carries a grey quill, and its card lists them, the nearest to writing first.

What a book asks is not decided here: kehillah_spark_measure_effect (scripts/
kehillah_writing_sparks.py), which the Learning window's inspirations use, measures it.
scripts/kehillah_generate_ledger_view.py writes these lines into its own effects, scripted GUI and
localization files.
"""
import kehillah_writing_niches as N
import kehillah_writing_sparks as W
from kehillah_din_topics import DOMAINS, TOPICS

TOPIC_ROW = len(W.ROWS) + 1  # one line of this page's own: a book of law's two topics
ROWS = TOPIC_ROW
THOUGHT = list(N.THESES)
MINE = [s for s in W.SLOTS if s.startswith("hashkafa")]
VALUES = "common/script_values/kehillah_future_works_generated_values.txt"
SCRIPTURE = "Know the language of your Scripture"
RABBANITE = "Follow a Rabbanite rite"
# W.BASE_GATE in words, for one who does not pass it.
GATE_TEXT = {
    "torah": SCRIPTURE, "midrash": SCRIPTURE, "poetry": "Be a poet who knows the language of your Scripture", "grammar": SCRIPTURE,
    "chronicle": "Learning 12, and know the language of your Scripture", "talmud": f"{RABBANITE} and know Aramaic", "yerushalmi": "Know Aramaic",
    "law": RABBANITE, "responsa": f"{RABBANITE} and master a volume of the Talmud Bavli", "minhag": SCRIPTURE,
    "siddur": f"{RABBANITE} and know Hebrew", "tradition_history": "Follow a Rabbanite or Samaritan rite",
    "scriptural_law": "Follow a rite of the written Torah alone", "dialogue": SCRIPTURE, "systematic_dialogue": "Know Hebrew, Arabic or Greek",
    "mystical": SCRIPTURE, "disputation": SCRIPTURE, "translation": "Know Hebrew, and Greek or Arabic", "ethics": SCRIPTURE, "devotion": SCRIPTURE,
}
# Names on the page, where the row and the column do not say it.
NAMES = {
    "talmud_whole": "The whole Talmud", "t_work_mishnah_iyyun": "Novellae on the Mishnah", "law_code": "A code of the whole law",
    "law_mitzvot": "A book of the commandments", "poetry": "Sacred poems", "grammar": "The holy tongue", "chronicle": "A chronicle",
    "siddur": "An order of prayer", "minhag": "Customs", "tradition_history": "A chain of the sages", "translation": "A glossed translation",
    "scriptural_law": "Scripture's commandments", "responsa": "Responsa",
}
# How near another scholar is to writing: writing it, then how many of the lines it asks are unmet.
OTHER_STATES = ["Writing it now", "Ready to write it", "Needs one more thing", "Needs two more things", "Needs three more things"]
OTHER_MOST = len(OTHER_STATES) - 1
DOMAIN_TOPICS = {d: [t[0] for t in TOPICS if t[2] == d] for d in DOMAINS}


def portrait(niche):
    """The book pictured until a historical work is on offer: the text it reads, or one of its kind."""
    if niche in N.TRACKS:
        return N.TRACKS[niche][0]
    kind = N.NICHES[niche][0]
    return next((k for k, forms in W.PREFERRED.items() if forms[0] == kind), "none")


def topical(niche):
    """A book of law on a subject, or responsa: it covers two topics."""
    return N.NICHES[niche][0] in ("law", "responsa") and niche not in ("law_code", "law_mitzvot")


def measure(niche, i):
    form = N.NICHES[niche][0]
    work, track = ((N.TRACKS[niche][0], niche) if niche in N.TRACKS else ("talmud_whole", N.WHOLE_TRACK) if niche == "talmud_whole" else ("none", "none"))
    if niche in THOUGHT:
        return [f"{i}kehillah_future_measure_thought_effect = {{ FORM = {niche} }}"]
    out = [f"kehillah_future_measure_effect = {{ NICHE = {niche} FORM = {form} WORK = {work} TRACK = {track} }}"]
    if topical(niche):
        # The two topics are chosen with the inspiration; here, any two he commands.
        topics = DOMAIN_TOPICS.get(N.NICHES[niche][1])
        first = f"OR = {{ {' '.join(f'kehillah_spark_topic_ok_{t}_trigger = yes' for t in topics)} }} " if topics else ""
        out += [f"set_local_variable = {{ name = kehillah_out_l{TOPIC_ROW} value = flag:future_{niche} }}",
                f"set_local_variable = {{ name = kehillah_out_r{TOPIC_ROW} value = 0 }}",
                f"if = {{ limit = {{ {first}local_var:kehillah_future_topics >= 2 }} set_local_variable = {{ name = kehillah_out_r{TOPIC_ROW} value = 1 }} }}",
                "else = { change_local_variable = { name = kehillah_out_left add = 1 } }"]
    return [f"{i}{line}" for line in out]


def effects():
    topics = [t for ts in DOMAIN_TOPICS.values() for t in ts]
    out = ["", "# ---- Future Works (scripts/kehillah_generate_future_works.py) ----",
           "# Player scope. What a new book of kind $NICHE$ asks of him, on the kehillah_out_* locals.",
           "kehillah_future_measure_effect = {", "\tkehillah_spark_in_reset_effect = yes",
           "\tkehillah_future_measure_kind_effect = { NICHE = $NICHE$ FORM = $FORM$ WORK = $WORK$ TRACK = $TRACK$ }", "}",
           "# The same for a work of thought of kind $FORM$ that argues for scope:kehillah_tenet_asked, whose flag is",
           "# local_var:kehillah_tenet_flag.",
           "kehillah_future_measure_thought_effect = {", "\tkehillah_spark_in_reset_effect = yes",
           "\tset_local_variable = { name = kehillah_in_tenet value = local_var:kehillah_tenet_flag }",
           "\tset_local_variable = { name = kehillah_in_tenet_is value = scope:kehillah_tenet_asked }",
           "\tkehillah_future_measure_kind_effect = { NICHE = $FORM$ FORM = $FORM$ WORK = none TRACK = none }", "}",
           "kehillah_future_measure_kind_effect = {",
           "\tset_local_variable = { name = kehillah_in_niche value = flag:$NICHE$ }",
           "\tset_local_variable = { name = kehillah_in_form value = flag:$FORM$ }",
           "\tset_local_variable = { name = kehillah_in_work value = flag:$WORK$ }",
           "\tset_local_variable = { name = kehillah_in_track value = flag:$TRACK$ }",
           f"\tset_local_variable = {{ name = kehillah_out_r{TOPIC_ROW} value = -1 }}",
           f"\tset_local_variable = {{ name = kehillah_out_l{TOPIC_ROW} value = flag:none }}",
           "\tkehillah_spark_measure_effect = yes",
           "\tset_local_variable = { name = kehillah_out_may value = 0 }",
           "\tif = { limit = { kehillah_spark_can_hold_$FORM$_trigger = yes } set_local_variable = { name = kehillah_out_may value = 1 } }", "}",
           "# How many topics of law he commands.", "kehillah_future_count_topics_effect = {",
           "\tset_local_variable = { name = kehillah_future_topics value = 0 }"]
    out += [f"\tif = {{ limit = {{ kehillah_spark_topic_ok_{t}_trigger = yes }} change_local_variable = {{ name = kehillah_future_topics add = 1 }} }}" for t in topics] + ["}"]
    out += ["# Player scope, as the ledger opens. For every kind of book: its flag, whether he has an",
            "# inspiration for it (_held) and whether he already has all it asks (_ready).",
            "kehillah_future_open_effect = {", "\tkehillah_future_writers_effect = yes", "\tkehillah_future_count_topics_effect = yes",
            "\t# A choice from before 2026-12-25 has no tenet beside it.",
            "\tif = { limit = { has_variable = kehillah_future_pick NOT = { has_variable = kehillah_future_tenet } } remove_variable = kehillah_future_pick }",
            f"\tif = {{ limit = {{ NOT = {{ has_variable = kehillah_future_pick }} }} set_variable = {{ name = kehillah_future_pick value = flag:{next(iter(N.NICHES))} }} set_variable = {{ name = kehillah_future_tenet value = flag:none }} }}"]
    for n in N.NICHES:
        if n in THOUGHT:
            continue
        held = " ".join(f"var:kehillah_spark_{s}_niche ?= flag:{n}" for s in W.SLOTS)
        out += [f"\tset_variable = {{ name = kehillah_fw_{n} value = flag:{n} }}",
                f"\tremove_variable = kehillah_fw_held_{n}", f"\tremove_variable = kehillah_fw_ready_{n}",
                f"\tif = {{ limit = {{ OR = {{ {held} }} }} set_variable = kehillah_fw_held_{n} }}"]
        out += measure(n, "\t")
        out += [f"\tif = {{ limit = {{ local_var:kehillah_out_open = 1 local_var:kehillah_out_left = 0 local_var:kehillah_out_may = 1 }} set_variable = kehillah_fw_ready_{n} }}"]
        out += [f"\tif = {{ limit = {{ var:kehillah_future_pick = flag:{n} }} {keep(n)} }}"]
    out += ["\tkehillah_future_thought_open_effect = yes", "\tkehillah_future_others_open_effect = yes", "}", *thought_effects(), *others_effects(),
            "# Player scope, a kind just measured: keeps what its card shows.", "kehillah_future_keep_effect = {"]
    out += [f"\tset_variable = {{ name = kehillah_future_{c}{r} value = local_var:kehillah_out_{c}{r} }}" for r in range(1, ROWS + 1) for c in "rl"]
    out += [f"\tset_variable = {{ name = kehillah_future_{k} value = local_var:kehillah_out_{k} }}" for k in ("open", "shut", "left", "may", "could") + W.PROGRESS]
    out += ["\tif = {", "\t\tlimit = { NOT = { local_var:kehillah_out_could ?= flag:none } }",
            "\t\tset_variable = { name = kehillah_future_portrait value = local_var:kehillah_out_could }", "\t}",
            "\tkehillah_future_works_effect = yes", "\tkehillah_future_others_effect = yes", "}",
            "# Player scope, var:kehillah_future_pick = the kind chosen: the lasting works of that kind.",
            "kehillah_future_works_effect = {", "\tclear_variable_list = kehillah_future_works"]
    argued = lambda k: f"var:kehillah_future_tenet = flag:{W.HIST_TENET[k]} " if k in W.HIST_TENET else ""
    out += [f"\tif = {{ limit = {{ var:kehillah_future_pick = flag:{n} {argued(k)}has_global_variable = kehillah_wk_{k}_written }} "
            f"add_to_variable_list = {{ name = kehillah_future_works target = flag:{k} }} }}"
            for k, n in sorted(W.HIST_NICHE.items(), key=lambda kv: W.year(kv[0])) if n in N.NICHES]
    out += [f"\tif = {{ limit = {{ has_global_variable = kehillah_wk_{k}_written global_var:kehillah_wk_{k}_niche ?= var:kehillah_future_pick "
            f"trigger_if = {{ limit = {{ NOT = {{ var:kehillah_future_tenet = flag:none }} }} global_var:kehillah_wk_{k}_tenet ?= var:kehillah_future_tenet }} }} "
            f"add_to_variable_list = {{ name = kehillah_future_works target = flag:{k} }} }}" for k in W.AUTHORED]
    return out + ["}"]


def keep(n):
    """What the card says of kind n beyond what was measured: its picture, how many there are, whether he has an idea for it."""
    taken, held = ((f"kehillah_fw_n_{n}", f"is_target_in_variable_list = {{ name = kehillah_fw_held_{n} target = var:kehillah_future_tenet }}") if n in THOUGHT
                   else (f"kehillah_niche_taken_{n}", f"has_variable = kehillah_fw_held_{n}"))
    return (f"set_variable = {{ name = kehillah_future_portrait value = flag:{portrait(n)} }} set_variable = {{ name = kehillah_future_n value = {taken} }} "
            f"set_variable = {{ name = kehillah_future_held value = 0 }} if = {{ limit = {{ {held} }} set_variable = {{ name = kehillah_future_held value = 1 }} }} "
            "kehillah_future_keep_effect = yes")


def thought_effects():
    """The table of works of thought: its rows, and what each of a row's six cells says."""
    out = ["# Player scope. The table of works of thought.", "kehillah_future_thought_open_effect = {", "\tsave_temporary_scope_as = kehillah_fw_reader",
           "\tclear_variable_list = kehillah_fw_tenets", "\tclear_variable_list = kehillah_fw_own_tenets"]
    out += [f"\tclear_variable_map = kehillah_fw_n_{f} clear_variable_list = kehillah_fw_ready_{f} clear_variable_list = kehillah_fw_held_{f}" for f in THOUGHT]
    out += ["\tevery_personal_tenet = { kehillah_future_own_tenet_effect = yes }", "\trite ?= { every_rite_tenet = { status = core kehillah_future_own_tenet_effect = yes } }"]
    out += [f"\tif = {{ limit = {{ var:kehillah_spark_{s}_niche ?= flag:{f} has_variable = kehillah_spark_{s}_tenet_is }} kehillah_future_row_effect = {{ TENET = var:kehillah_spark_{s}_tenet }} "
            f"add_to_variable_list = {{ name = kehillah_fw_held_{f} target = var:kehillah_spark_{s}_tenet }} }}" for s in MINE for f in THOUGHT]
    out += [f"\tif = {{ limit = {{ has_global_variable = kehillah_wk_{k}_written }} kehillah_future_count_effect = {{ FORM = {n} TENET = flag:{W.HIST_TENET[k]} }} }}"
            for k, n in sorted(W.HIST_NICHE.items(), key=lambda kv: W.year(kv[0])) if n in THOUGHT]
    out += [f"\tif = {{ limit = {{ has_global_variable = kehillah_wk_{k}_tenet global_var:kehillah_wk_{k}_niche ?= flag:{f} }} "
            f"kehillah_future_count_effect = {{ FORM = {f} TENET = global_var:kehillah_wk_{k}_tenet }} }}" for k in W.AUTHORED for f in THOUGHT]
    out += [f"\tif = {{ limit = {{ var:kehillah_future_pick = flag:{f} }} {pick_thought(f)} }}" for f in THOUGHT] + ["}"]
    out += ["# Scope: a tenet the reader or his rite holds: a row of the table, near the top.", "kehillah_future_own_tenet_effect = {",
            "\tsave_temporary_scope_as = kehillah_tenet_asked", "\tkehillah_tenet_flag_effect = yes", "\tscope:kehillah_fw_reader = {", "\t\tif = {",
            "\t\t\tlimit = { NOT = { local_var:kehillah_tenet_flag = flag:none } NOT = { is_target_in_variable_list = { name = kehillah_fw_own_tenets target = local_var:kehillah_tenet_flag } } }",
            "\t\t\tadd_to_variable_list = { name = kehillah_fw_own_tenets target = local_var:kehillah_tenet_flag }",
            "\t\t\tkehillah_future_row_effect = { TENET = local_var:kehillah_tenet_flag }"]
    for f in THOUGHT:
        out += [f"\t\t\tkehillah_future_measure_thought_effect = {{ FORM = {f} }}",
                f"\t\t\tif = {{ limit = {{ local_var:kehillah_out_open = 1 local_var:kehillah_out_left = 0 local_var:kehillah_out_may = 1 }} "
                f"add_to_variable_list = {{ name = kehillah_fw_ready_{f} target = local_var:kehillah_tenet_flag }} }}"]
    out += ["\t\t}", "\t}", "}", "# Player scope. $TENET$, a flag, has a row.", "kehillah_future_row_effect = {",
            "\tif = { limit = { NOT = { is_target_in_variable_list = { name = kehillah_fw_tenets target = $TENET$ } } } add_to_variable_list = { name = kehillah_fw_tenets target = $TENET$ } }", "}",
            "# Player scope. One more lasting work of kind $FORM$ argues for $TENET$, a flag.", "kehillah_future_count_effect = {",
            "\tkehillah_future_row_effect = { TENET = $TENET$ }", "\t# save_scope_value_as refuses a flag read from a variable, so the flag itself is saved as a scope.",
            "\tset_local_variable = { name = kehillah_fw_tenet value = $TENET$ }", "\tlocal_var:kehillah_fw_tenet = { save_temporary_scope_as = kehillah_fw_row }",
            "\tset_local_variable = { name = kehillah_fw_n value = { value = kehillah_fw_n_$FORM$ add = 1 } }",
            "\tif = { limit = { kehillah_map_has_trigger = { MAP = kehillah_fw_n_$FORM$ KEY = scope:kehillah_fw_row } } remove_from_variable_map = { name = kehillah_fw_n_$FORM$ key = scope:kehillah_fw_row } }",
            "\tadd_to_variable_map = { name = kehillah_fw_n_$FORM$ key = scope:kehillah_fw_row value = local_var:kehillah_fw_n }", "}"]
    return out


def others_effects():
    """The other scholars who have an inspiration: the grid's grey quills, and the names on a card."""
    writer = "is_alive = yes is_jewish_character_trigger = yes NOT = { this = scope:kehillah_fw_reader } kehillah_has_any_spark_trigger = yes"
    listed = "is_target_in_global_variable_list = { name = kehillah_inspired_writers target = this }"
    out = ["# Drops the dead from the list of scholars with an inspiration. A game from before 2026-12-29 has no",
           "# list yet, so everyone alive is asked, once.",
           "kehillah_future_writers_effect = {",
           "\tif = {", "\t\tlimit = { NOT = { has_global_variable = kehillah_inspired_writers_found } }",
           "\t\tset_global_variable = { name = kehillah_inspired_writers_found value = yes }",
           "\t\tevery_living_character = {", f"\t\t\tlimit = {{ kehillah_has_any_spark_trigger = yes NOT = {{ {listed} }} }}",
           "\t\t\tadd_to_global_variable_list = { name = kehillah_inspired_writers target = this }", "\t\t}", "\t}",
           "\t# A list is not changed while it is being read.",
           "\tsave_temporary_scope_as = kehillah_fw_reader", "\tclear_variable_list = kehillah_fw_gone",
           "\tevery_in_global_list = {", "\t\tvariable = kehillah_inspired_writers", "\t\tlimit = { is_alive = no }",
           "\t\tscope:kehillah_fw_reader = { add_to_variable_list = { name = kehillah_fw_gone target = prev } }", "\t}",
           "\tevery_in_list = { variable = kehillah_fw_gone remove_list_global_variable = { name = kehillah_inspired_writers target = this } }",
           "\tclear_variable_list = kehillah_fw_gone", "}",
           "# Player scope, as the ledger opens: the kinds of book another scholar has an inspiration for. A work of",
           "# thought is a tenet's flag in its form's list, and the tenet has a row; any other kind has a variable.",
           "kehillah_future_others_open_effect = {", "\tsave_temporary_scope_as = kehillah_fw_reader", "\tclear_variable_list = kehillah_fw_others"]
    out += [f"\tclear_variable_list = kehillah_fw_others_{f}" for f in THOUGHT]
    out += ["\tevery_in_global_list = {", "\t\tvariable = kehillah_inspired_writers", f"\t\tlimit = {{ {writer} }}"]
    out += [f"\t\tkehillah_future_other_idea_effect = {{ S = {s} }}" for s in W.SLOTS if s not in MINE]
    out += [f"\t\tkehillah_future_other_thought_effect = {{ S = {s} }}" for s in MINE] + ["\t}"]
    for n in N.NICHES:
        if n not in THOUGHT:
            out += [f"\tremove_variable = kehillah_fw_others_{n}",
                    f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_fw_others target = flag:{n} }} }} set_variable = kehillah_fw_others_{n} }}"]
    out += ["}", "# Scope: another scholar. What he has in place $S$.", "kehillah_future_other_idea_effect = {", "\tif = {",
            "\t\tlimit = { has_variable = kehillah_spark_$S$_niche }",
            "\t\tset_local_variable = { name = kehillah_fw_idea value = var:kehillah_spark_$S$_niche }", "\t\tscope:kehillah_fw_reader = {",
            "\t\t\tif = { limit = { NOT = { is_target_in_variable_list = { name = kehillah_fw_others target = local_var:kehillah_fw_idea } } } add_to_variable_list = { name = kehillah_fw_others target = local_var:kehillah_fw_idea } }",
            "\t\t}", "\t}", "}", "kehillah_future_other_thought_effect = {", "\tif = {",
            "\t\tlimit = { has_variable = kehillah_spark_$S$_niche has_variable = kehillah_spark_$S$_tenet_is }",
            "\t\tset_local_variable = { name = kehillah_fw_idea value = var:kehillah_spark_$S$_niche }",
            "\t\tset_local_variable = { name = kehillah_fw_idea_tenet value = var:kehillah_spark_$S$_tenet }", "\t\tscope:kehillah_fw_reader = {"]
    out += [f"\t\t\tif = {{ limit = {{ local_var:kehillah_fw_idea = flag:{f} NOT = {{ is_target_in_variable_list = {{ name = kehillah_fw_others_{f} target = local_var:kehillah_fw_idea_tenet }} }} }} "
            f"kehillah_future_row_effect = {{ TENET = local_var:kehillah_fw_idea_tenet }} add_to_variable_list = {{ name = kehillah_fw_others_{f} target = local_var:kehillah_fw_idea_tenet }} }}" for f in THOUGHT]
    match = lambda s: (f"AND = {{ var:kehillah_spark_{s}_niche ?= local_var:kehillah_fw_pick "
                       f"OR = {{ local_var:kehillah_fw_pick_tenet = flag:none var:kehillah_spark_{s}_tenet ?= local_var:kehillah_fw_pick_tenet }} }}")
    out += ["\t\t}", "\t}", "}",
            "# Player scope, a kind just chosen: the other scholars who have an inspiration for one, the nearest to",
            "# writing first. It measures them, so nothing may read the kehillah_in_* and _out_* locals after it.",
            "kehillah_future_others_effect = {", "\tsave_temporary_scope_as = kehillah_fw_reader",
            "\tset_local_variable = { name = kehillah_fw_pick value = var:kehillah_future_pick }",
            "\tset_local_variable = { name = kehillah_fw_pick_tenet value = var:kehillah_future_tenet }",
            "\tclear_variable_list = kehillah_fw_found", "\tclear_variable_list = kehillah_future_others",
            "\tevery_in_global_list = {", "\t\tvariable = kehillah_inspired_writers", "\t\tlimit = {", f"\t\t\t{writer}",
            "\t\t\tOR = {", *(f"\t\t\t\t{match(s)}" for s in W.SLOTS), "\t\t\t}", "\t\t}",
            f"\t\tset_local_variable = {{ name = kehillah_fw_nearest value = {OTHER_MOST} }}"]
    out += [f"\t\tkehillah_future_other_state_effect = {{ S = {s} }}" for s in W.SLOTS]
    out += ["\t\tset_variable = { name = kehillah_fw_other_state value = local_var:kehillah_fw_nearest }",
            "\t\tscope:kehillah_fw_reader = { add_to_variable_list = { name = kehillah_fw_found target = prev } }", "\t}",
            "\tordered_in_list = {", "\t\tvariable = kehillah_fw_found", "\t\torder_by = { value = 0 subtract = var:kehillah_fw_other_state }",
            "\t\tmax = 1000", "\t\tcheck_range_bounds = no",
            "\t\tscope:kehillah_fw_reader = { add_to_variable_list = { name = kehillah_future_others target = prev } }", "\t}",
            "\tclear_variable_list = kehillah_fw_found", "}",
            "# Scope: another scholar. How near place $S$ is, if it is the kind chosen: 0 he is writing it, 1 he has all it",
            "# asks, 2 one thing is missing, and so on. A player's own places are left alone: measuring them can tell him so.",
            "kehillah_future_other_state_effect = {", "\tif = {", f"\t\tlimit = {{ {match('$S$')} }}",
            "\t\tif = { limit = { is_ai = yes } kehillah_spark_refresh_slot_effect = { S = $S$ } }",
            f"\t\tset_local_variable = {{ name = kehillah_fw_state value = {{ value = var:kehillah_spark_$S$_left add = 1 max = {OTHER_MOST} }} }}",
            "\t\tif = {", "\t\t\tlimit = {", "\t\t\t\tOR = {",
            "\t\t\t\t\tAND = { var:kehillah_writing_slot ?= flag:$S$ kehillah_writing_busy_trigger = yes }",
            "\t\t\t\t\tAND = { var:kehillah_inspired_sefer_slot ?= flag:$S$ inspiration ?= { has_inspiration_type = kehillah_sefer_inspiration exists = inspiration_sponsor } }",
            "\t\t\t\t}", "\t\t\t}", "\t\t\tset_local_variable = { name = kehillah_fw_state value = 0 }", "\t\t}",
            "\t\tif = { limit = { local_var:kehillah_fw_state < local_var:kehillah_fw_nearest } set_local_variable = { name = kehillah_fw_nearest value = local_var:kehillah_fw_state } }",
            "\t}", "}"]
    return out


def pick_thought(f, saved=False):
    """The card of kind f and the tenet in var:kehillah_future_tenet. saved: the window already gave scope:kehillah_fw_row."""
    return ("set_local_variable = { name = kehillah_tenet_flag value = var:kehillah_future_tenet } kehillah_tenet_of_flag_effect = yes "
            + ("" if saved else "var:kehillah_future_tenet = { save_temporary_scope_as = kehillah_fw_row } ") +
            f"kehillah_future_measure_thought_effect = {{ FORM = {f} }} {keep(f)}")


def values():
    """scope:kehillah_fw_row, the tenet's flag, is given by the table's row (gui/kehillah_sefarim_ledger.gui)."""
    out = ["# GENERATED by scripts/kehillah_generate_future_works.py. The Ledger's table of works of thought: root is",
           "# the player, scope:kehillah_fw_row the flag of the row's tenet.",
           "kehillah_fw_own = { value = 0 if = { limit = { is_target_in_variable_list = { name = kehillah_fw_own_tenets target = scope:kehillah_fw_row } } value = 1 } }"]
    for f in THOUGHT:
        out += [f"kehillah_fw_n_{f} = {{ value = 0 if = {{ limit = {{ kehillah_map_has_trigger = {{ MAP = kehillah_fw_n_{f} KEY = scope:kehillah_fw_row }} }} value = \"variable_map(kehillah_fw_n_{f}|scope:kehillah_fw_row)\" }} }}"]
        out += [f"kehillah_fw_{k}_{f} = {{ value = 0 if = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_fw_{k}_{f} target = scope:kehillah_fw_row }} }} value = 1 }} }}" for k in ("ready", "held", "others")]
    return out


def guis():
    out = ["", "# root = the player. Choosing a kind of book on the ledger's Future Works page."]
    for n in N.NICHES:
        if n in THOUGHT:
            out += [f"kehillah_future_pick_{n} = {{", "\tscope = character", "\tsaved_scopes = { kehillah_fw_row }", "\tis_shown = { always = yes }", "\teffect = {",
                    f"\t\tset_variable = {{ name = kehillah_future_pick value = flag:{n} }}", "\t\tset_variable = { name = kehillah_future_tenet value = scope:kehillah_fw_row }",
                    f"\t\t{pick_thought(n, saved=True)}", "\t}", "}"]
            continue
        out += [f"kehillah_future_pick_{n} = {{", "\tscope = character", "\tis_shown = { always = yes }", "\teffect = {",
                f"\t\tset_variable = {{ name = kehillah_future_pick value = flag:{n} }}", "\t\tset_variable = { name = kehillah_future_tenet value = flag:none }"]
        if topical(n):
            out.append("\t\tkehillah_future_count_topics_effect = yes")
        out += measure(n, "\t\t") + [f"\t\t{keep(n)}", "\t}", "}"]
    return out


def loc():
    pesak = "#V $kehillah_depth_name_2$#! in [kehillah_reading_pesak|E] on two topics"
    out = [" # Future Works (scripts/kehillah_generate_future_works.py)."]
    out += [f' KEHILLAH_FUTURE_OTHER_{i}:0 "{text}"' for i, text in enumerate(OTHER_STATES)]
    names = {**NAMES, **{f"law_{d}": f"$kehillah_fw_law_{d}$" for d in DOMAINS}}
    out += [f' kehillah_fw_name_{n}:0 "{name}"' for n, name in names.items()]
    for n, (form, detail) in N.NICHES.items():
        out += [f' kehillah_fw_text_{n}:0 "{N.TRACKS[n][0] if n in N.TRACKS else "none"}"', f' kehillah_fw_gate_{n}:0 "{GATE_TEXT[form]}"']
        if topical(n):
            out.append(f' kehillah_spark_row_future_{n}:0 "{pesak}' + (f', one of them in $kehillah_fw_law_{detail}$"' if detail else '"'))
    return out
