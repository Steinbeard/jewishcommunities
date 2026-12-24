"""Mastery depth, aids and the rite's frontier (docs/spec/2026-12-12-mastery-depth-and-lineages.md).

Called from kehillah_mastery_methods.write_methods. Every work with a reading
profile (the Tanakh, the Talmuds, the Mishnah, the pilot works of thought and
the works with a second reading) can be a core text: it is one while it stands
Foundational or higher in the reader's rite (kehillah_reading_<w>_core_trigger).

A "part" is one (work, reading) pair: kehillah_reading_<w>_<m>.

Character scope (the reader):
  <part>_depth          0-5. var:kehillah_depth_<w>_<m>, else 1 if the reading
                        was mastered before depth existed (legacy), else 0.
  <part>_target         the depth the next course tries for.
  <part>_frontier       the reader's rite's frontier on this part.
  <part>_step_cost      the chance lost to depth already held.
  <part>_teacher_line   your rebbe's line if he is here, else the best other
                        instructor's (never below 0).
  <part>_guide_<s>      one commentary's line (-100 when not at hand).
  <part>_guide_line     the best commentary's line (0 when none).
  <part>_tools_line     grammars, translations, codes ... with falloff.
  <part>_received_line  a tradition received from a rebbe, when he is not here.
Teacher scope (scope:kehillah_reading_student is the reader):
  <part>_teacher_reach  this teacher's quality, scaled by how far he reaches.
Rite scope:
  kehillah_depth_frontier_base_<w>_<m>  the deepest carrier commentary at
                        Esteemed or higher in this rite (the yearly reset).
The hand-written half is in kehillah_reading_depth_* files (values, triggers,
effects, events).
"""

from kehillah_book_forms import commentaries_on, family_on
from kehillah_reading_traditions import readings_of

DEPTH_NAMES = ("", "Acquainted", "Versed", "Learned", "Expert", "Master")

# Commentaries on their targets: how deep each goes in the readings it carries
# (spec section 6). Anything not listed goes to depth 2.
GUIDE_DEPTH = {
    "work_rashi_torah": {"pshat": 3, "midrash": 3},
    "work_ibn_ezra_torah": {"pshat": 4, "esoteric": 2},
    "work_sefer_hamivhar": {"pshat": 3},
    "work_yefet_commentary": {"pshat": 3, "pesak": 2},
    "work_genesis_rabbah": {"midrash": 4},
    "work_tanhuma": {"midrash": 3},
    "work_ramban_torah": {"esoteric": 3, "pshat": 3},
    "work_zohar": {"esoteric": 4, "mysticism": 4},
    "work_hekhalot_rabbati": {"esoteric": 2, "mysticism": 3},
    "work_rashi_talmud": {"iyyun": 4},
    "work_rabbenu_hananel": {"iyyun": 3},
    "work_tosafot": {"iyyun": 5, "pesak": 3},
    "work_hilkhot_harif": {"pesak": 3},
    "work_ibn_tibbon_moreh": {"philosophy": 3},
    "work_radak_neviim": {"pshat": 4},
}
# A guide's own merit beyond its standing (spec section 2: quality).
GUIDE_QUALITY_BONUS = {
    "work_rashi_torah": 4, "work_rashi_talmud": 6, "work_tosafot": 4,
    "work_ibn_ezra_torah": 2, "work_rabbenu_hananel": 2,
}
# Translations are tools (spec section 3), not commentaries, even where the
# 12-09 profile lists them as guides.
NOT_GUIDES = {"work_targum_onkelos", "work_targum_jonathan", "work_samaritan_targum", "work_tafsir_saadia"}

TORAH, NEVIIM, KETUVIM = "work_tanakh_torah", "work_tanakh_neviim", "work_tanakh_ketuvim"
# Tools (spec section 3): (work, scope). Scope is a set of works, or a group:
# "tanakh", "talmud" (Bavli, Yerushalmi and the Mishnah), "thought" or "any".
TOOLS = {
    "pshat": [("work_targum_onkelos", {TORAH}), ("work_targum_jonathan", {NEVIIM}),
              ("work_samaritan_targum", {TORAH}), ("work_tafsir_saadia", {TORAH}), ("work_machberet_menahem", "tanakh"),
              ("work_teshuvot_dunash", "tanakh"), ("work_agron_david_al_fasi", "tanakh"),
              ("work_radak_shorashim", "tanakh")],
    "midrash": [("work_mekhilta", {TORAH}), ("work_sifra", {TORAH}), ("work_sifre_numbers", {TORAH}),
                ("work_sifre_deuteronomy", {TORAH}), ("work_leviticus_rabbah", {TORAH}),
                ("work_lamentations_rabbah", {KETUVIM}), ("work_pirkei_derabbi_eliezer", "tanakh"),
                ("work_lekach_tov", {TORAH}), ("work_targum_pseudo_jonathan", {TORAH}),
                ("work_pesikta_derav_kahana", "tanakh")],
    "esoteric": [("work_sefer_yetzirah", "tanakh"), ("work_sefer_habahir", "tanakh")],
    "iyyun": [("work_mishnah", "talmud"), ("work_tosefta", "talmud"), ("work_siponto_zeraim", "talmud"),
              ("work_sefer_haarukh", "talmud")],
    "pesak": [("work_halakhot_gedolot", "talmud"), ("work_seder_rav_amram", "talmud"),
              ("work_mishneh_torah", "talmud"), ("work_sefer_mitzvot_gadol", "talmud"),
              ("work_or_zarua", "talmud"), ("work_arbaah_turim", "talmud"),
              ("work_sheiltot", "talmud"), ("work_piskei_harosh", "talmud")],
    "aggadah": [("work_avot_derabbi_natan", "talmud"), ("work_pirkei_derabbi_eliezer", "talmud"),
                ("work_seder_olam_rabbah", "talmud")],
    "philosophy": [("work_emunot_vedeot", "thought"), ("work_theology_of_aristotle", "thought"),
                   ("work_mekor_hayyim", "thought"), ("work_kuzari", "thought")],
    "tradition": [("work_iggeret_rav_sherira", "any"), ("work_sefer_haqabbalah", "any"),
                  ("work_kitab_alkafi", "any"), ("work_tulida", "any")],
    "devotion": [("work_sefer_hasidim", "any"), ("work_maalot_hamiddot", "any"), ("work_shaarei_teshuvah", "any"),
                 ("work_chovot_halevavot", "thought")],
    "mysticism": [("work_sefer_habahir", "thought"), ("work_shiur_qomah", "thought"),
                  ("work_sefer_yetzirah", "thought"), ("work_shaarei_orah", "thought")],
}
T = 'format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT"'


def group_of(key, works):
    corpus = works[key].get("corpus")
    if key.startswith("work_tanakh_"):
        return "tanakh"
    if corpus in {"bavli", "yerushalmi"} or key == "work_mishnah":
        return "talmud"
    if works[key].get("genre") == "hashkafa":
        return "thought"
    return "other"


def guides_for(key, method, profiles):
    return [s for s in profiles[key][method] if s not in NOT_GUIDES]


def tools_for(key, method, profiles, works):
    group = group_of(key, works)
    guides = set(profiles[key][method])
    out = []
    for tool, scope in TOOLS.get(method, []):
        if tool not in works or tool == key or (tool in guides and tool not in NOT_GUIDES):
            continue
        if scope == "any" or scope == group or (isinstance(scope, set) and key in scope):
            out.append(tool)
    return out


def guide_depth(source, method):
    return GUIDE_DEPTH.get(source, {}).get(method, 2)


def reach_lines(part, depth_of, ind, target):
    """multiply by reach: full at depth >= target, half one short, a quarter two short.
    depth_of(t) renders a trigger 'the aid reaches at least t'."""
    out = []
    for t in range(1, 6):
        out += [f"{ind}{'if' if t == 1 else 'else_if'} = {{ limit = {{ {target(t)} }}",
                f"{ind}\tif = {{ limit = {{ {depth_of(t)} }} multiply = 1 }}"]
        if t >= 2:
            out += [f"{ind}\telse_if = {{ limit = {{ {depth_of(t - 1)} }} multiply = 0.5 }}"]
        if t >= 3:
            out += [f"{ind}\telse_if = {{ limit = {{ {depth_of(t - 2)} }} multiply = 0.25 }}"]
        out += [f"{ind}\telse = {{ multiply = 0 }}", f"{ind}}}"]
    return out


def other_teacher_lines(key, method):
    """The best instructor who is not a present rebbe: the same places the 12-10
    teacher ceiling looked (Kallah Gaon, visiting sage, rosh yeshiva, the yeshiva
    one is enrolled at or visiting). Each raises the floor (min =) to his line."""
    part = f"kehillah_reading_{key}_{method}"
    qualifies = f"{part}_teacher_trigger = yes NOT = {{ this = scope:kehillah_reading_student }}"
    apply = f"min = {part}_teacher_reach"
    appointed = (f"every_court_position_holder = {{ type = rosh_yeshiva_kehillah_position "
                 f"if = {{ limit = {{ {qualifies} }} {apply} }} }}")
    yeshiva = (f"if = {{ limit = {{ kehillah_has_yeshiva_trigger = yes }} {appointed} "
               f"if = {{ limit = {{ NOT = {{ employs_court_position = rosh_yeshiva_kehillah_position }} "
               f"kehillah_can_head_own_yeshiva_trigger = yes {qualifies} }} {apply} }} }}")
    return [f"{part}_teacher_other = {{", "\tvalue = 0",
            "\tif = {", "\t\tlimit = { save_temporary_scope_as = kehillah_reading_student }",
            "\t\tif = {", "\t\t\tlimit = { NOT = { has_variable = kehillah_reading_visit_library } }",
            # 2026-12-13 (library UI fix): has_variable first; a bare ?= on an unset var still logs
            # "Failed to fetch variable" each time the book card evaluates this (48,000 lines a session).
            f"\t\t\tif = {{ limit = {{ has_variable = kehillah_kallah_master }} var:kehillah_kallah_master = {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            f"\t\t\tif = {{ limit = {{ var:kehillah_reading_visiting_sage_work ?= flag:{key} }} var:kehillah_reading_visiting_sage ?= {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            # 2026-12-16 (Daniel: teacher as a study-scheme agent slot): a player's
            # roshim teach him only from the slot (below); an AI reader keeps them.
            f"\t\t\tif = {{ limit = {{ is_ai = yes }} {appointed} }}",
            f"\t\t\tif = {{ limit = {{ exists = scope:kehillah_rosh_yeshiva }} scope:kehillah_rosh_yeshiva = {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            f"\t\t\tif = {{ limit = {{ is_ai = yes has_variable = kehillah_yeshiva_enrolled }} var:kehillah_yeshiva_enrolled ?= {{ holder ?= {{ {yeshiva} }} }} }}",
            "\t\t}",
            f"\t\telse_if = {{ limit = {{ is_ai = yes }} var:kehillah_reading_visit_library ?= {{ holder ?= {{ {yeshiva} }} }} }}",
            # The teacher in the study scheme's slot (kehillah_study_sync_agents_effect).
            f"\t\tif = {{ limit = {{ has_variable = kehillah_study_teacher_agent }} var:kehillah_study_teacher_agent = {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            "\t}", "}"]


def guides_on(key, method):
    """The written book $SLOT$ comments on this text; one on the whole Talmud, on every order of the Bavli."""
    on = f"global_var:kehillah_wk_$SLOT$_guide_on ?= flag:{key}"
    if key.startswith("work_bavli_") and method == "iyyun":
        return f"OR = {{ {on} global_var:kehillah_wk_$SLOT$_guide_on ?= flag:talmud_whole }}"
    return on


def authored_frontier_lines(profiles, ids):
    out = ["# Rite scope: only Esteemed original commentaries contribute to established knowledge.", "kehillah_depth_accepted_authored_frontiers_effect = {",
           "\tkehillah_niche_established_reset_effect = yes"]
    for slot in ("work_authored_01",):  # any book written in play (scripts/kehillah_open_book.py)
        out += [f"\tif = {{ limit = {{ has_global_variable = kehillah_wk_{slot}_guide_depth kehillah_lib_available_{slot}_trigger = yes kehillah_lib_rite_standing_{slot} >= 7 }} kehillah_depth_dispatch_accepted_guide_effect = {{ SLOT = {slot} }} }}"]
    out += ["}", "", "kehillah_depth_dispatch_accepted_guide_effect = {",
            "\tkehillah_niche_establish_effect = { SLOT = $SLOT$ }"]
    for key, profile in profiles.items():
        for method in profile:
            out += [f"\tif = {{ limit = {{ {guides_on(key, method)} global_var:kehillah_wk_$SLOT$_reading ?= {ids[method]} }} kehillah_depth_accept_written_frontier_effect = {{ SLOT = $SLOT$ W = {key} M = {method} }} }}"]
    return out + ["}", ""]


def write_depth(methods, profiles, works, values, triggers, effects, loc, custom, legacy_first):
    """legacy_first(key, method) is the trigger that counts a pre-reading mastery
    of the work's first reading as mastered (the 12-10 teacher rule)."""
    ids = {m: n for m, (n, _) in methods.items()}
    values += ["", "# ---- Mastery depth, aids and the frontier (2026-12-12, scripts/kehillah_reading_depth.py) ----"]
    sources_all = sorted({s for key, profile in profiles.items() for m in profile for s in guides_for(key, m, profiles)})
    # Guide quality, reader scope: by the guide's standing in the reader's rite.
    for s in sources_all:
        bonus = GUIDE_QUALITY_BONUS.get(s, 0)
        values += [f"kehillah_depth_guide_quality_{s} = {{", "\tvalue = kehillah_depth_guide_quality_banned",
                   f"\tif = {{ limit = {{ kehillah_lib_standing_{s} >= 8 }} value = kehillah_depth_guide_quality_authoritative }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 7 }} value = kehillah_depth_guide_quality_esteemed }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 6 }} value = kehillah_depth_guide_quality_celebrated }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 5 }} value = kehillah_depth_guide_quality_popular }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 4 }} value = kehillah_depth_guide_quality_obscure }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 3 }} value = kehillah_depth_guide_quality_contested }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{s} >= 2 }} value = kehillah_depth_guide_quality_rejected }}",
                   *([f"\tif = {{ limit = {{ kehillah_lib_standing_{s} >= 5 }} add = {bonus} }}"] if bonus else []), "}"]

    for key, profile in profiles.items():
        name = f"kehillah_reading_{key}"
        # 2026-12-14 study rework, stage 1: a work has depth tracks while it stands
        # Authoritative (8) or higher in the reader's rite; the sacred texts, Foundational (9)
        # or higher, gate their readings (R0). The deepest step is the standing minus 6:
        # Divine 5, Prophetic 4, Foundational 3, Authoritative 2.
        triggers += [f"{name}_core_trigger = {{ kehillah_lib_standing_{key} >= 8 }}",
                     f"{name}_sacred_trigger = {{ kehillah_lib_standing_{key} >= 9 }}"]
        values += [f"{name}_max_depth = {{ value = 0 if = {{ limit = {{ kehillah_lib_standing_{key} >= 8 }} value = kehillah_lib_standing_{key} subtract = 6 max = 5 }} }}"]
        for index, method in enumerate(profile):
            part = f"{name}_{method}"
            legacy = legacy_first(key, method) if index == 0 else None
            known = f"is_target_in_variable_list = {{ name = kehillah_mastery_{method}_works target = flag:{key} }}"
            known_any = f"OR = {{ {known} {legacy} }}" if legacy else known
            values += [f"{part}_depth = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ has_variable = kehillah_depth_{key}_{method} }} value = var:kehillah_depth_{key}_{method} }}",
                       f"\telse_if = {{ limit = {{ {known_any} }} value = 1 }}", "}",
                       f"{part}_target = {{ value = {part}_depth add = 1 max = {name}_max_depth }}",
                       f"{part}_frontier = {{ value = 0 if = {{ limit = {{ rite ?= {{ has_variable = kehillah_frontier_{key}_{method} }} }} value = rite.var:kehillah_frontier_{key}_{method} }} }}",
                       f"{part}_step_cost = {{ value = {part}_depth multiply = kehillah_depth_step_difficulty }}"]
            # Teacher scope: quality scaled by reach (a bad teacher hurts in full).
            student_target = lambda t, p=part: f"scope:kehillah_reading_student = {{ {p}_target = {t} }}"
            values += [f"{part}_teacher_reach = {{", "\tvalue = kehillah_depth_teacher_quality",
                       "\tif = {", "\t\tlimit = { kehillah_depth_teacher_quality > 0 }"]
            values += reach_lines(part, lambda t, p=part: f"{p}_depth >= {t}", "\t\t", student_target)
            values += ["\t}", "}"]
            values += other_teacher_lines(key, method)
            values += [f"{part}_teacher_rebbe = {{", "\tvalue = -100",
                       "\tif = {", "\t\tlimit = { save_temporary_scope_as = kehillah_reading_student }",
                       f"\t\tevery_relation = {{ type = kehillah_rebbe limit = {{ kehillah_depth_rebbe_is_here_trigger = yes }} min = {part}_teacher_reach }}",
                       "\t}", "}",
                       f"{part}_teacher_line = {{", f"\tvalue = {part}_teacher_other",
                       f"\tif = {{ limit = {{ kehillah_depth_rebbe_here_trigger = yes }} value = {part}_teacher_rebbe }}", "}"]
            # Commentaries on this work in this reading.
            own_target = lambda t, p=part: f"{p}_target = {t}"
            guides = guides_for(key, method, profiles)
            for s in guides:
                d = guide_depth(s, method)
                values += [f"{part}_guide_{s} = {{", "\tvalue = -100",
                           f"\tif = {{ limit = {{ kehillah_reading_mastered_aid_trigger = {{ WORK = {s} }} }}",
                           f"\t\tvalue = kehillah_depth_guide_quality_{s}",
                           f"\t\tif = {{ limit = {{ kehillah_depth_guide_quality_{s} > 0 }}"]
                values += reach_lines(part, lambda t, d=d: "always = yes" if t <= d else "always = no", "\t\t\t", own_target)
                values += ["\t\t}", "\t}",
                           f"\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }}",
                           f"\t\tvalue = kehillah_depth_guide_quality_{s}",
                           "\t\tmultiply = kehillah_depth_guide_shelf_factor",
                           f"\t\tif = {{ limit = {{ kehillah_depth_guide_quality_{s} > 0 }}"]
                values += reach_lines(part, lambda t, d=d: "always = yes" if t <= d else "always = no", "\t\t\t", own_target)
                values += ["\t\t}", "\t}", "}"]
            # Commentaries written in play: each he has read adds the help of its size
            # (kehillah_depth_written_guide_learn_effect).
            values += [f"{part}_guide_written = {{", "\tvalue = -100",
                       f"\tif = {{ limit = {{ has_variable = kehillah_written_help_{key}_{method} }} value = var:kehillah_written_help_{key}_{method} }}", "}"]
            values += [f"{part}_guide_best = {{", "\tvalue = -100", *[f"\tmin = {part}_guide_{s}" for s in guides],
                       f"\tmin = {part}_guide_written", "}",
                       f"{part}_guide_line = {{ value = {part}_guide_best if = {{ limit = {{ {part}_guide_best <= -100 }} value = 0 }} }}"]
            # Tools: mastered count 1, shelved 1/2; then 1, 1.5, 1.75 times the unit.
            tools = tools_for(key, method, profiles, works)
            values += [f"{part}_tools_score = {{", "\tvalue = 0"]
            for tool in tools:
                values += [f"\tif = {{ limit = {{ kehillah_reading_mastered_aid_trigger = {{ WORK = {tool} }} }} add = 1 }}",
                           f"\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {tool} }} }} add = 0.5 }}"]
            values += ["}", f"{part}_tools_line = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ {part}_tools_score >= 3 }} value = {{ value = kehillah_depth_tool_unit multiply = 1.75 }} }}",
                       f"\telse_if = {{ limit = {{ {part}_tools_score >= 2 }} value = {{ value = kehillah_depth_tool_unit multiply = 1.5 }} }}",
                       f"\telse_if = {{ limit = {{ {part}_tools_score >= 1 }} value = kehillah_depth_tool_unit }}",
                       f"\telse_if = {{ limit = {{ {part}_tools_score >= 0.5 }} value = {{ value = kehillah_depth_tool_unit multiply = 0.5 }} }}", "}"]
            values += [f"{part}_tools_count = {{ value = {part}_tools_score }}"]
            # 2026-12-14 study rework, stage 3 (C): other books of this reading's family, read
            # (full) or on the shelf (half), summed and capped.
            fam = family_on(key, method)
            if fam:
                values += [f"{part}_family_line = {{", "\tvalue = 0"]
                for s, size in fam:
                    if s in works:
                        values += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{s} }} }} add = kehillah_study_bonus_{size} }}",
                                   f"\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }} add = kehillah_study_shelf_{size} }}"]
                values += [f"\tif = {{ limit = {{ has_variable = kehillah_written_family_{method} }} add = var:kehillah_written_family_{method} }}",
                           "\tmax = kehillah_study_family_bonus_max", "}"]
            # A tradition received from a rebbe who is not here now.
            # 2026-12-15: the line names "your teacher" (a rebbe away now counts only through what
            # you studied with him; Daniel: "it should actually be like a commentary only if you
            # studied it with him").
            values += [f"{part}_received_line = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ has_variable = kehillah_received_{key}_{method} NOT = {{ kehillah_depth_rebbe_here_trigger = yes }} }}",
                       "\t\tvalue = kehillah_depth_received_quality"]
            values += reach_lines(part, lambda t, k=key, m=method: f"var:kehillah_received_{k}_{m} >= {t}", "\t\t", own_target)
            values += ["\t}", "}"]
            # Aid bands for the library card (0 none, 1 misleading, 2 poor, 3 fair, 4 good, 5 excellent).
            for aid in ("teacher", "guide"):
                values += [f"{part}_{aid}_band = {{", "\tvalue = 0",
                           f"\tif = {{ limit = {{ {part}_{aid}_line < 0 }} value = 1 }}",
                           f"\telse_if = {{ limit = {{ {part}_{aid}_line >= kehillah_depth_band_excellent }} value = 5 }}",
                           f"\telse_if = {{ limit = {{ {part}_{aid}_line >= kehillah_depth_band_good }} value = 4 }}",
                           f"\telse_if = {{ limit = {{ {part}_{aid}_line >= kehillah_depth_band_fair }} value = 3 }}",
                           f"\telse_if = {{ limit = {{ {part}_{aid}_line > 0 }} value = 2 }}", "}"]
            # Display: tag code depth*10 + first (1 = first in the rite to this depth);
            # tooltip code depth*100 + frontier*10 + first. Only on a core text.
            values += [f"{part}_first = {{ value = 0 if = {{ limit = {{ has_variable = kehillah_depth_first_{key}_{method} }} value = 1 }} }}"]
        # 2026-12-22: a first reading takes its help from the book as a whole: the best teacher
        # for any reading of it, and the best-served reading's commentaries.
        for method in profile:
            part = f"{name}_{method}"
            lines = [f"{part}_books_line = {{", "\tvalue = 0"]
            for s, size in commentaries_on(key, method):
                lines += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{s} }} }} add = kehillah_study_bonus_{size} }}",
                          f"\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }} add = kehillah_study_shelf_{size} }}"]
            if family_on(key, method):
                lines += [f"\tadd = {part}_family_line"]
            values += lines + [f"\tif = {{ limit = {{ {part}_guide_written > -100 }} add = {part}_guide_written }}", "}"]
        for what, line in (("teacher", "teacher_line"), ("received", "received_line"), ("books", "books_line")):
            values += [f"{name}_first_{what} = {{", "\tvalue = -100", *[f"\tmin = {name}_{m}_{line}" for m in profile], "}"]
        # Work level: the chosen (or default) reading's aids, for the library card.
        for what in ("teacher_band", "guide_band", "tools_count", "depth", "target", "frontier"):
            values += [f"{name}_cur_{what} = {{", "\tvalue = 0", *[
                f"\tif = {{ limit = {{ {name}_method = {ids[m]} }} value = {name}_{m}_{what} }}" for m in profile], "}"]
        triggers += [f"{name}_cur_rebbe_here_trigger = {{ kehillah_depth_rebbe_here_trigger = yes }}"]
        values += [f"kehillah_lib_aids_shown_{key} = {{ value = 0 if = {{ limit = {{ {name}_core_trigger = yes }} value = 1 }} }}"]

    # ---- Rite scope: the frontier's yearly baseline (carrier commentaries) ----
    values += ["", "# Rite scope: the deepest carrier commentary at Esteemed or higher here."]
    for key, profile in profiles.items():
        for method in profile:
            lines = [f"kehillah_depth_frontier_base_{key}_{method} = {{", "\tvalue = 0"]
            # Established traditions represent earlier scholars not in the character roster.
            canonical = key.startswith(("work_tanakh_", "work_bavli_", "work_yerushalmi_")) or key in {"work_mishnah", "work_orit", "work_samaritan_pentateuch"}
            lines += [f"\tif = {{ limit = {{ kehillah_rite_reading_hold_{method} >= 2 kehillah_lib_rite_standing_{key} >= 8 }} min = {2 if canonical else 1} }}",
                      f"\tif = {{ limit = {{ kehillah_rite_reading_hold_{method} >= 3 kehillah_lib_rite_standing_{key} >= 8 }} min = {3 if canonical else 2} }}"]
            for source in profiles[key][method]:
                # Translations remain tools in the personal chance calculation, but preserve textual knowledge.
                lines += [f"\tif = {{ limit = {{ kehillah_lib_available_{source}_trigger = yes kehillah_lib_rite_standing_{source} >= 7 }} min = {guide_depth(source, method)} }}"]
            lines += ["}"]
            values += lines
    # 2026-12-15 (Daniel: "seed that on characters who start with a teacher"): at the bookmark, a
    # student has received from his teacher every track both of them have begun, as if each
    # step had been taken in his presence. Student scope; scope:kehillah_depth_seed_rebbe.
    effects += ["", "# Student scope: what he has received from scope:kehillah_depth_seed_rebbe at the bookmark (2026-12-15).",
                "kehillah_depth_seed_received_effect = {"]
    for key, profile in profiles.items():
        for method in profile:
            d = f"kehillah_reading_{key}_{method}_depth"
            effects += [f"\tif = {{ limit = {{ NOT = {{ has_variable = kehillah_received_{key}_{method} }} {d} > 0 scope:kehillah_depth_seed_rebbe = {{ {d} > 0 }} }}",
                        f"\t\tset_variable = {{ name = kehillah_received_{key}_{method} value = scope:kehillah_depth_seed_rebbe.{d} }}",
                        f"\t\tset_variable = {{ name = kehillah_received_from_{key}_{method} value = scope:kehillah_depth_seed_rebbe }}", "\t}"]
    effects += ["}"]
    effects += ["", "# ---- Mastery depth (2026-12-12, scripts/kehillah_reading_depth.py) ----",
                "# Rite scope: reset every frontier to its carrier commentaries.",
                "kehillah_depth_reset_rite_frontiers_effect = {"]
    for key, profile in profiles.items():
        for method in profile:
            effects += [f"\tkehillah_depth_reset_one_frontier_effect = {{ W = {key} M = {method} }}"]
    effects += ["\tkehillah_depth_accepted_authored_frontiers_effect = yes", "}", ""]
    effects += authored_frontier_lines(profiles, ids)
    # Character scope: a living master raises his rite's frontiers to his depths.
    for method in methods:
        keys = [key for key, profile in profiles.items() if method in profile]
        effects += [f"kehillah_depth_master_raise_{method}_effect = {{"]
        effects += [f"\tif = {{ limit = {{ kehillah_reading_{key}_{method}_depth > 0 }} kehillah_depth_raise_frontier_effect = {{ W = {key} M = {method} }} }}" for key in keys]
        effects += ["}", ""]
    effects += ["# Global scope: the yearly reckoning of every Jewish rite's frontiers.",
                "kehillah_depth_update_frontiers_effect = {",
                "\treligion:judaism_religion = { every_faith = { every_faith_rite = { limit = { is_inactive_rite = no } kehillah_depth_reset_rite_frontiers_effect = yes } } }"]
    effects += [f"\tevery_in_global_list = {{ variable = kehillah_reading_masters_{m} limit = {{ is_alive = yes exists = rite }} kehillah_depth_master_raise_{m}_effect = yes }}" for m in methods]
    # 2026-12-13 (library pips, Daniel): then each faith's deepest over its rites, for the card's
    # pips (kehillah_depth_faith_frontiers_effect, scripts/kehillah_reading_traditions.py).
    effects += ["\tkehillah_depth_faith_frontiers_effect = yes", "}", ""]

    # ---- Recording a step (inside kehillah_record_reading_method_effect) ----
    step = []
    for key, profile in profiles.items():
        for method in profile:
            # 2026-12-16 (Daniel, option 2): tracks open once the book is Read. Every
            # caller records the reading before it adds the book to kehillah_mastered_works,
            # so a book on that list here was Read on an earlier course.
            step += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} kehillah_reading_{key}_method = {ids[method]} kehillah_reading_{key}_core_trigger = yes "
                     f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} kehillah_reading_{key}_{method}_depth < kehillah_reading_{key}_max_depth }}",
                     f"\t\tkehillah_depth_step_effect = {{ W = {key} M = {method} ID = {ids[method]} SLOT = {profile_slot(key, method, profiles)} REPORT = $REPORT$ }}", "\t}"]

    # ---- The open course (reader scope): its depth, frontier and pioneering ----
    values += ["", "# Reader scope: the open course, whatever the work."]
    for method in methods:
        keys = [key for key, profile in profiles.items() if method in profile]
        for what in ("depth", "frontier"):
            values += [f"kehillah_reading_current_{what}_{method} = {{", "\tvalue = 0"]
            values += [f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} }} value = kehillah_reading_{key}_{method}_{what} }}" for key in keys]
            values += ["}"]
    # 2026-12-14 study rework: the deepest step the open course's work allows in the reader's rite.
    values += ["kehillah_reading_current_max_depth = {", "\tvalue = 0",
               *[f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} }} value = kehillah_reading_{key}_max_depth }}" for key in profiles],
               "}"]
    triggers += ["# Reader scope: the open course is on a core text in the reader's rite.",
                 "kehillah_current_reading_core_trigger = {", "\tOR = {",
                 *[f"\t\tAND = {{ var:kehillah_study_current_work ?= flag:{key} kehillah_reading_{key}_core_trigger = yes }}" for key in profiles],
                 "\t}", "}"]
    # Debug: log every depth the reader holds.
    effects += ["# Reader scope: log the reader's depths and the open course's aid lines.", "kehillah_depth_debug_log_effect = {"]
    for key, profile in profiles.items():
        for method in profile:
            part = f"kehillah_reading_{key}_{method}"
            effects += [f"\tif = {{ limit = {{ {part}_depth > 0 }} debug_log = \"depth {key} {method}: [ROOT.Char.MakeScope.ScriptValue('{part}_depth')|0], frontier [ROOT.Char.MakeScope.ScriptValue('{part}_frontier')|0]\" }}"]
    for key, profile in profiles.items():
        for method in profile:
            part = f"kehillah_reading_{key}_{method}"
            effects += [f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} kehillah_reading_{key}_method = {ids[method]} }}",
                        f"\t\tdebug_log = \"open course {key} {method}: core [ROOT.Char.MakeScope.ScriptValue('kehillah_lib_aids_shown_{key}')] depth [ROOT.Char.MakeScope.ScriptValue('{part}_depth')] frontier [ROOT.Char.MakeScope.ScriptValue('{part}_frontier')]\"",
                        f"\t\tdebug_log = \"  teacher [ROOT.Char.MakeScope.ScriptValue('{part}_teacher_line')] guide [ROOT.Char.MakeScope.ScriptValue('{part}_guide_line')] tools [ROOT.Char.MakeScope.ScriptValue('{part}_tools_line')] received [ROOT.Char.MakeScope.ScriptValue('{part}_received_line')] step cost [ROOT.Char.MakeScope.ScriptValue('{part}_step_cost')] chance [ROOT.Char.MakeScope.ScriptValue('kehillah_lib_mastery_chance_{key}')]\"", "\t}"]
    effects += ["}", ""]

    # ---- Commentaries written in play (spec section 6) ----
    # Author scope, from kehillah_reading_choose_authored_effect: the book records the
    # author's depth on its target in its reading, and his quality as a guide.
    # Reader scope: what the size of a written book is worth to him who has read it.
    values += ["", "# The help of a book written in play, by its size, as COMMENTARY's sizes help."]
    for key in sorted(k for k in works if k.startswith("work_authored_")):
        g = f"global_var:kehillah_wk_{key}_size"
        values += [f"kehillah_written_size_bonus_{key} = {{ value = kehillah_study_bonus_medium if = {{ limit = {{ {g} ?= 1 }} value = kehillah_study_bonus_small }} "
                   f"else_if = {{ limit = {{ {g} ?= 3 }} value = kehillah_study_bonus_large }} }}"]
    effects += ["# Author scope. $SLOT$ is the new book; its track is the text and way it comments on.",
                "kehillah_depth_record_written_guide_effect = {"]
    for key, profile in profiles.items():
        for method in profile:
            effects += [f"\tif = {{ limit = {{ var:kehillah_writing_track ?= flag:t_{key}_{method} }} "
                        f"kehillah_depth_written_guide_store_effect = {{ SLOT = $SLOT$ W = {key} M = {method} }} }}"]
    effects += ["\tif = {", "\t\tlimit = { var:kehillah_writing_niche ?= flag:talmud_whole }",
                "\t\tset_global_variable = { name = kehillah_wk_$SLOT$_guide_on value = flag:talmud_whole }",
                "\t\tset_global_variable = { name = kehillah_wk_$SLOT$_guide_depth value = { value = kehillah_writing_depth_value divide = 6 floor = yes min = 1 } }", "\t}"]
    effects += ["}", "",
                "# Reader scope: he has read the written book $SLOT$, once.",
                "kehillah_depth_learn_written_guide_effect = {",
                "\tif = {", "\t\tlimit = { NOT = { is_target_in_variable_list = { name = kehillah_written_counted target = flag:$SLOT$ } } }",
                "\t\tadd_to_variable_list = { name = kehillah_written_counted target = flag:$SLOT$ }",
                "\t\tkehillah_depth_learn_written_guide_once_effect = { SLOT = $SLOT$ }", "\t}", "}",
                "kehillah_depth_learn_written_guide_once_effect = {"]
    for method in ids:
        effects += [f"\tif = {{ limit = {{ NOT = {{ has_global_variable = kehillah_wk_$SLOT$_guide_on }} global_var:kehillah_wk_$SLOT$_reading ?= {ids[method]} }} "
                    f"kehillah_depth_written_family_learn_effect = {{ SLOT = $SLOT$ M = {method} }} }}"]
    effects += []
    for key, profile in profiles.items():
        for method in profile:
            effects += [f"\tif = {{ limit = {{ {guides_on(key, method)} global_var:kehillah_wk_$SLOT$_reading ?= {ids[method]} }} "
                        f"kehillah_depth_written_guide_learn_effect = {{ SLOT = $SLOT$ W = {key} M = {method} }} }}"]
    effects += ["}", ""]

    # ---- Localization: depth tags and tooltips on the library rows ----
    loc += [' kehillah_depth_tag_0:0 ""', ' kehillah_depth_tt_0:0 ""']
    for d in range(1, 6):
        loc += [f' kehillah_depth_tag_{d}0:0 " #weak {d}#!"', f' kehillah_depth_tag_{d}1:0 " #G {d}#!"']
    for d in range(0, 6):
        for f in range(0, 6):
            for first in (0, 1):
                if first and d == 0:
                    continue
                mine = (f"$kehillah_depth_tt_mine_{d}$" if d else "$kehillah_depth_tt_mine_0$")
                rite = f"$kehillah_depth_tt_rite_{f}$"
                extra = "$kehillah_depth_tt_first$" if first else ""
                loc += [f' kehillah_depth_tt_{1000 + d * 100 + f * 10 + first}:0 "{mine}{rite}{extra}"']
    # ---- Custom loc: the names in depth events and results ----
    if custom is not None:
        for name, var in (("KehillahDepthStepReading", "kehillah_study_depth_method"),
                          ("KehillahDepthSurpassedReading", "kehillah_depth_surpassed_method")):
            custom += [f"{name} = {{", "\ttype = character",
                       *[f"\ttext = {{ trigger = {{ var:{var} ?= {n} }} localization_key = kehillah_reading_name_{m} }}" for m, (n, _) in methods.items()],
                       "\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}"]
        for name, var in (("KehillahDepthStepLevel", "kehillah_study_depth_step"),):
            custom += [f"{name} = {{", "\ttype = character",
                       *[f"\ttext = {{ trigger = {{ var:{var} ?= {d} }} localization_key = kehillah_depth_name_{d} }}" for d in range(1, 6)],
                       "\ttext = { fallback = yes localization_key = kehillah_depth_name_1 }", "}"]
        for name, var in (("KehillahDepthSurpassedWork", "kehillah_depth_surpassed_work"),):
            custom += [f"{name} = {{", "\ttype = character",
                       *[f"\ttext = {{ trigger = {{ var:{var} ?= flag:{key} }} localization_key = kehillah_lib_name_{key} }}" for key in profiles],
                       "\ttext = { fallback = yes localization_key = kehillah_depth_work_fallback }", "}"]

    # ---- Localization: the guide lines' names ----
    for s in sources_all:
        loc += [f' kehillah_depth_guide_{s}:0 "$kehillah_lib_name_{s}$"']
    # 2026-12-14 study rework, stage 3: the commentary and family lines' names.
    from kehillah_book_forms import COMMENTARY
    for s in COMMENTARY:
        if s in works:
            loc += [f' kehillah_commentary_read_{s}:0 "$kehillah_lib_name_{s}$, read"',
                    f' kehillah_commentary_shelf_{s}:0 "$kehillah_lib_name_{s}$, on your shelf"']
    return step


def profile_slot(key, method, profiles):
    """The card slot of a reading, which names the faith's record of it."""
    return readings_of(key, profiles).index(method) + 1


def depth_chance_lines(f, profile, methods, profiles_guides):
    """Inside kehillah_lib_mastery_chance_<f>: the core-text lines (spec section 2).
    profiles_guides(method) lists the commentaries of this work in that reading."""
    name = f"kehillah_reading_{f}"
    out = ["\t# 2026-12-12: a core text's depth, its frontier and the aids gathered for the next step.",
           "\tif = {", f"\t\tlimit = {{ {name}_core_trigger = yes }}"]
    # 2026-12-22 (Daniel): the penalty is for going beyond the whole faith, not the rite. The
    # card slot numbers follow the profile (kehillah_lib_reading_faith_<work>_<slot>).
    out += ["\t\tif = {", f"\t\t\tlimit = {{ {name}_course = -1 }}",
            f"\t\t\tif = {{ limit = {{ kehillah_depth_rebbe_here_trigger = yes }} add = {{ value = {name}_first_teacher desc = KEHILLAH_TEACHER_ROW_{f}_first {T} }} }}",
            f"\t\t\telse_if = {{ limit = {{ {name}_first_teacher > 0 }} add = {{ value = {name}_first_teacher desc = KEHILLAH_TEACHER_ROW_{f}_first {T} }} }}",
            f"\t\t\tif = {{ limit = {{ {name}_first_received > 0 }} add = {{ value = {name}_first_received desc = KEHILLAH_RECEIVED_ROW_{f}_first {T} }} }}",
            f"\t\t\tif = {{ limit = {{ NOT = {{ {name}_first_books = 0 }} }} add = {{ value = {name}_first_books desc = KEHILLAH_BOOKS_ROW_{f} {T} }} }}",
            "\t\t}"]
    for slot, method in enumerate(readings_of(f, {f: profile}), start=1):
        part = f"{name}_{method}"
        out += [f"\t\tif = {{", f"\t\t\tlimit = {{ {name}_course = {methods[method][0]} }}",
                f"\t\t\tif = {{ limit = {{ {part}_depth > 0 }} subtract = {{ value = {part}_step_cost desc = KEHILLAH_DEPTH_CHANCE_STEP {T} }} }}",
                f"\t\t\tif = {{ limit = {{ {part}_target > kehillah_lib_reading_faith_{f}_{slot} }} subtract = {{ value = kehillah_depth_frontier_penalty desc = KEHILLAH_DEPTH_CHANCE_FRONTIER {T} }} }}",
                f"\t\t\tif = {{ limit = {{ kehillah_depth_rebbe_here_trigger = yes }} add = {{ value = {part}_teacher_line desc = KEHILLAH_TEACHER_ROW_{f}_{method} {T} }} }}",
                f"\t\t\telse_if = {{ limit = {{ {part}_teacher_line > 0 }} add = {{ value = {part}_teacher_line desc = KEHILLAH_TEACHER_ROW_{f}_{method} {T} }} }}"]
        # 2026-12-14 study rework, stage 3 (D2, C): each commentary on this track is a line of
        # its own, in full once read and at half from the shelf, and they stack; other books
        # of the reading's family give one capped line. They replace the 12-12 best-guide and
        # tools lines. A commentary written in play keeps its own line.
        # 2026-12-21 (addendum section 4): Sod is hardest beyond the Torah.
        if method == "esoteric" and f in (NEVIIM, KETUVIM):
            out += [f"\t\t\tsubtract = {{ value = kehillah_depth_sod_beyond_torah desc = KEHILLAH_DEPTH_CHANCE_SOD_BEYOND {T} }}"]
        for s, size in commentaries_on(f, method):
            out += [f"\t\t\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{s} }} }} "
                    f"add = {{ value = kehillah_study_bonus_{size} desc = kehillah_commentary_read_{s} {T} }} }}",
                    f"\t\t\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {s} }} }} "
                    f"add = {{ value = kehillah_study_shelf_{size} desc = kehillah_commentary_shelf_{s} {T} }} }}"]
        if family_on(f, method):
            out += [f"\t\t\tif = {{ limit = {{ {part}_family_line > 0 }} add = {{ value = {part}_family_line desc = KEHILLAH_FAMILY_ROW_{method} {T} }} }}"]
        out += [f"\t\t\tif = {{ limit = {{ {part}_guide_written > -100 }} add = {{ value = {part}_guide_written desc = KEHILLAH_DEPTH_CHANCE_GUIDE_WRITTEN {T} }} }}",
                f"\t\t\tif = {{ limit = {{ {part}_received_line > 0 }} add = {{ value = {part}_received_line desc = KEHILLAH_RECEIVED_ROW_{f}_{method} {T} }} }}",
                "\t\t}"]
    out += [f"\t\tif = {{ limit = {{ has_variable = kehillah_teaching_insight }} add = {{ value = {{ value = var:kehillah_teaching_insight multiply = kehillah_depth_teaching_insight_bonus }} desc = KEHILLAH_DEPTH_CHANCE_TEACHING {T} }} }}",
            f"\t\tif = {{ limit = {{ has_trait = intellect_good_3 }} add = {{ value = kehillah_depth_genius_bonus desc = KEHILLAH_DEPTH_CHANCE_GENIUS {T} }} }}",
            # 2026-12-23 (Daniel): the chavruta is not a term here. His agent slot
            # (kehillah_agent_chavruta) adds his whole contribution to the scheme.
            "\t}"]
    return out
