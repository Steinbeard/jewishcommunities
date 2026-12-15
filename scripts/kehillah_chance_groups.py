"""Split a mastery chance into four groups, for the Study button's tooltip.

2026-12-13 (Daniel, on the flat list of terms: "I think it's super confusing right now";
approved: "Build both"). kehillah_lib_mastery_chance_<work> stays the value the roll reads. Its
terms move, unchanged and in order, into four group values:

    kehillah_lib_chance_g1_<work>  You: Learning, traits, tenets, experience, language
    kehillah_lib_chance_g2_<work>  The book: base chance, standing, the reading's own ease
    kehillah_lib_chance_g3_<work>  Where you stand: rereading, depth held, past the frontier
    kehillah_lib_chance_g4_<work>  Help: rebbe, teachers, commentaries, tools, yeshiva

The chance becomes the sum of the four, then its own clamps (min, max), which stay where they
were. A term is placed by its desc key. Every if / else_if / else chain is kept whole in each
group that has a term in it, so a branch is taken in each group exactly when it was taken
before. check() proves that every term and every clamp, with the limits above it, comes out
exactly once.
"""

import re

GROUPS = {1: "KEHILLAH_CHANCE_GROUP_YOU", 2: "KEHILLAH_CHANCE_GROUP_BOOK",
          3: "KEHILLAH_CHANCE_GROUP_STAND", 4: "KEHILLAH_CHANCE_GROUP_HELP"}

_EXACT = {
    "KEHILLAH_LIB_CHANCE_BASE": 2, "KEHILLAH_LIB_CHANCE_STANDING_HIGH": 2,
    "KEHILLAH_LIB_CHANCE_STANDING_MID": 2, "KEHILLAH_LIB_CHANCE_STANDING_LOW": 2,
    "KEHILLAH_LIB_CHANCE_STANDING_OBSCURE": 2, "KEHILLAH_LIB_CHANCE_STANDING_REJECTED": 2,
    # 2026-12-15 (Daniel: "Previously mastered" beside "Each step deeper is harder" read as two
    # terms cancelling): having read the book this way is about the book, so it is the book's.
    "KEHILLAH_LIB_CHANCE_REREAD": 2, "KEHILLAH_DEPTH_CHANCE_STEP": 3,
    "KEHILLAH_DEPTH_CHANCE_FRONTIER": 3, "kehillah_reading_course_insight_label": 3,
    "KEHILLAH_LIB_CHANCE_YESHIVA": 4, "KEHILLAH_LIB_CHANCE_DAYYAN": 4,
    "KEHILLAH_LIB_CHANCE_GUIDED": 4, "KEHILLAH_DEPTH_CHANCE_TOOLS": 4,
    "KEHILLAH_DEPTH_CHANCE_TEACHER": 4, "KEHILLAH_DEPTH_CHANCE_REBBE": 4,
    "KEHILLAH_DEPTH_CHANCE_RECEIVED": 4, "KEHILLAH_DEPTH_CHANCE_GUIDE_WRITTEN": 4,
    "KEHILLAH_DEPTH_CHANCE_CHAVRUTA": 4, "kehillah_reading_teacher_label": 4,
}
# 2026-12-14 study rework (B3): the standing and demanding-book terms are the book's.
_PREFIX = [("kehillah_reading_name_", 2), ("KEHILLAH_READ_", 2), ("kehillah_depth_guide_", 4),
           ("kehillah_reading_mastered_", 4), ("kehillah_reading_copy_", 4),
           ("kehillah_commentary_", 4), ("KEHILLAH_DEPTH_CHANCE_FAMILY_", 4)]


def group_of(desc):
    """The group a term's desc key belongs to; anything unlisted is the reader's own (1)."""
    if desc in _EXACT:
        return _EXACT[desc]
    for prefix, g in _PREFIX:
        if desc.startswith(prefix):
            return g
    return 1


# ---- a small Paradox-script parser: statements are (key, op, value) ----------------------
_TOKEN = re.compile(r'"[^"]*"|[{}]|[<>!?]?=|<|>|[^\s{}=<>!?"]+')


def _tokens(text):
    text = re.sub(r"#[^\n]*", "", text)
    return _TOKEN.findall(text)


def _parse(toks, i=0):
    out = []
    while i < len(toks):
        t = toks[i]
        if t == "}":
            return out, i + 1
        if i + 1 < len(toks) and toks[i + 1] in ("=", "?=", "<", ">", "<=", ">=", "!="):
            op = toks[i + 1]
            if toks[i + 2] == "{":
                val, i = _parse(toks, i + 3)
            else:
                val, i = toks[i + 2], i + 3
            out.append((t, op, val))
        else:  # a bare value inside a list
            out.append((t, None, None))
            i += 1
    return out, i


def _flat(stmt):
    k, op, v = stmt
    if op is None:
        return k
    if isinstance(v, list):
        return f"{k} {op} {{ " + " ".join(_flat(s) for s in v) + " }"
    return f"{k} {op} {v}"


def _desc(stmt):
    k, op, v = stmt
    if isinstance(v, list):
        for s in v:
            if s[0] == "desc":
                return s[2]
    return None


_BRANCH = ("if", "else_if", "else")


def _split(stmts):
    """Split a statement list into buckets: 0 for clamps and anything without a desc,
    1-4 for terms. Chains (if, else_if..., else) stay whole in each bucket they reach."""
    buckets = {g: [] for g in range(5)}
    i = 0
    while i < len(stmts):
        k = stmts[i][0]
        if k == "if":
            j = i + 1
            while j < len(stmts) and stmts[j][0] in ("else_if", "else"):
                j += 1
            chain = stmts[i:j]
            parts = []
            for kk, op, body in chain:
                head = [s for s in body if s[0] == "limit"]
                parts.append((kk, op, head, _split([s for s in body if s[0] != "limit"])))
            for g in range(5):
                if any(p[3][g] for p in parts):
                    kept = [(kk, op, head + sub[g]) for kk, op, head, sub in parts]
                    # An empty branch at the chain's end changes nothing: drop it (xTiger flags
                    # an empty else). Empty branches before a full one stay, to block it.
                    while len(kept) > 1 and not parts[len(kept) - 1][3][g]:
                        kept.pop()
                    buckets[g] += kept
            i = j
            continue
        if k in ("add", "subtract"):
            d = _desc(stmts[i])
            buckets[group_of(d) if d else 0].append(stmts[i])
        else:
            buckets[0].append(stmts[i])
        i += 1
    return buckets


def _emit(stmts, ind):
    out = []
    for s in stmts:
        k, op, v = s
        if k in _BRANCH and isinstance(v, list) and any(x[0] in _BRANCH for x in v):
            out += [f"{ind}{k} {op} {{"] + _emit(v, ind + "\t") + [f"{ind}}}"]
        else:
            out.append(ind + _flat(s))
    return out


def _leaves(stmts, path=()):
    """(the limits above it, the statement) for every non-branch statement."""
    out = []
    for s in stmts:
        if s[0] in _BRANCH:
            lim = tuple(_flat(x) for x in s[2] if x[0] == "limit")
            out += _leaves([x for x in s[2] if x[0] != "limit"], path + ((s[0],) + lim,))
        else:
            out.append((path, _flat(s)))
    return out


def regroup(lines, f):
    """Replace kehillah_lib_mastery_chance_<f> in lines by the four group values and the sum."""
    name = f"kehillah_lib_mastery_chance_{f}"
    start = next(n for n, l in enumerate(lines) if l.startswith(f"{name} = {{"))
    depth, end = 0, start
    for n in range(start, len(lines)):
        depth += lines[n].count("{") - lines[n].count("}")
        if depth == 0:
            end = n
            break
    body, _ = _parse(_tokens("\n".join(lines[start:end + 1])))
    stmts = body[0][2]
    b = _split(stmts)
    check(stmts, b)
    out = []
    for g in range(1, 5):
        if b[g]:
            out += [f"kehillah_lib_chance_g{g}_{f} = {{", "\tvalue = 0"] + _emit(b[g], "\t") + ["}"]
        else:
            out += [f"kehillah_lib_chance_g{g}_{f} = {{ value = 0 }}"]
    out += [f"{name} = {{",
            "\t# 2026-12-13: the four groups (scripts/kehillah_chance_groups.py), then the clamps."]
    out += [f"\tadd = {{ value = kehillah_lib_chance_g{g}_{f} desc = {GROUPS[g]} }}" for g in range(1, 5)]
    out += _emit(b[0], "\t") + ["}"]
    return lines[:start] + out + lines[end + 1:]


def check(stmts, b):
    """Every leaf of the original, with its path of limits, appears exactly once across the
    buckets; branches kept only for their limits add no leaves."""
    from collections import Counter
    want = Counter(_leaves(stmts))
    got = Counter()
    for g in range(5):
        got += Counter(_leaves(b[g]))
    if want != got:
        raise AssertionError(f"regroup lost or doubled terms: {(want - got) or (got - want)}")
