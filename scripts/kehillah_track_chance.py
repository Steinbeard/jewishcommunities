"""Per-track study chance (docs/spec/2026-12-14-study-rework.md, F2 block 3; stage 5 part 2).

A core text's chance for the next step depends on the reading the course uses
(kehillah_reading_<w>_method). The track tooltip shows the chance for every track, so this
clones the chance chain of each core-text work once per reading: every value that depends on
the method, with the method fixed (`always = yes/no`), the dead branches dropped. Breakdown descs are
kept (2026-12-15) for the track tooltip. The clones are named <value>_t<reading id>.

Run after kehillah_library_catalog.py (it calls write_track_chances at the end).
"""
import re
from pathlib import Path

SOURCES = ["common/script_values/kehillah_library_language_values.txt",
           "common/script_values/kehillah_mastery_methods_generated_values.txt"]
OUT = "common/script_values/kehillah_track_chance_generated_values.txt"
FORECAST_DEPTH = "scope:kehillah_forecast_depth"

TOKEN = re.compile(r'"[^"]*"|[<>!?]=|[={}<>]|[^\s={}<>!?"]+|[!?]')


def tokenize(text):
    text = re.sub(r"#[^\n]*", "", text)
    return TOKEN.findall(text)


def parse(tokens, i=0):
    """A list of nodes: (key, op, value) or (None, None, bare). Value is a token or a list."""
    out = []
    while i < len(tokens):
        t = tokens[i]
        if t == "}":
            return out, i + 1
        if i + 1 < len(tokens) and tokens[i + 1] in ("=", "<", ">", "<=", ">=", "!=", "?="):
            op = tokens[i + 1]
            if tokens[i + 2] == "{":
                sub, i = parse(tokens, i + 3)
                out.append((t, op, sub))
            else:
                out.append((t, op, tokens[i + 2]))
                i += 3
        else:
            out.append((None, None, t))
            i += 1
    return out, i


def dump(nodes, depth=1):
    lines = []
    for k, op, v in nodes:
        pad = "\t" * depth
        if k is None:
            lines.append(pad + v)
        elif isinstance(v, list):
            inner = dump(v, depth + 1)
            flat = " ".join(x.strip() for x in inner)
            if len(flat) < 200 and all("\n" not in x for x in inner):
                lines.append(f"{pad}{k} {op} {{ {flat} }}" if flat else f"{pad}{k} {op} {{ }}")
            else:
                lines.append(f"{pad}{k} {op} {{")
                lines += inner
                lines.append(pad + "}")
        else:
            lines.append(f"{pad}{k} {op} {v}")
    return lines


def fix_method(nodes, tok, mid):
    out = []
    for k, op, v in nodes:
        if k == tok and op == "=" and not isinstance(v, list):
            out.append(("always", "=", "yes" if v == str(mid) else "no"))
        elif isinstance(v, list):
            out.append((k, op, fix_method(v, tok, mid)))
        else:
            out.append((k, op, v))
    return out


def cond(node):
    """True, False or None (unknown) for an if/else_if node; and its limit with always=yes gone."""
    k, op, v = node
    limit = next((x for x in v if x[0] == "limit"), None)
    if limit is None:
        return True, None
    items = [x for x in limit[2] if not (x[0] == "always" and x[2] == "yes")]
    if any(x[0] == "always" and x[2] == "no" for x in items):
        return False, items
    if not items:
        return True, items
    return None, items


def logic(nodes):
    """Fold always = yes/no through AND, OR and NOT inside a trigger list."""
    out = []
    for k, op, v in nodes:
        if isinstance(v, list) and k in ("AND", "OR", "NOT", "NOR", "NAND", "limit"):
            v = logic(v)
        if k in ("AND", "OR") and isinstance(v, list):
            truth = [x for x in v if x[0] == "always"]
            rest = [x for x in v if x[0] != "always"]
            if k == "AND":
                if any(x[2] == "no" for x in truth):
                    out.append(("always", "=", "no")); continue
                v = rest
                if not v:
                    out.append(("always", "=", "yes")); continue
            else:
                if any(x[2] == "yes" for x in truth):
                    out.append(("always", "=", "yes")); continue
                v = rest
                if not v:
                    out.append(("always", "=", "no")); continue
            if len(v) == 1 and (k == "AND" or v[0][0] not in ("always",)):
                if k == "AND" or len(v) == 1:
                    out.append(v[0]); continue
        out.append((k, op, v))
    return out


def simplify(nodes):
    nodes = [(k, op, logic(v) if k == "limit" else (simplify(v) if isinstance(v, list) else v)) for k, op, v in nodes]
    out, i = [], 0
    while i < len(nodes):
        k = nodes[i][0]
        if k != "if":
            # 2026-12-15: descs kept, so each track's tooltip can break its chance down.
            out.append(nodes[i])
            i += 1
            continue
        chain = [nodes[i]]
        i += 1
        while i < len(nodes) and nodes[i][0] in ("else_if", "else"):
            chain.append(nodes[i])
            i += 1
        kept = []
        for node in chain:
            if node[0] == "else":
                kept.append((True, node, None))
                break
            c, items = cond(node)
            if c is False:
                continue
            kept.append((c, node, items))
            if c is True:
                break
        if not kept:
            continue
        c, node, items = kept[0]
        body = [x for x in node[2] if x[0] != "limit"]
        if c is True:
            out += body
            continue
        out.append(("if", "=", [("limit", "=", items)] + body))
        for c2, node2, items2 in kept[1:]:
            body2 = [x for x in node2[2] if x[0] != "limit"]
            if c2 is True:
                out.append(("else", "=", body2))
            else:
                out.append(("else_if", "=", [("limit", "=", items2)] + body2))
    # A later value = overwrites everything before it.
    last = max((i for i, x in enumerate(out) if x[0] == "value"), default=0)
    out = [x for x in out[:last] if x[0] == "limit"] + out[last:]
    # add = { value = X } -> add = X
    final = []
    for k, op, v in out:
        if k in ("add", "subtract", "multiply", "divide") and isinstance(v, list) and len(v) == 1 and v[0][0] == "value" and not isinstance(v[0][2], list):
            final.append((k, op, v[0][2]))
        else:
            final.append((k, op, v))
    return final


def rename(nodes, names, suffix):
    out = []
    for k, op, v in nodes:
        k2 = k + suffix if k in names else k
        if isinstance(v, list):
            out.append((k2, op, rename(v, names, suffix)))
        else:
            out.append((k2, op, v + suffix if v in names else v))
    return out


def load_defs(root):
    defs = {}
    pat = re.compile(r"^([A-Za-z0-9_]+) = (\{[^\n]*\})$|^([A-Za-z0-9_]+) = \{(\n.*?)^\}", re.S | re.M)
    for rel in SOURCES:
        t = (root / rel).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        for m in pat.finditer(t):
            name = m.group(1) or m.group(3)
            body = m.group(2) if m.group(1) else "{" + m.group(4) + "}"
            defs[name] = body
    return defs


def track_profiles(root, methods):
    """Work -> readings, for every depth track (its frontier value marks it)."""
    t = (Path(root) / SOURCES[1]).read_text(encoding="utf-8-sig")
    alt = "|".join(sorted(methods, key=len, reverse=True))
    out = {}
    for w, m in re.findall(rf"^kehillah_reading_(work_[a-z0-9_]+?)_({alt})_frontier = ", t, re.M):
        out.setdefault(w, []).append(m)
    return out


def write_track_chances(root, methods):
    """methods: reading -> (id, name)."""
    root = Path(root)
    profiles = track_profiles(root, methods)
    defs = load_defs(root)
    ident = re.compile(r"[A-Za-z0-9_]+")
    out = ["﻿# GENERATED by scripts/kehillah_track_chance.py -- edit the generator, not this file.",
           "# The next step's chance on each track of a core text (F2 block 3): the chance chain with",
           "# the course's reading fixed. <value>_t<reading id>.", ""]
    for w, readings in profiles.items():
        tok = f"kehillah_reading_{w}_method"
        # 2026-12-22: the odds read the course (the method, or -1 on a first reading). A track is
        # never a first reading, so both names take the track's own method here.
        course = f"kehillah_reading_{w}_course"
        defs.pop(course, None)
        rootname = f"kehillah_lib_mastery_chance_{w}"
        if rootname not in defs:
            continue
        dep = {}

        def depends(n, stack=()):
            if n in dep:
                return dep[n]
            if n not in defs or n in stack:
                return False
            body = defs[n]
            subs = [depends(x, stack + (n,)) for x in sorted(set(ident.findall(body))) if x in defs and x != n]
            dep[n] = tok in body or course in body or any(subs)
            return dep[n]

        depends(rootname)
        names = {n for n, d in dep.items() if d}
        for m in readings:
            mid = methods[m][0]
            fixed = {n: simplify(fix_method(fix_method(parse(tokenize(defs[n][1:-1]))[0], tok, mid), course, mid))
                     for n in dep}
            for n in sorted(names):
                tree, _ = parse(tokenize(defs[n][1:-1]))
                tree = simplify(fix_method(fix_method(tree, tok, mid), course, mid))
                tree = rename(tree, names, f"_t{mid}")
                out.append(f"{n}_t{mid} = {{")
                out += dump(tree)
                out.append("}")
            # Forecast a particular depth with today's preparation. Only the student's
            # target and step cost change; teachers retain their actual depth.
            part = f"kehillah_reading_{w}_{m}"
            target, cost = part + "_target", part + "_step_cost"
            fixed.update({target: [("value", "=", "1")],
                          cost: [("value", "=", "0")]})
            reachable = {rootname}
            pending = [rootname]
            while pending:
                current = pending.pop()
                for dependency in set(ident.findall(" ".join(dump(fixed[current])))) & fixed.keys():
                    if dependency not in reachable:
                        reachable.add(dependency)
                        pending.append(dependency)
            fixed = {n: tree for n, tree in fixed.items() if n in reachable}
            depth_dep = {target, cost} & reachable
            while True:
                more = {n for n, tree in fixed.items()
                        if set(ident.findall(" ".join(dump(tree)))) & depth_dep}
                if more <= depth_dep:
                    break
                depth_dep |= more
            # 2026-12-23: one shared copy (_df) reads the depth from scope:kehillah_forecast_depth,
            # and each _d<n> only sets it. A script value takes no parameters, but a limit may save
            # a temporary value. Five full copies were 9 MB, and CK3 re-reads every script value
            # whenever one of these files is saved.
            suffix = f"_t{mid}_df"
            for n in sorted(depth_dep):
                tree = fixed[n]
                if n == target:
                    tree = [("value", "=", FORECAST_DEPTH)]
                elif n == cost:
                    tree = [("value", "=", FORECAST_DEPTH), ("subtract", "=", "1"),
                            ("multiply", "=", "kehillah_depth_step_difficulty")]
                tree = rename(tree, depth_dep, suffix)
                tree = rename(tree, names - depth_dep, f"_t{mid}")
                out += [f"{n}{suffix} = {{", *dump(tree), "}"]
            if rootname in depth_dep:
                for d in range(1, 6):
                    out += [f"{rootname}_t{mid}_d{d} = {{ value = 0 if = {{ limit = {{ save_temporary_scope_value_as = "
                            f"{{ name = kehillah_forecast_depth value = {d} }} }} value = {rootname}{suffix} }} }}"]
    text = "\n".join(out) + "\n"
    (root / OUT).write_bytes(text.replace("\n", "\r\n").encode("utf-8"))
    return len(text)


# ---------------------------------------------------------------------------
# The book card's per-slot values (F, F2 blocks 3 and 4). The card's reading rows are slots 1-4
# (kehillah_lib_reading_slot_<w>_<n> = reading id * 10 + state); every value below exists for
# every work and slot, 0 where the slot has no depth track, so the GUI never asks for a value
# that is not there.
SLOTS_OUT = "common/script_values/kehillah_track_slot_generated_values.txt"
LOC_OUT = "localization/english/kehillah_track_slot_generated_l_english.yml"
T = 'format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT"'
DEPTH_WORD = ["", "Acquainted", "Versed", "Learned", "Expert", "Master"]
SIZE_WORD = ["", "small", "medium", "large"]


def slot_readings(root):
    """Work -> {slot n: reading id}, from the slot values."""
    t = (Path(root) / SOURCES[1]).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    out = {}
    for w, n, body in re.findall(r"^kehillah_lib_reading_slot_(\w+?)_(\d) = \{(.*?)^\}", t, re.S | re.M):
        ids = [int(v) // 10 for v in re.findall(r"value = (\d{2,})", body)]
        out.setdefault(w, {})[int(n)] = ids[0] if ids else 0
    return out


def help_lines(w, m, family):
    from kehillah_book_forms import commentaries_on, family_on
    from kehillah_reading_traditions import DISCOURAGED_BY
    part = f"kehillah_reading_{w}_{m}"
    out = [f"\t\tif = {{ limit = {{ kehillah_reading_favoured_{m}_trigger = yes }} add = {{ value = kehillah_reading_favoured_bonus desc = kehillah_reading_favoured_{m}_label {T} }} }}",
           f"\t\telse_if = {{ limit = {{ kehillah_reading_rite_state_{m} >= 2 }} add = {{ value = kehillah_reading_held_bonus desc = kehillah_reading_held_label {T} }} }}",
           f"\t\tif = {{ limit = {{ kehillah_depth_rebbe_here_trigger = yes }} add = {{ value = {part}_teacher_line desc = KEHILLAH_TEACHER_ROW_{w}_{m} {T} }} }}",
           f"\t\telse_if = {{ limit = {{ {part}_teacher_line > 0 }} add = {{ value = {part}_teacher_line desc = KEHILLAH_TEACHER_ROW_{w}_{m} {T} }} }}"]
    if m in DISCOURAGED_BY:
        out += [f"\t\tif = {{ limit = {{ rite ?= {{ kehillah_reading_discouraged_{m}_trigger = yes }} }} add = {{ value = kehillah_reading_discouraged_penalty desc = kehillah_reading_discouraged_label {T} }} }}"]
    for s, size in commentaries_on(w, m):
        out += [f"\t\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{s} }} }} "
                f"add = {{ value = kehillah_study_bonus_{size} desc = kehillah_commentary_read_{s} {T} }} }}",
                f"\t\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }} "
                f"add = {{ value = kehillah_study_shelf_{size} desc = kehillah_commentary_shelf_{s} {T} }} }}"]
    if family_on(w, m):
        out += [f"\t\tif = {{ limit = {{ {part}_family_line > 0 }} add = {{ value = {part}_family_line desc = KEHILLAH_DEPTH_CHANCE_FAMILY_{family[m].upper()} {T} }} }}"]
    out += [f"\t\tif = {{ limit = {{ {part}_guide_written > 0 }} add = {{ value = {part}_guide_written desc = KEHILLAH_DEPTH_CHANCE_GUIDE_WRITTEN {T} }} }}",
            f"\t\tif = {{ limit = {{ {part}_received_line > 0 }} add = {{ value = {part}_received_line desc = KEHILLAH_RECEIVED_ROW_{w}_{m} {T} }} }}"]
    return out


# 2026-12-15 (Daniel: the library tab's card shows your study as a sentence, "You have read
# this book. You are acquainted with Peshat and versed in Midrash.", the rows on its hover):
#   kehillah_lib_sum_<w>_<n>      0, or reading id * 10 + your depth on a core text, or id * 10 + 9
#                                 for a reading you read another book through
#   kehillah_lib_sum_sep_<w>_<n>  what goes before slot n: 0 nothing, 1 ", ", 2 " and "
#   kehillah_lib_sum_lead_<w>     0 not studied, 1 read only, 2 core tracks, 3 read and core
#                                 tracks, 4 read through readings (a book that is not a core text)
SUM_WORD = {1: "acquainted with", 2: "versed in", 3: "learned in", 4: "expert in", 5: "a master of"}


def any_of(terms):
    return "" if not terms else terms[0] if len(terms) == 1 else "OR = { " + " ".join(terms) + " }"


def summary_values(root, tracks, names):
    vals = ["", "# The card's study sentence (summary_values)."]
    for w, slots in slot_readings(root).items():
        core = f"kehillah_reading_{w}_core_trigger = yes" if w in tracks else "always = no"
        kind = {}
        for n in range(1, 5):
            mid = slots.get(n, 0)
            m = names.get(mid)
            key = f"{w}_{n}"
            if not m:
                vals += [f"kehillah_lib_sum_{key} = 0"]
                continue
            if m in tracks.get(w, ()):
                kind[n] = "track"
                part = f"kehillah_reading_{w}_{m}"
                # 2026-12-15 (second screenshot run: "acquainted with Iyyun and acquainted with
                # Pesak"): a reading at the same depth as the reading named just before it drops
                # the word (1000 + id * 10 + depth), so the sentence reads "acquainted with Iyyun
                # and Pesak".
                vals += [f"kehillah_lib_sum_raw_{key} = {{", "	value = 0",
                         f"	if = {{ limit = {{ {core} {part}_depth > 0 }} value = {{ value = {part}_depth max = 5 add = {mid * 10} }} }}",
                         f"	else_if = {{ limit = {{ NOT = {{ {core} }} kehillah_lib_reading_slot_{key} = {mid * 10 + 2} }} value = {mid * 10 + 9} }}", "}",
                         f"kehillah_lib_sum_d_{key} = {{ value = kehillah_lib_sum_raw_{key} modulo = 10 }}"]
                body = [f"kehillah_lib_sum_{key} = {{", f"	value = kehillah_lib_sum_raw_{key}"]
                chain = []
                for k in range(n - 1, 0, -1):
                    if kind.get(k) == "track":
                        chain.append(f"if = {{ limit = {{ kehillah_lib_sum_raw_{w}_{k} > 0 }} "
                                     f"if = {{ limit = {{ kehillah_lib_sum_d_{w}_{k} = kehillah_lib_sum_d_{key} kehillah_lib_sum_d_{key} <= 5 }} add = 1000 }} }}")
                    elif kind.get(k) == "other":
                        chain.append(f"if = {{ limit = {{ kehillah_lib_sum_{w}_{k} > 0 }} add = 0 }}")
                if chain:
                    body += [f"	if = {{ limit = {{ kehillah_lib_sum_raw_{key} > 0 }}",
                             "		" + chain[0]] + ["		else_" + c for c in chain[1:]] + ["	}"]
            else:
                kind[n] = "other"
                body = [f"kehillah_lib_sum_{key} = {{", "	value = 0",
                        f"	if = {{ limit = {{ NOT = {{ {core} }} kehillah_lib_reading_slot_{key} = {mid * 10 + 2} }} value = {mid * 10 + 9} }}"]
            vals += body + ["}"]
        for n in range(2, 5):
            before = any_of([f"kehillah_lib_sum_{w}_{k} > 0" for k in range(1, n)])
            after = any_of([f"kehillah_lib_sum_{w}_{k} > 0" for k in range(n + 1, 5)])
            line = (f"kehillah_lib_sum_sep_{w}_{n} = {{ value = 0 if = {{ limit = {{ kehillah_lib_sum_{w}_{n} > 0 {before} }} value = 2 ")
            if after:
                line += f"if = {{ limit = {{ {after} }} value = 1 }} "
            vals += [line + "} }"]
        anyone = " ".join(f"kehillah_lib_sum_{w}_{k} > 0" for k in range(1, 5))
        read = f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{w} }}"
        vals += [f"kehillah_lib_sum_lead_{w} = {{", "	value = 0",
                 f"	if = {{ limit = {{ {read} }} value = 1 }}",
                 f"	if = {{ limit = {{ OR = {{ {anyone} }} }}",
                 f"		if = {{ limit = {{ {core} }} value = 2 if = {{ limit = {{ {read} }} value = 3 }} }}",
                 "		else = { value = 4 }", "	}", "}"]
    return vals


def summary_loc(methods):
    loc = [' kehillah_lib_sum_lead_0:0 "#weak You have not studied this book.#!"',
           ' kehillah_lib_sum_lead_1:0 "You have read this book."',
           ' kehillah_lib_sum_lead_2:0 "You are "',
           ' kehillah_lib_sum_lead_3:0 "You have read this book. You are "',
           ' kehillah_lib_sum_lead_4:0 "You have read it through "',
           ' kehillah_lib_sum_end_0:0 ""', ' kehillah_lib_sum_end_1:0 ""',
           ' kehillah_lib_sum_end_2:0 "."', ' kehillah_lib_sum_end_3:0 "."', ' kehillah_lib_sum_end_4:0 "."',
           ' kehillah_lib_sum_sep_0:0 ""', ' kehillah_lib_sum_sep_1:0 ", "', ' kehillah_lib_sum_sep_2:0 " and "',
           ' kehillah_lib_sum_0:0 ""', ' KEHILLAH_LIB_SUM_HINT:0 "#weak Hover for each reading of this book.#!"']
    for m, (n, _) in methods.items():
        name = f"#V $game_concept_kehillah_reading_{m}$#!"
        for d, word in SUM_WORD.items():
            loc += [f' kehillah_lib_sum_{n * 10 + d}:0 "{word} {name}"']
        loc += [f' kehillah_lib_sum_{n * 10 + 9}:0 "{name}"']
        for d in SUM_WORD:
            loc += [f' kehillah_lib_sum_{1000 + n * 10 + d}:0 "{name}"']
    return loc


def write_track_slots(root, methods):
    from kehillah_reading_traditions import FAMILY
    root = Path(root)
    tracks = track_profiles(root, methods)
    names = {n: m for m, (n, _) in methods.items()}
    vals = ["\ufeff# GENERATED by scripts/kehillah_track_chance.py -- edit the generator, not this file.",
            "# The book card's reading rows, per slot (docs/spec/2026-12-14-study-rework.md, F2 blocks 3-4):",
            "#   kehillah_lib_track_you_<w>_<n>        depth * 10 + the book's deepest step, on a core text",
            "#   kehillah_lib_step_chance_<w>_<n>      1 + the next step's chance on that track (0: none)",
            "#   kehillah_lib_frontier_named_<w>_<n>   1 when the rite records who reached its deepest",
            "#   kehillah_lib_help_<w>_<n>             what helps on that track, each source a line",
            "#   kehillah_lib_help_size_<w>_<n>        0 none, 1 small, 2 medium, 3 large",
            "kehillah_track_help_medium = 8", "kehillah_track_help_large = 15", ""]
    stubs = set()
    for w, slots in slot_readings(root).items():
        for n in range(1, 5):
            mid = slots.get(n, 0)
            m = names.get(mid)
            key = f"{w}_{n}"
            if not m or m not in tracks.get(w, ()):
                vals += [f"kehillah_lib_pip_chance_{key}_d{d} = 0" for d in range(1, 6)]
                vals += [f"kehillah_lib_track_you_{key} = 0", f"kehillah_lib_step_chance_{key} = 0", f"kehillah_lib_step_bd_{key} = 0",
                         f"kehillah_lib_frontier_named_{key} = 0", f"kehillah_lib_help_{key} = 0",
                         f"kehillah_lib_help_size_{key} = 0"]
                # 2026-12-15: the track tooltip names each group's own value,
                # kehillah_lib_chance_g<N>_<w>_t<reading id>, so its terms list under it. A row
                # with no track still needs the names to exist.
                if (w, mid) not in stubs:
                    stubs.add((w, mid))
                    vals += [f"kehillah_lib_chance_g{i}_{w}_t{mid} = 0" for i in range(1, 5)]
                continue
            part = f"kehillah_reading_{w}_{m}"
            core = f"kehillah_reading_{w}_core_trigger = yes"
            mx = f"kehillah_reading_{w}_max_depth"
            for d in range(1, 6):
                vals += [f"kehillah_lib_pip_chance_{key}_d{d} = {{ value = 0 if = {{ limit = {{ {core} {part}_offered_trigger = yes {part}_depth < {d} {mx} >= {d} }} value = kehillah_lib_mastery_chance_{w}_t{mid}_d{d} add = 1 }} }}"]
            vals += [f"kehillah_lib_track_you_{key} = {{ value = 0 if = {{ limit = {{ {core} {mx} > 0 }} value = {{ value = {part}_depth max = {mx} multiply = 10 add = {mx} }} }} }}",
                     f"kehillah_lib_step_chance_{key} = {{ value = 0 if = {{ limit = {{ {core} {part}_offered_trigger = yes {part}_depth < {mx} }} value = kehillah_lib_mastery_chance_{w}_t{mid} add = 1 }} }}",
                     f"kehillah_lib_frontier_named_{key} = {{ value = 0 if = {{ limit = {{ {core} rite ?= {{ has_variable = kehillah_frontier_holder_{w}_{m} }} }} value = 1 }} }}",
                     f"kehillah_lib_help_{key} = {{", "\tvalue = 0", "\tif = {",
                     f"\t\tlimit = {{ {core} }}"]
            vals += help_lines(w, m, FAMILY)
            # 2026-12-15: the track tooltip's breakdown of the next step's chance (every slot has
            # one, so the GUI can name it for any row).
            g = f"kehillah_lib_chance_g{{}}_{w}_t{mid}"
            step_bd = [f"kehillah_lib_step_bd_{key} = {{"]
            for i, label in enumerate(("YOU", "BOOK", "STAND", "HELP"), 1):
                step_bd += [f"\tadd = {{ value = {g.format(i)} desc = KEHILLAH_CHANCE_GROUP_{label} }}"]
            step_bd += ["\tmin = kehillah_study_chance_min", "\tmax = kehillah_study_chance_max", "}"]
            vals += ["\t}", "}",
                     f"kehillah_lib_help_size_{key} = {{ value = 0 if = {{ limit = {{ kehillah_lib_help_{key} >= kehillah_track_help_large }} value = 3 }} "
                     f"else_if = {{ limit = {{ kehillah_lib_help_{key} >= kehillah_track_help_medium }} value = 2 }} "
                     f"else_if = {{ limit = {{ kehillah_lib_help_{key} > 0 }} value = 1 }} }}"] + step_bd
    vals += summary_values(root, tracks, names)
    (root / SLOTS_OUT).write_bytes(("\n".join(vals) + "\n").replace("\n", "\r\n").encode("utf-8"))

    loc = ["\ufeffl_english:", " # GENERATED by scripts/kehillah_track_chance.py -- edit the generator, not this file.",
           ' kehillah_track_you_0:0 ""']
    for mx in range(1, 6):
        for d in range(0, mx + 1):
            word = f"#V {DEPTH_WORD[d]}#!" if d else "#weak not begun#!"
            tail = " Nothing deeper remains in this book." if d == mx else ""
            loc += [f' kehillah_track_you_{d * 10 + mx}:0 "\\n\\nYou: {word} ({d} of {mx}).{tail}"']
    loc += [' KEHILLAH_TRACK_NEXT:0 "Chance of the next step: #V "', ' KEHILLAH_TRACK_NEXT_END:0 "%#!"',
            ' KEHILLAH_TRACK_NEXT_NONE:0 "#weak You have gone as deep as this book goes.#!"',
            ' KEHILLAH_TRACK_NEXT_NL:0 "\\nChance of the next step: #V "',
            ' KEHILLAH_TRACK_REACHED_BY:0 ", reached by "']
    # 2026-12-15: each group's total in the track tooltip (slot n, group g). Kept in loc so the
    # trailing % is not raw GUI text ("Unlocalized text" in error.log).
    for n in range(1, 5):
        for g in range(1, 5):
            loc += [f' KEHILLAH_TRACK_G{g}_S{n}:0 "[GetPlayer.MakeScope.ScriptValue( Concatenate( Concatenate( Concatenate( \'kehillah_lib_chance_g{g}_\', Scope.GetFlagName ), \'_t\' ), '
                    f'IntToString( Divide_int32( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( Concatenate( Concatenate( \'kehillah_lib_reading_slot_\', Scope.GetFlagName ), \'_{n}\' ) ) ), \'(int32)10\' ) ) ) )|=+0]%"']
    for f in range(0, 6):
        word = f"#V {DEPTH_WORD[f]}#!" if f else "#weak no one yet#!"
        loc += [f' kehillah_track_rite_{f}:0 "Your rite\'s deepest: {word}"']
    loc += [' kehillah_track_help_size_0:0 "#weak Nothing helps you on this track yet. A commentary on this book, another book of its family, or a teacher who has gone further would.#!"']
    for s in (1, 2, 3):
        loc += [f' kehillah_track_help_size_{s}:0 "What helps you here: a #V {SIZE_WORD[s]}#! bonus"']
    loc += [' KEHILLAH_CARD_HELP_HEAD:0 "#weak What helps your study#!"',
            ' KEHILLAH_CARD_HELP_TT:0 "The commentaries you have read or have on your shelf, other books of the reading\'s family, your teacher, and your rite\'s regard for the reading. Hover the reading above for each one."']
    for m, (n, _) in methods.items():
        loc += [f' kehillah_reading_mkey_{n}:0 "{m}"']
        for s in (1, 2, 3):
            loc += [f' kehillah_help_line_{n * 10 + s}:0 "{SIZE_WORD[s].capitalize()} bonus to [kehillah_reading_{m}|E]"']
    loc += [' kehillah_help_line_0:0 ""']
    loc += summary_loc(methods)
    (root / LOC_OUT).write_bytes(("\n".join(loc) + "\n").encode("utf-8"))
