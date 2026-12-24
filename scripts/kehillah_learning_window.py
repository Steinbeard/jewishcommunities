"""The character's Learning window (gui/kehillah_learning_window.gui), 2026-12-14.

Daniel approved the mock-up "Kehillah Learning window redesign mock-up"
(Books, Readings and Teachers tabs; "Yes, build it"). Called from
kehillah_mastery_methods.write_methods. Writes three files of its own:

  common/scripted_effects/kehillah_learning_generated_effects.txt
  common/script_values/kehillah_learning_generated_values.txt
  localization/english/kehillah_learning_generated_l_english.yml

The window draws ONE shared reading-row type (kehillah_learning_track) whose
item is a slot flag, flag:<work>_<n>, so it reads the per-slot values the
library already generates (kehillah_lib_reading_view/slot/faith_<work>_<n>)
on the character shown. Nothing here is generated per work in the GUI.
"""

from kehillah_reading_traditions import (AUTHORED_PREFIX, FAMILY, FAMILY_INDEX, FAMILY_LINK, FAVOURED_BY, OPPOSABLE, PRIMARY,
                                         SHORT_NAME, STATE_NAME, about_short,
                                         known_trigger, readings_of)

DEPTH = ("", "Acquainted", "Versed", "Learned", "Expert", "Master")


def slots(order, profiles):
    """(work, slot, method or None) for every slot the window can list."""
    out = []
    for key in order:
        if key.startswith(AUTHORED_PREFIX):
            out.append((key, 1, None))
            continue
        for n, method in enumerate(readings_of(key, profiles), start=1):
            out.append((key, n, method))
    return out


def write_learning(root, write, header, methods, profiles, order):
    ids = {method: number for method, (number, _) in methods.items()}
    all_slots = slots(order, profiles)
    effects = header + ["# The Learning window (scripts/kehillah_learning_window.py, 2026-12-14).",
                        "# Hand-written half: common/scripted_effects/kehillah_learning_effects.txt.", ""]
    values = header + ["# The Learning window (scripts/kehillah_learning_window.py, 2026-12-14).", ""]
    loc = ["l_english:"]

    # ---- Player scope: each work's slot flags, the Books tab's inner rows ----
    effects += ["# Player scope. Each work's slot flags, rebuilt on every opening.",
                "kehillah_learning_slot_lists_effect = {"]
    by_work = {}
    for key, n, _ in all_slots:
        by_work.setdefault(key, []).append(n)
    for key, ns in by_work.items():
        if key.startswith("work_authored_"): continue  # a written book has one reading, and no inner rows
        effects += [f"\tclear_variable_list = kehillah_learning_slots_{key} "
                    + " ".join(f"add_to_variable_list = {{ name = kehillah_learning_slots_{key} target = flag:{key}_{n} }}" for n in ns)]
    effects += ["}", ""]

    # ---- Viewer scope: reset the lists and values the GUI reads ----
    effects += ["# Player scope (the viewer). Every list and value the window reads, emptied.",
                "kehillah_learning_reset_effect = {"]
    for method in methods:
        effects += [f"\tclear_variable_list = kehillah_learning_by_{method} set_variable = {{ name = kehillah_learning_best_{method} value = 0 }}"]
    effects += ["}", "", "# Player scope (the viewer): how many readings the character holds.",
                "kehillah_learning_count_readings_effect = {",
                "\tset_variable = { name = kehillah_learning_readings_held value = 0 }"]
    for method in methods:
        effects += [f"\tif = {{ limit = {{ any_in_list = {{ variable = kehillah_learning_by_{method} always = yes }} }} change_variable = {{ name = kehillah_learning_readings_held add = 1 }} }}"]
    effects += ["}", ""]

    # ---- Reader scope: sort every slot he holds into the viewer's lists ----
    effects += ["# Reader scope (scope:kehillah_learning_viewer = the player). Each slot he holds goes",
                "# on the viewer's list for its reading; core texts also give the best depth and the",
                "# traditions received.",
                "kehillah_learning_scan_effect = {"]
    for key, n, method in all_slots:
        if method is None:
            effects += [f"\tkehillah_learning_take_authored_effect = {{ W = {key} }}"]
            continue
        number = ids[method]
        kind = "core_slot" if key in profiles else "slot"
        effects += [f"\tkehillah_learning_take_{kind}_effect = {{ W = {key} N = {n} M = {method} LO = {number * 10 + 2} HI = {number * 10 + 3} }}"]
    for key in order:
        if key in profiles:
            effects += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} kehillah_reading_{key}_core_trigger = yes }} "
                        f"scope:kehillah_learning_viewer = {{ change_variable = {{ name = kehillah_learning_core_count add = 1 }} }} }}"]
    effects += ["}", ""]
    # An authored book carries one reading, chosen when it was written.
    effects += ["# Reader scope: an authored book's one slot, whatever its reading.",
                "kehillah_learning_take_authored_effect = {"]
    for method, number in ids.items():
        effects += [f"\tkehillah_learning_take_slot_effect = {{ W = $W$ N = 1 M = {method} LO = {number * 10 + 2} HI = {number * 10 + 3} }}"]
    effects += ["}", ""]

    # ---- Values: the depths he pioneered, one decimal digit per depth ----
    values += ["# Reader scope, per slot: digit k (units = depth 1) is 1 where he was the first",
               "# in his rite to reach depth k (kehillah_depth_pioneer_<w>_<m>, kept since 2026-12-14;",
               "# older saves fall back on kehillah_depth_first_<w>_<m>, the depth of his last crossing)."]
    for key, n, method in all_slots:
        if method is None or key not in profiles:
            values += [f"kehillah_learn_pioneer_{key}_{n} = {{ value = 0 }}"]
            continue
        part = f"{key}_{method}"
        values += [f"kehillah_learn_pioneer_{key}_{n} = {{", "\tvalue = 0",
                   f"\tif = {{ limit = {{ has_variable = kehillah_depth_pioneer_{part} }} value = var:kehillah_depth_pioneer_{part} }}",
                   f"\telse_if = {{ limit = {{ has_variable = kehillah_depth_first_{part} }}",
                   *[f"\t\t{'if' if d == 1 else 'else_if'} = {{ limit = {{ var:kehillah_depth_first_{part} = {d} }} value = {10 ** (d - 1)} }}" for d in range(1, 6)],
                   "\t}", "}"]

    # Both the Learning window and the book card use the same lock explanation.
    # Read the existing display state, knowledge trigger and book's slot limit.
    values += ["", "# Lock tooltip code: reading ID * 1000 + rite status * 100 + standing + knowledge."]
    lock_methods = set()
    for key in order:
        readings = readings_of(key, profiles) if key in profiles else ()
        for n in range(1, 5):
            lock = f"kehillah_lib_reading_lock_{key}_{n}"
            if n > len(readings):
                values += [f"{lock} = {{ value = 0 }}"]
                continue
            method = readings[n - 1]
            lock_methods.add(method)
            number = ids[method]
            closed = number * 10 + 4
            cap = f"rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }}"
            values += [f"{lock} = {{", "\tvalue = 0", "\tif = {",
                       f"\t\tlimit = {{ kehillah_lib_reading_slot_{key}_{n} = {closed} }}",
                       f"\t\tvalue = {number * 1000}",
                       f"\t\tif = {{ limit = {{ NOT = {{ {known_trigger(method)} }} }}",
                       f"\t\t\tadd = {{ value = kehillah_reading_rite_state_{method} multiply = 100 }}"]
            if method in OPPOSABLE:
                values += [f"\t\t\tif = {{ limit = {{ {cap} }} add = 2 }}",
                           "\t\t\telse = { add = 1 }"]
            else:
                values += ["\t\t\tadd = 1"]
            values += ["\t\t}",
                       # 2026-12-14 study rework: below Foundational a book offers only its main reading.
                       *([f"\t\tif = {{ limit = {{ kehillah_reading_{key}_sacred_trigger = no }} add = 20 }}"] if n > 1 else []),
                       "\t}", "}"]

    standing = {
        0: "",
        20: "Below #high $KEHILLAH_STANDING_9$#! standing in your rite, a book offers only the reading it teaches.",
    }
    loc += [' kehillah_reading_lock_tt_0:0 ""',
            ' kehillah_reading_lock_rite:0 "\\n#weak Rite:#! "']
    for method, number in ids.items():
        if method not in lock_methods:
            continue
        name = SHORT_NAME[method]
        for standing_code, standing_reason in standing.items():
            base = number * 1000 + standing_code
            if standing_code:
                loc += [f' kehillah_reading_lock_tt_{base}:0 "\\n\\n{standing_reason}"']
            for state, status in enumerate(STATE_NAME[:2]):
                # 2026-12-14 study rework H, F2: every route in. 2026-12-15 (Daniel): no book named,
                # since the books that teach a reading may not be written yet at the start.
                tenets = FAVOURED_BY.get(method, ())
                routes = ["from a teacher who knows it", "from a commentary that teaches it"]
                if tenets:
                    names = " or ".join(f"#V ${tenet}_name$#!" for tenet in tenets)
                    routes.append(f"by taking up {names}, yourself or through your rite")
                else:
                    routes.append("by joining a rite that holds it")
                lines = [f"#weak Not open to you.#! Learn {name} " + ", ".join(routes[:-1]) + ", or " + routes[-1] + "."]
                cap_reason = ""
                if method in OPPOSABLE:
                    cap_reason = f"The rite's tradition rejects {name}. A book or a teacher can still win you over to it, at a cost."
                for reason in (1, 2) if cap_reason else (1,):
                    # 2026-12-21: an opposed reading has one way in, against the rite (addendum section 6).
                    paragraphs = [cap_reason] if reason == 2 else ["\\n".join(lines)]
                    if standing_reason:
                        paragraphs.append(standing_reason)
                    body = "\\n\\n".join(paragraphs)
                    loc += [f' kehillah_reading_lock_tt_{base + state * 100 + reason}:0 "\\n\\n{body}"']

    # ---- Loc: per slot (the book, its key, its work_reading pair) ----
    for key, n, method in all_slots:
        loc += [f' kehillah_learn_book_{key}_{n}:0 "$kehillah_lib_name_{key}$"',
                f' kehillah_learn_work_{key}_{n}:0 "{key}"']
        if method is not None:
            loc += [f' kehillah_learn_wm_{key}_{n}:0 "{key}_{method}"']

    # ---- Loc: readings, families, words. Neutral: no "you", so another
    # character's Learning reads right. No numbers or odds in the prose. ----
    for family, i in FAMILY_INDEX.items():
        loc += [f' kehillah_learn_family_{i}:0 "{FAMILY_LINK[family]}"']
    for method, number in ids.items():
        name, fam = SHORT_NAME[method], FAMILY[method]
        loc += [f' kehillah_learn_name_{number}:0 "{name}"',
                f' kehillah_learn_about_{number}:0 "{about_short[fam]}"']
        head = f"#T {name}#! #weak · {FAMILY_LINK[fam]}#!\\n{about_short[fam]}"
        loc += [f' kehillah_learn_tip_{number * 10 + 1}:0 "{head}\\n\\n#weak Open, not yet begun.#!"',
                f' kehillah_learn_tip_{number * 10 + 2}:0 "{head}"',
                f' kehillah_learn_tip_{number * 10 + 3}:0 "{head}\\n\\nLearned in another rite: the present rite does not hold it."',
                f' kehillah_learn_tip_{number * 10 + 4}:0 "#T {name}: Locked#!"']
    loc += [' kehillah_learn_name_0:0 ""', ' kehillah_learn_about_0:0 ""', ' kehillah_learn_tip_0:0 ""']
    # Depth (d), the rite's deepest (f) and the deepest received from a teacher (r).
    for d in range(6):
        for f in range(6):
            for r in range(6):
                key = d * 100 + f * 10 + r
                if d == 0 and f == 0 and r == 0:
                    loc += [f' kehillah_learn_tipd_{key}:0 ""']
                    continue
                lines = [f"Depth: #V {DEPTH[d] if d else 'Not begun'}#!",
                         f"The rite's deepest: #V {DEPTH[f] if f else 'None'}#!"]
                if r:
                    lines.append(f"Received from a teacher: #V {DEPTH[r]}#!")
                if d < 5:
                    if f > d:
                        lines.append(f"#weak A teacher or commentary that reaches {DEPTH[d + 1]} would help.#!")
                    else:
                        lines.append("#weak No one in the rite has gone further. Tools and gifts carry most weight here.#!")
                loc += [f' kehillah_learn_tipd_{key}:0 "\\n\\n' + "\\n".join(lines) + '"']
    # The pips: 1 reached, 2 reached first in the rite, 3 known in the rite,
    # 4 reached only in another rite of the faith (its name follows), 5 by no one.
    pip_line = {1: "Reached.", 2: "Reached first in the rite.",
                3: "Known in the rite, not yet reached. Relevant commentaries or a qualified teacher may help you reach it.",
                4: "Not reached in the rite. Reached in another rite of the faith: ",
                5: "This depth is not currently preserved in your faith."}
    for k in range(1, 6):
        for state, line in pip_line.items():
            loc += [f' kehillah_learn_pip_tt_{k * 10 + state}:0 "#T {DEPTH[k]}#!\\n{line}"']
    # The word after a track: core * 100 + state * 10 + depth.
    for core in (0, 1):
        for state in (1, 2, 3, 4):
            for d in range(6):
                if state == 4:
                    word = "#weak Closed#!"
                elif core == 0:
                    word = {2: "Mastered", 3: "#weak;italic Mastered#!"}.get(state, "")
                elif d == 0:
                    word = ""
                elif state == 3:
                    word = f"#weak;italic {DEPTH[d]}#!"
                else:
                    word = DEPTH[d]
                loc += [f' kehillah_learn_word_{core * 100 + state * 10 + d}:0 "{word}"']
    loc += [' kehillah_learn_word_0:0 ""']
    # The deepest in a reading across his books (0: held only on other books).
    loc += [' kehillah_learn_best_0:0 "Mastered"'] + [f' kehillah_learn_best_{d}:0 "{DEPTH[d]}"' for d in range(1, 6)]

    write(root / "common/scripted_effects/kehillah_learning_generated_effects.txt", effects)
    write(root / "common/script_values/kehillah_learning_generated_values.txt", values)
    write(root / "localization/english/kehillah_learning_generated_l_english.yml", loc)
