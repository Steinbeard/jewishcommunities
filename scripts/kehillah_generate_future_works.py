"""The Ledger of Sefarim's Future Works page (2026-12-24; it was the Room to Write list).

Daniel: "Could you try improving room to write also? That name is a little weak and so is the
layout there. Maybe future works". The page is a grid of kinds of book, each with places for three
lasting works, and a card for the kind chosen: who has written one, what the player still needs
to write one, and the historical work it could be.

What a book asks is not decided here: kehillah_spark_measure_effect (scripts/
kehillah_writing_sparks.py), which the Learning window's inspirations use, measures it.
scripts/kehillah_generate_ledger_view.py writes these lines into its own effects and GUI files.
"""
import kehillah_writing_niches as N
import kehillah_writing_sparks as W
from kehillah_din_topics import DOMAINS, TOPICS

ROWS = 5  # W.ROWS, and one of this page's own (a book of law's two topics)
DOMAIN_TOPICS = {d: [t[0] for t in TOPICS if t[2] == d] for d in DOMAINS}


def portrait(niche):
    """The book pictured until a historical work is on offer: the text it reads, or one of its kind."""
    if niche in N.TRACKS:
        return N.TRACKS[niche][0]
    kind = N.NICHES[niche][0]
    return next((k for k, forms in W.PREFERRED.items() if forms[0] == kind), "none")


def measure(niche, i):
    form = N.NICHES[niche][0]
    work, track = (N.TRACKS[niche][0], niche) if niche in N.TRACKS else ("none", "none")
    out = [f"kehillah_future_measure_effect = {{ NICHE = {niche} FORM = {form} WORK = {work} TRACK = {track} }}"]
    if form in ("law", "responsa") and niche != "law_code":
        # The two topics are chosen with the inspiration; here, any two he commands.
        topics = DOMAIN_TOPICS.get(N.NICHES[niche][1])
        first = f"OR = {{ {' '.join(f'kehillah_spark_topic_ok_{t}_trigger = yes' for t in topics)} }} " if topics else ""
        out += [f"set_local_variable = {{ name = kehillah_out_l5 value = flag:future_{niche} }}",
                "set_local_variable = { name = kehillah_out_r5 value = 0 }",
                f"if = {{ limit = {{ {first}local_var:kehillah_future_topics >= 2 }} set_local_variable = {{ name = kehillah_out_r5 value = 1 }} }}",
                "else = { change_local_variable = { name = kehillah_out_left add = 1 } }"]
    return [f"{i}{line}" for line in out]


def effects():
    topics = [t for ts in DOMAIN_TOPICS.values() for t in ts]
    out = ["", "# ---- Future Works (scripts/kehillah_generate_future_works.py) ----",
           "# Player scope. What a new book of kind $NICHE$ asks of him, on the kehillah_out_* locals.",
           "kehillah_future_measure_effect = {", "\tkehillah_spark_in_reset_effect = yes",
           "\tset_local_variable = { name = kehillah_in_niche value = flag:$NICHE$ }",
           "\tset_local_variable = { name = kehillah_in_form value = flag:$FORM$ }",
           "\tset_local_variable = { name = kehillah_in_work value = flag:$WORK$ }",
           "\tset_local_variable = { name = kehillah_in_track value = flag:$TRACK$ }",
           "\tset_local_variable = { name = kehillah_out_r5 value = -1 }",
           "\tset_local_variable = { name = kehillah_out_l5 value = flag:none }",
           "\tkehillah_spark_measure_effect = yes",
           "\tset_local_variable = { name = kehillah_out_may value = 0 }",
           "\tif = { limit = { kehillah_spark_can_hold_$FORM$_trigger = yes } set_local_variable = { name = kehillah_out_may value = 1 } }", "}",
           "# How many topics of law he commands.", "kehillah_future_count_topics_effect = {",
           "\tset_local_variable = { name = kehillah_future_topics value = 0 }"]
    out += [f"\tif = {{ limit = {{ kehillah_spark_topic_ok_{t}_trigger = yes }} change_local_variable = {{ name = kehillah_future_topics add = 1 }} }}" for t in topics] + ["}"]
    out += ["# Player scope, as the ledger opens. For every kind of book: its flag, whether he has an",
            "# inspiration for it (_held) and whether he already has all it asks (_ready).",
            "kehillah_future_open_effect = {", "\tkehillah_future_count_topics_effect = yes",
            f"\tif = {{ limit = {{ NOT = {{ has_variable = kehillah_future_pick }} }} set_variable = {{ name = kehillah_future_pick value = flag:{next(iter(N.NICHES))} }} }}"]
    for n in N.NICHES:
        held = " ".join(f"var:kehillah_spark_{s}_niche ?= flag:{n}" for s in W.SLOTS)
        out += [f"\tset_variable = {{ name = kehillah_fw_{n} value = flag:{n} }}",
                f"\tremove_variable = kehillah_fw_held_{n}", f"\tremove_variable = kehillah_fw_ready_{n}",
                f"\tif = {{ limit = {{ OR = {{ {held} }} }} set_variable = kehillah_fw_held_{n} }}"]
        out += measure(n, "\t")
        out += [f"\tif = {{ limit = {{ local_var:kehillah_out_open = 1 local_var:kehillah_out_left = 0 local_var:kehillah_out_may = 1 }} set_variable = kehillah_fw_ready_{n} }}"]
        out += [f"\tif = {{ limit = {{ var:kehillah_future_pick = flag:{n} }} set_variable = {{ name = kehillah_future_portrait value = flag:{portrait(n)} }} kehillah_future_keep_effect = yes }}"]
    out += ["}",
            "# Player scope, a kind just measured: keeps what its card shows.", "kehillah_future_keep_effect = {"]
    out += [f"\tset_variable = {{ name = kehillah_future_{c}{r} value = local_var:kehillah_out_{c}{r} }}" for r in range(1, ROWS + 1) for c in "rl"]
    out += [f"\tset_variable = {{ name = kehillah_future_{k} value = local_var:kehillah_out_{k} }}" for k in ("open", "left", "may", "could")]
    out += ["\tif = {", "\t\tlimit = { NOT = { local_var:kehillah_out_could ?= flag:none } }",
            "\t\tset_variable = { name = kehillah_future_portrait value = local_var:kehillah_out_could }", "\t}",
            "\tkehillah_future_works_effect = yes", "}",
            "# Player scope, var:kehillah_future_pick = the kind chosen: the lasting works of that kind.",
            "kehillah_future_works_effect = {", "\tclear_variable_list = kehillah_future_works"]
    out += [f"\tif = {{ limit = {{ var:kehillah_future_pick = flag:{n} has_global_variable = kehillah_wk_{k}_written }} "
            f"add_to_variable_list = {{ name = kehillah_future_works target = flag:{k} }} }}"
            for k, n in sorted(W.HIST_NICHE.items(), key=lambda kv: W.year(kv[0])) if n in N.NICHES]
    out += [f"\tif = {{ limit = {{ has_global_variable = kehillah_wk_{k}_written global_var:kehillah_wk_{k}_niche ?= var:kehillah_future_pick }} "
            f"add_to_variable_list = {{ name = kehillah_future_works target = flag:{k} }} }}" for k in W.AUTHORED]
    return out + ["}"]


def guis():
    out = ["", "# root = the player. Choosing a kind of book on the ledger's Future Works page."]
    for n in N.NICHES:
        out += [f"kehillah_future_pick_{n} = {{", "\tscope = character", "\tis_shown = { always = yes }", "\teffect = {",
                f"\t\tset_variable = {{ name = kehillah_future_pick value = flag:{n} }}",
                f"\t\tset_variable = {{ name = kehillah_future_portrait value = flag:{portrait(n)} }}"]
        if N.NICHES[n][0] in ("law", "responsa"):
            out.append("\t\tkehillah_future_count_topics_effect = yes")
        out += measure(n, "\t\t") + ["\t\tkehillah_future_keep_effect = yes", "\t}", "}"]
    return out
