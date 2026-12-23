"""The rows of a study chance that explain themselves on hover.

2026-12-22 (Daniel, on the study tooltip): "Your tradition values study" takes the place of two
rows and lists what it is made of; a book's row names its real standing; a teacher's row names the
teacher; and "You" says when what you bring has reached its limit. Display only: every amount the
roll reads is unchanged, and test_kehillah_chance_hovers.py checks that.

A row's label is the desc key of its term, one key for each book (and reading), because a label
cannot be told which book it stands for. Run by kehillah_library_catalog.py.
"""
import re
from pathlib import Path

from kehillah_book_forms import commentaries_on, family_on
from kehillah_reading_traditions import FAMILY, FAMILY_LINK

VALUES_OUT = "common/script_values/kehillah_chance_hover_generated_values.txt"
CUSTOM_OUT = "common/customizable_localization/kehillah_chance_hover_generated_custom_loc.txt"
LOC_OUT = "localization/english/kehillah_chance_hover_generated_l_english.yml"
QUALITY = "common/script_values/kehillah_reading_depth_values.txt"

LINE = 'format = "KEHILLAH_STUDY_OPTION_TERM_FORMAT"'
RABBINIC = "is_rabbinic_authority_jewish_trigger = yes"
FOLLOWER = "kehillah_talmud_torah_follower_trigger = yes"
PERSONAL = "has_personal_tenet = tenet_kehillah_scholarly_study"

# Whom the player can learn from (kehillah_reading_depth.other_teacher_lines), by variable.
TEACHERS = ("kehillah_study_teacher_agent", "kehillah_kallah_master", "kehillah_reading_visiting_sage")


def tradition_terms(kind, scale="", ind="\t"):
    """The terms of "Your tradition values study". kind: law (rabbinic books), scripture, torah."""
    who = f"{FOLLOWER} {RABBINIC}" if kind == "law" else FOLLOWER
    name = "KEHILLAH_STUDY_TRADITION_RABBINIC" if kind == "law" else "KEHILLAH_STUDY_TRADITION_TORAH"
    out = [f"{ind}if = {{ limit = {{ {who} }} add = {{ value = kehillah_study_chance_talmud_torah {scale}desc = {name} {LINE} }} }}"]
    if kind != "torah":
        reads = RABBINIC if kind == "law" else f"NOT = {{ {RABBINIC} }}"
        bonus = f"add = {{ value = kehillah_scholarly_reading_bonus_value {scale}desc = "
        out += [f"{ind}if = {{ limit = {{ {reads} {PERSONAL} }} {bonus}kehillah_reading_scholarly_personal {LINE} }} }}",
                f"{ind}else_if = {{ limit = {{ {reads} kehillah_has_scholarly_study_trigger = yes }} {bonus}KEHILLAH_STUDY_TRADITION_TENET {LINE} }} }}"]
    return out


def tradition_points(kind):
    return f"kehillah_study_tradition_{kind}_value"


def quality_terms(text):
    """kehillah_depth_teacher_quality, read back as (what, ...) so the hover cannot drift from it."""
    text = text.replace("\r\n", "\n")
    body = re.search(r"^kehillah_depth_teacher_quality = \{\n(.*?)^\}", text, re.S | re.M).group(1)
    body = re.sub(r"#[^\n]*", "", body)
    base = re.match(r"\s*value = (-?\d+)", body).group(1)
    skills = re.findall(r"add = \{\s*value = (learning|diplomacy)\s+subtract = (\d+)\s+divide = (\d+)\s+min = (-?\d+)\s+max = (-?\d+)\s*\}", body)
    traits = re.findall(r"if = \{ limit = \{ has_trait = (\w+) \} add = (-?\d+) \}", body)
    opinion = re.search(r'value = "opinion\(scope:kehillah_reading_student\)"\s+divide = (\d+)\s+min = (-?\d+)\s+max = (-?\d+)', body).groups()
    assert len(skills) == 2 and body.count("has_trait") == len(traits) and body.count("add = ") == len(skills) + len(traits) + 2
    assert "add = kehillah_depth_rebbe_bond" in body
    return base, skills, traits, opinion


def teacher_values(text):
    base, skills, traits, (div, low, high) = quality_terms(text)
    out = ["", "# Reader scope: each possible teacher's quality (kehillah_depth_teacher_quality), named term by term."]
    for who in TEACHERS:
        v = f"var:{who}"
        out += [f"{shown(who)} = {{", "\tvalue = 0", "\tif = {",
                f"\t\tlimit = {{ has_variable = {who} save_temporary_scope_as = kehillah_reading_student }}",
                f"\t\tadd = {{ value = {base} desc = KEHILLAH_TEACHER_BASE {LINE} }}"]
        for skill, sub, d, mn, mx in skills:
            out += [f"\t\tadd = {{ value = {v}.{skill} subtract = {sub} divide = {d} min = {mn} max = {mx} desc = KEHILLAH_TEACHER_{skill.upper()} {LINE} }}"]
        for trait, n in traits:
            out += [f"\t\tif = {{ limit = {{ {v} = {{ has_trait = {trait} }} }} add = {{ value = {n} desc = trait_{trait} {LINE} }} }}"]
        out += [f"\t\tadd = {{ value = 0 {v} = {{ add = \"opinion(scope:kehillah_reading_student)\" }} divide = {div} min = {low} max = {high} desc = KEHILLAH_TEACHER_OPINION {LINE} }}",
                f"\t\tif = {{ limit = {{ {v} = {{ has_relation_kehillah_talmid = scope:kehillah_reading_student }} }} add = {{ value = kehillah_depth_rebbe_bond desc = KEHILLAH_TEACHER_BOND {LINE} }} }}",
                "\t}", "}"]
    return out


def shown(who):
    return f"kehillah_teacher_shown_{who.removeprefix('kehillah_')}"


def char(var):
    return f"GetPlayer.MakeScope.Var('{var}').Char"


def teacher_rows(w, profile, custom, loc):
    """One label for each reading of the work, and one for its first reading."""
    for m in [*profile, "first"]:
        key = f"{w}_{m}"
        name = f"kehillah_reading_{w}"
        line = f"{name}_first_teacher" if m == "first" else f"{name}_{m}_teacher_line"
        parts = [f"{name}_{x}" for x in (profile if m == "first" else [m])]
        best = " ".join(f"AND = {{ {p}_teacher_trigger = yes {p}_teacher_reach >= scope:kehillah_teacher_line }}" for p in parts)
        best = f"OR = {{ {best} }}" if len(parts) > 1 else best[len("AND = { "):-2]
        custom += [f"KehillahTeacherRow_{key} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ has_variable = {TEACHERS[0]} kehillah_depth_rebbe_here_trigger = yes }} localization_key = KEHILLAH_TEACHER_REBBE_{key} }}"]
        loc += [f' KEHILLAH_TEACHER_ROW_{key}:0 "[GetPlayer.Custom(\'KehillahTeacherRow_{key}\')]"',
                f' KEHILLAH_TEACHER_REBBE_{key}:0 "#tooltip:KEHILLAH_TEACHER_TT_1_{key} Your teacher, [{char(TEACHERS[0])}.GetNameNoTooltip]#!"']
        for n, who in enumerate(TEACHERS, 1):
            here = f"has_variable = kehillah_reading_visiting_sage_work var:kehillah_reading_visiting_sage_work ?= flag:{w} " if who == TEACHERS[2] else ""
            custom += [f"\ttext = {{ trigger = {{ has_variable = {who} {here}save_temporary_scope_as = kehillah_reading_student "
                       f"save_temporary_scope_value_as = {{ name = kehillah_teacher_line value = {line} }} "
                       f"var:{who} = {{ {best} }} }} localization_key = KEHILLAH_TEACHER_NAMED_{n}_{key} }}"]
            value = f"GetPlayer.MakeScope.ScriptValue('{shown(who)}')"
            short = (f"[SelectLocalization( GreaterThan_CFixedPoint( {value}, GetPlayer.MakeScope.ScriptValue('{line}') ), "
                     "'KEHILLAH_TEACHER_SHORT', 'KEHILLAH_CHANCE_HOVER_NONE' )]")
            depth = lambda x: f"{char(who)}.MakeScope.ScriptValue('{name}_{x}_depth')"
            knows = "".join(f"[SelectLocalization( GreaterThan_CFixedPoint( {depth(x)}, '(CFixedPoint)0' ), 'KEHILLAH_TEACHER_KNOWS_{n}_{w}_{x}', 'KEHILLAH_CHANCE_HOVER_NONE' )]"
                            for x in (profile if m == "first" else [m]))
            if m != "first":
                loc += [f' KEHILLAH_TEACHER_KNOWS_{n}_{key}:0 "[kehillah_reading_{m}|E]: [Localize(Concatenate(\'kehillah_depth_name_\', IntToString(FixedPointToInt({depth(m)}))))]\\n"']
            loc += [f' KEHILLAH_TEACHER_NAMED_{n}_{key}:0 "#tooltip:KEHILLAH_TEACHER_TT_{n}_{key} Teacher: [{char(who)}.GetNameNoTooltip]#!"',
                    f' KEHILLAH_TEACHER_TT_{n}_{key}:0 "#T [{char(who)}.GetNameNoTooltip]#!\\n{knows}[GetPlayer.MakeScope.GetScriptValueDesc(\'{shown(who)}\')]{short}"']
        custom += ["\ttext = { fallback = yes localization_key = KEHILLAH_DEPTH_CHANCE_TEACHER }", "}"]


def received_rows(w, profile, custom, loc):
    """What a teacher who is not on this course taught you of the work."""
    name = f"kehillah_reading_{w}"
    has = lambda m: f"has_variable = kehillah_received_{w}_{m} has_variable = kehillah_received_from_{w}_{m}"
    for m in profile:
        key, who = f"{w}_{m}", f"kehillah_received_from_{w}_{m}"
        depth = f"[Localize(Concatenate('kehillah_depth_name_', IntToString(FixedPointToInt(GetPlayer.MakeScope.Var('kehillah_received_{key}').GetValue))))]"
        custom += [f"KehillahReceivedRow_{key} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ {has(m)} }} localization_key = KEHILLAH_RECEIVED_NAMED_{key} }}",
                   "\ttext = { fallback = yes localization_key = KEHILLAH_DEPTH_CHANCE_RECEIVED }", "}",
                   f"KehillahReceivedNow_{key} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ has_variable = {who} var:{who} = {{ is_alive = no }} }} localization_key = KEHILLAH_RECEIVED_DEAD }}",
                   f"\ttext = {{ trigger = {{ has_variable = {who} has_relation_kehillah_rebbe = var:{who} }} localization_key = KEHILLAH_RECEIVED_CURRENT }}",
                   "\ttext = { fallback = yes localization_key = KEHILLAH_RECEIVED_FORMER }", "}",
                   f"KehillahReceivedAlso_{key} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ {has(m)} }} localization_key = KEHILLAH_RECEIVED_ALSO_{key} }}",
                   "\ttext = { fallback = yes localization_key = KEHILLAH_CHANCE_HOVER_NONE }", "}"]
        others = "".join(f"[GetPlayer.Custom('KehillahReceivedAlso_{w}_{x}')]" for x in profile if x != m)
        person = f"[{char(who)}.GetNameNoTooltip]"
        loc += [f' KEHILLAH_RECEIVED_ROW_{key}:0 "[GetPlayer.Custom(\'KehillahReceivedRow_{key}\')]"',
                f' KEHILLAH_RECEIVED_NAMED_{key}:0 "#tooltip:KEHILLAH_RECEIVED_TT_{key} Taught by {person}#!"',
                f' KEHILLAH_RECEIVED_FIRST_{key}:0 "#tooltip:KEHILLAH_RECEIVED_FIRST_TT_{key} Taught by {person}#!"',
                f' KEHILLAH_RECEIVED_TT_{key}:0 "#T {person}#!\\n[GetPlayer.Custom(\'KehillahReceivedNow_{key}\')]\\nTaught you [kehillah_reading_{m}|E]: {depth}{others}"',
                f' KEHILLAH_RECEIVED_FIRST_TT_{key}:0 "$KEHILLAH_RECEIVED_TT_{key}$[GetPlayer.Custom(\'KehillahReceivedBest_{w}\')]"',
                f' KEHILLAH_RECEIVED_ALSO_{key}:0 "\\n{person} also taught you [kehillah_reading_{m}|E]: {depth}"']
    custom += [f"KehillahReceivedRow_{w}_first = {{", "\ttype = character",
               *[f"\ttext = {{ trigger = {{ {has(m)} {name}_{m}_received_line > 0 {name}_{m}_received_line >= {name}_first_received }} localization_key = KEHILLAH_RECEIVED_FIRST_{w}_{m} }}" for m in profile],
               "\ttext = { fallback = yes localization_key = KEHILLAH_DEPTH_CHANCE_RECEIVED }", "}",
               f"KehillahReceivedBest_{w} = {{", "\ttype = character"]
    if len(profile) > 1:
        custom += [f"\ttext = {{ trigger = {{ calc_true_if = {{ amount >= 2 {' '.join(f'has_variable = kehillah_received_from_{w}_{m}' for m in profile)} }} }} localization_key = KEHILLAH_RECEIVED_BEST }}"]
    custom += ["\ttext = { fallback = yes localization_key = KEHILLAH_CHANCE_HOVER_NONE }", "}"]
    loc += [f' KEHILLAH_RECEIVED_ROW_{w}_first:0 "[GetPlayer.Custom(\'KehillahReceivedRow_{w}_first\')]"']


def book_rows(works, profiles, custom, loc):
    """2026-12-23 (Daniel: "Could we include what commentaries are affecting the score too?"): the
    book rows list, on hover, each book that counts and what it gives."""
    points = lambda value: f"[GetPlayer.MakeScope.ScriptValue('{value}')|=+0]%"
    line = "\\n$EFFECT_LIST_BULLET$ "
    none = "\ttext = { fallback = yes localization_key = KEHILLAH_CHANCE_HOVER_NONE }"
    named = lambda books: "".join(f"[GetPlayer.Custom('KehillahBookAid_{s}_{size}')]" for s, size in books if s in works)
    aids, ways = set(), {}
    for w, profile in profiles.items():
        for m in profile:
            aids |= {b for b in [*commentaries_on(w, m), *family_on(w, m)] if b[0] in works}
            if family_on(w, m):
                ways.setdefault(m, w)
    for s, size in sorted(aids):
        custom += [f"KehillahBookAid_{s}_{size} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{s} }} }} localization_key = KEHILLAH_BOOK_AID_READ_{s}_{size} }}",
                   f"\ttext = {{ trigger = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }} localization_key = KEHILLAH_BOOK_AID_SHELF_{s}_{size} }}",
                   none, "}"]
        loc += [f' KEHILLAH_BOOK_AID_READ_{s}_{size}:0 "{line}$kehillah_lib_name_{s}$, read: {points(f"kehillah_study_bonus_{size}")}"',
                f' KEHILLAH_BOOK_AID_SHELF_{s}_{size}:0 "{line}$kehillah_lib_name_{s}$, on your shelf: {points(f"kehillah_study_shelf_{size}")}"']
    # A way's related books help every core text alike, so one list serves them all.
    for m, w in ways.items():
        written, total = f"kehillah_written_family_{m}", f"kehillah_reading_{w}_{m}_family_line"
        custom += [f"KehillahFamilyWritten_{m} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ has_variable = {written} var:{written} > 0 }} localization_key = KEHILLAH_FAMILY_WRITTEN_{m} }}", none, "}",
                   f"KehillahFamilyMost_{m} = {{", "\ttype = character",
                   f"\ttext = {{ trigger = {{ {total} >= kehillah_study_family_bonus_max }} localization_key = KEHILLAH_FAMILY_MOST }}", none, "}"]
        loc += [f' KEHILLAH_FAMILY_WRITTEN_{m}:0 "{line}Books written in your day: [GetPlayer.MakeScope.Var(\'{written}\').GetValue|=+0]%"',
                f' KEHILLAH_FAMILY_LIST_{m}:0 "{named(family_on(w, m))}[GetPlayer.Custom(\'KehillahFamilyWritten_{m}\')][GetPlayer.Custom(\'KehillahFamilyMost_{m}\')]"',
                f' KEHILLAH_FAMILY_ROW_{m}:0 "#tooltip:KEHILLAH_FAMILY_TT_{m} #L Other books#!#! that help with {FAMILY_LINK[FAMILY[m]]}"',
                f' KEHILLAH_FAMILY_TT_{m}:0 "#T Other books that help with {FAMILY_LINK[FAMILY[m]]}#!$KEHILLAH_FAMILY_LIST_{m}$"']
    loc += [f' KEHILLAH_FAMILY_MOST:0 "\\nRelated books give at most {points("kehillah_study_family_bonus_max")}"']
    for w, profile in profiles.items():
        name = f"kehillah_reading_{w}"
        custom += [f"KehillahBooksBest_{w} = {{", "\ttype = character",
                   *[f"\ttext = {{ trigger = {{ {name}_{m}_books_line > 0 {name}_{m}_books_line >= {name}_first_books }} localization_key = KEHILLAH_BOOKS_LIST_{w}_{m} }}" for m in profile],
                   none, "}"]
        loc += [f' KEHILLAH_BOOKS_ROW_{w}:0 "#tooltip:KEHILLAH_BOOKS_TT_{w} #L $KEHILLAH_DEPTH_CHANCE_BOOKS$#!#!"',
                f' KEHILLAH_BOOKS_TT_{w}:0 "#T $KEHILLAH_DEPTH_CHANCE_BOOKS$#![GetPlayer.Custom(\'KehillahBooksBest_{w}\')]"']
        for m in profile:
            guide = f"{name}_{m}_guide_written"
            custom += [f"KehillahBooksWritten_{w}_{m} = {{", "\ttype = character",
                       f"\ttext = {{ trigger = {{ {guide} > -100 }} localization_key = KEHILLAH_BOOKS_WRITTEN_{w}_{m} }}", none, "}"]
            family = f"$KEHILLAH_FAMILY_LIST_{m}$" if family_on(w, m) else ""
            loc += [f' KEHILLAH_BOOKS_WRITTEN_{w}_{m}:0 "{line}$KEHILLAH_DEPTH_CHANCE_GUIDE_WRITTEN$: {points(guide)}"',
                    f' KEHILLAH_BOOKS_LIST_{w}_{m}:0 "\\nHelping with [kehillah_reading_{m}|E]:{named(commentaries_on(w, m))}[GetPlayer.Custom(\'KehillahBooksWritten_{w}_{m}\')]{family}"']


def write_hovers(root, write, header, order, works, core, profiles):
    """core: the works studied by depth. profiles: work -> readings, for those with depth tracks."""
    root = Path(root)
    note = "# 2026-12-22: the study chance's hovers (scripts/kehillah_chance_hovers.py)."
    values = header + [note]
    custom = header + [note]
    loc = ["l_english:", " " + note]
    for kind in ("law", "scripture", "torah"):
        values += [f"{tradition_points(kind)} = {{", "\tvalue = 0", *tradition_terms(kind), "}"]
        loc += [f' KEHILLAH_STUDY_TRADITION_ROW_{kind}:0 "#tooltip:KEHILLAH_STUDY_TRADITION_TT_{kind} $KEHILLAH_STUDY_TRADITION$#!"',
                f' KEHILLAH_STUDY_TRADITION_TT_{kind}:0 "#T $KEHILLAH_STUDY_TRADITION$#!\\n[GetPlayer.MakeScope.GetScriptValueDesc(\'{tradition_points(kind)}\')]"']
    for w in order:
        tier = f"IntToString(FixedPointToInt(GetPlayer.MakeScope.ScriptValue('kehillah_lib_standing_{w}')))"
        loc += [f' KEHILLAH_STANDING_ROW_{w}:0 "[Localize(Concatenate(\'KEHILLAH_STANDING_LINK_\', {tier}))] in your tradition"']
        cap = f"kehillah_study_at_limit_{w}"
        if w in core:
            kind = "scripture" if w.startswith("work_tanakh_") else "law"
            shown_value = f"kehillah_study_tradition_shown_{w}"
            values += [f"{shown_value} = {{", "\tvalue = 0",
                       *tradition_terms(kind, f"multiply = kehillah_reading_{w}_preparation_scalar "), "}",
                       f"{cap} = {{ value = 0 if = {{ limit = {{ kehillah_reading_{w}_preparation >= 100 }} value = 1 }} }}"]
            loc += [f' KEHILLAH_STUDY_TRADITION_ROW_{w}:0 "#tooltip:KEHILLAH_STUDY_TRADITION_TT_{w} $KEHILLAH_STUDY_TRADITION$#!"',
                    f' KEHILLAH_STUDY_TRADITION_TT_{w}:0 "#T $KEHILLAH_STUDY_TRADITION$#!\\n[GetPlayer.MakeScope.GetScriptValueDesc(\'{shown_value}\')]"',
                    f' KEHILLAH_CHANCE_YOU_LIMIT_{w}:0 "#tooltip:KEHILLAH_CHANCE_YOU_LIMIT_TT_{w} $KEHILLAH_CHANCE_GROUP_YOU$#!"',
                    f' KEHILLAH_CHANCE_YOU_LIMIT_TT_{w}:0 "Your own preparation is at its limit of [GetPlayer.MakeScope.ScriptValue(\'kehillah_lib_preparation_ceiling_{w}\')|0]%"']
        else:
            values += [f"{cap} = 0"]
    for w, profile in profiles.items():
        teacher_rows(w, profile, custom, loc)
        received_rows(w, profile, custom, loc)
    book_rows(works, profiles, custom, loc)
    for n in range(12):
        loc += [f' KEHILLAH_STANDING_LINK_{n}:0 "#tooltip:KEHILLAH_STANDING_TT_{n} $KEHILLAH_STANDING_FMT_{n}$#!"']
    values += teacher_values((root / QUALITY).read_text(encoding="utf-8-sig"))
    write(root / VALUES_OUT, values)
    write(root / CUSTOM_OUT, custom)
    write(root / LOC_OUT, loc)
