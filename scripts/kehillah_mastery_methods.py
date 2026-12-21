"""Generate reading methods for selected canonical and theological texts."""

from kehillah_reading_traditions import FAMILY, FAMILY_NAME, NO_TEACH, PRIMARY, is_oral_torah, write_traditions
from kehillah_reading_depth import write_depth
from kehillah_learning_window import write_learning

# Stable IDs, saved on the reader while a course is open.
METHODS = {
    "midrash": (1, "Midrashic Reading"), "pshat": (2, "Peshat"),
    # 3 was Homiletics, folded into Midrash on 2026-12-21. Never reuse the number: old saves
    # hold it (common/scripted_effects/kehillah_homiletics_legacy_effects.txt).
    "esoteric": (4, "Esoteric Reading"),
    "iyyun": (5, "Iyyun"), "pesak": (6, "Pesak"), "aggadah": (7, "Aggadah"),
    "philosophy": (8, "Philosophy and Theology"), "tradition": (9, "Defence of Tradition"),
    "devotion": (10, "Ethics and Devotion"), "mysticism": (11, "Mysticism"),
    # 2026-12-14 study rework (docs/spec/2026-12-14-study-rework.md, D1/E3): the R of
    # PaRDeS, philosophical allegory, favoured by Reasoned Theology.
    "remez": (12, "Remez"),
}

# 2026-12-14 study rework (spec D1): the Torah's tracks are PaRDeS, in that order;
# 2026-12-21 (docs/spec/2026-12-20-ways-of-reading-addendum.md, sections 4 and 12): Homiletics
# is gone. The Prophets keep PaRDeS; the Writings have Devotion in place of Remez.
# The Mishnah becomes a core text with Iyyun and Pesak.
SCRIPTURE = {
    "work_tanakh_torah": {
        "pshat": ("work_ibn_ezra_torah", "work_rashi_torah", "work_sefer_hamivhar", "work_yefet_commentary", "work_targum_onkelos", "work_tafsir_saadia"),
        "remez": (),
        "midrash": ("work_genesis_rabbah", "work_rashi_torah", "work_tanhuma"),
        "esoteric": ("work_ramban_torah", "work_zohar"),
    },
    "work_tanakh_neviim": {"pshat": ("work_yefet_commentary", "work_radak_neviim"), "remez": (), "midrash": ("work_pesikta_derav_kahana",), "esoteric": ("work_hekhalot_rabbati",)},
    "work_tanakh_ketuvim": {"pshat": ("work_yefet_commentary", "work_radak_neviim"), "midrash": ("work_lamentations_rabbah",), "devotion": (), "esoteric": ()},
    "work_mishnah": {"iyyun": ("work_tosefta",), "pesak": ()},
    # D1: the Samaritan Torah and the Orit are the core texts of their own rites (Divine
    # there); elsewhere they are lesser books, offering only their main reading.
    "work_samaritan_pentateuch": {"pshat": ("work_samaritan_targum",)},
    "work_orit": {"pshat": (), "devotion": (), "tradition": ("work_jubilees",)},
}


def profiles_for(works, commentary_targets):
    profiles = dict(SCRIPTURE)
    for key, work in works.items():
        if work.get("corpus") not in {"bavli", "yerushalmi"}:
            continue
        volume = key.rsplit("_", 1)[-1]
        glosses = tuple(child for child in ("work_rabbenu_hananel", "work_rashi_talmud", "work_tosafot")
                        if key in commentary_targets(works[child], works))
        # The Rif is chiefly a guide to operational law. Berakhot, Moed,
        # Nashim and Nezikin are the useful matches in the game's Bavli shelf.
        law = ("work_hilkhot_harif",) if work["corpus"] == "bavli" and volume in {"zeraim", "moed", "nashim", "nezikin"} else ()
        profiles[key] = {"iyyun": glosses, "pesak": law, "aggadah": ()}
    # 2026-12-14 study rework, stage 1: every other book has one track, in the reading it
    # teaches. It has depth only while it stands Authoritative or higher in the reader's rite
    # (kehillah_reading_<w>_core_trigger), capped at 2 there and 3 at Foundational. The
    # second readings (SECONDARY) and the two-reading works of thought (THOUGHT) are gone:
    # a book teaches one reading (spec Decisions).
    for key, method in PRIMARY.items():
        if key in works and key not in profiles:
            profiles[key] = {method: ()}
    for profile in profiles.values():
        assert all(source in works for sources in profile.values() for source in sources)
    return profiles


def known(key, method):
    return f"is_target_in_variable_list = {{ name = kehillah_mastery_{method}_works target = flag:{key} }}"


def has_profile(key):
    return key in SCRIPTURE or key in PRIMARY or key.startswith(("work_bavli_", "work_yerushalmi_"))


def is_core(key):
    """Core texts: the preparation-ceiling model (Tanakh and Talmuds)."""
    return key == "work_mishnah" or key.startswith(("work_bavli_", "work_yerushalmi_", "work_tanakh_"))


def method_terms(key, profile):
    name = f"kehillah_reading_{key}"
    fmt = 'format = "KEHILLAH_LIB_CHANCE_TERM_FORMAT"'
    out = []
    for method in profile:
        number = METHODS[method][0]
        # The selected mode's own line identifies the approach in the shared odds breakdown.
        affinity = f"kehillah_reading_affinity_{method}"
        out += [f"\tif = {{ limit = {{ {name}_method = {number} }} add = {{ value = {affinity} desc = kehillah_reading_name_{method} {fmt} }} }}"]
        # 2026-12-14 study rework, stage 1 (reading-traditions R2 and R6): a tenet that favours
        # the reading, the rite's or the reader's own, gives the larger bonus; a reading the
        # rite holds without a tenet gives a slight one; one only learned gives neither.
        out += [f"\tif = {{ limit = {{ {name}_method = {number} kehillah_reading_favoured_{method}_trigger = yes }} add = {{ value = kehillah_reading_favoured_bonus desc = kehillah_reading_favoured_label {fmt} }} }}",
                f"\telse_if = {{ limit = {{ {name}_method = {number} kehillah_reading_rite_state_{method} >= 2 }} add = {{ value = kehillah_reading_held_bonus desc = kehillah_reading_held_label {fmt} }} }}"]
    # 2026-12-12: on a core text the depth aid lines replace these bonuses.
    noncore = f"NOT = {{ {name}_core_trigger = yes }}"
    out += [f"\tif = {{ limit = {{ {noncore} {name}_aid = 3 }} add = {{ value = kehillah_reading_teacher_specialized desc = kehillah_reading_teacher_label {fmt} }} }}"]
    for method, sources in profile.items():
        number = METHODS[method][0]
        for source in sources:
            out += [f"\telse_if = {{ limit = {{ {noncore} {name}_method = {number} {name}_aid = 2 kehillah_reading_mastered_aid_trigger = {{ WORK = {source} }} }} add = {{ value = kehillah_reading_mastered_aid_specialized desc = kehillah_reading_mastered_{source} {fmt} }} }}",
                    f"\telse_if = {{ limit = {{ {noncore} {name}_method = {number} {name}_aid = 1 kehillah_reading_shelf_aid_trigger = {{ WORK = {source} }} }} add = {{ value = kehillah_reading_copy_aid_specialized desc = kehillah_reading_copy_{source} {fmt} }} }}"]
    return out


def teacher_ceiling_lines(key, method):
    qualifies = (f"kehillah_reading_{key}_{method}_teacher_trigger = yes "
                 "NOT = { this = scope:kehillah_reading_student }")
    apply = "min = kehillah_reading_talmud_teacher_ceiling"
    appointed = (f"every_court_position_holder = {{ type = rosh_yeshiva_kehillah_position "
                 f"if = {{ limit = {{ {qualifies} }} {apply} }} }}")
    yeshiva = (f"if = {{ limit = {{ kehillah_has_yeshiva_trigger = yes }} {appointed} "
               f"if = {{ limit = {{ NOT = {{ employs_court_position = rosh_yeshiva_kehillah_position }} "
               f"kehillah_can_head_own_yeshiva_trigger = yes {qualifies} }} {apply} }} }}")
    return [f"kehillah_reading_{key}_{method}_teacher_ceiling = {{", "\tvalue = 0",
            "\tif = {", "\t\tlimit = { save_temporary_scope_as = kehillah_reading_student }",
            "\t\tif = {", "\t\t\tlimit = { NOT = { has_variable = kehillah_reading_visit_library } }",
            # 2026-12-10: a chavruta or Dayyan is a peer, not a teacher. The Gaon of a
            # Kallah attended in the last two years is.
            # 2026-12-13 (library UI fix): has_variable first; a bare ?= on an unset var still logs
            # "Failed to fetch variable" each time the book card evaluates this (48,000 lines a session).
            f"\t\t\tif = {{ limit = {{ has_variable = kehillah_kallah_master }} var:kehillah_kallah_master = {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            # The exceptional path: a sage passing through teaches one course.
            f"\t\t\tif = {{ limit = {{ var:kehillah_reading_visiting_sage_work ?= flag:{key} }} var:kehillah_reading_visiting_sage ?= {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            f"\t\t\t{appointed}",
            f"\t\t\tif = {{ limit = {{ exists = scope:kehillah_rosh_yeshiva }} scope:kehillah_rosh_yeshiva = {{ if = {{ limit = {{ {qualifies} }} {apply} }} }} }}",
            f"\t\t\tif = {{ limit = {{ has_variable = kehillah_yeshiva_enrolled }} var:kehillah_yeshiva_enrolled ?= {{ holder ?= {{ {yeshiva} }} }} }}",
            "\t\t}",
            f"\t\telse = {{ var:kehillah_reading_visit_library ?= {{ holder ?= {{ {yeshiva} }} }} }}",
            "\t}", "}"]


READING_ACTION = {
    "midrash": "Interpret through Midrash",
    "pshat": "Read for the plain sense",
    "esoteric": "Seek the hidden meaning",
    "iyyun": "Analyze the arguments",
    "pesak": "Draw out the rulings",
    "aggadah": "Explore the stories",
    "philosophy": "Examine the ideas",
    "tradition": "Trace the tradition",
    "devotion": "Read for devotion",
    "mysticism": "Seek the mysteries",
    "remez": "Follow the allusions",
}


def reading_option_label(method, number, action):
    depth = f"GetPlayer.MakeScope.ScriptValue('kehillah_reading_current_depth_{method}')"
    cap = "GetPlayer.MakeScope.ScriptValue('kehillah_reading_current_max_depth')"
    complete = f"GreaterThanOrEqualTo_CFixedPoint({depth}, {cap})"
    return f"{action}. [SelectLocalization({complete}, 'kehillah_reading_track_complete', '')]"


def write_methods(root, write, header, profiles, order=(), works_all=None):
    values = header + ["# Reader scope. A selected method and its strongest applicable aid."]
    triggers = header + ["# Reader scope: supported methods and revisiting a work."]
    d_values, d_triggers, d_effects, d_loc, d_custom = [], [], [], [], []
    legacy = lambda key, method: (f"AND = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} "
                                  f"NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }} }}")
    step = write_depth(METHODS, profiles, works_all, d_values, d_triggers, d_effects, d_loc, d_custom, legacy)
    effects = header + ["# Reader scope: record a successful reading once per work and method.",
                        "# 2026-12-12: on a core text, first a step of depth (kehillah_depth_step_effect).",
                        "kehillah_record_reading_method_effect = {"] + step
    for key, profile in profiles.items():
        name = f"kehillah_reading_{key}"
        # 2026-12-10: core texts (Tanakh and Talmuds) use the preparation-ceiling model.
        talmud = is_core(key)
        for index, (method, sources) in enumerate(profile.items()):
            part = f"{name}_{method}"
            teacher = known(key, method)
            if index == 0:
                teacher = (f"OR = {{ {teacher} AND = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} "
                           f"NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }} }} }}")
            triggers += [f"{part}_teacher_trigger = {{", "\tis_alive = yes", "\tis_imprisoned = no", f"\t{teacher}", "}"]
            if talmud:
                values += teacher_ceiling_lines(key, method)
            book_checks = []
            if sources:
                for level, condition in ((2, "kehillah_reading_mastered_aid_trigger"), (1, "kehillah_reading_shelf_aid_trigger")):
                    items = [f"{condition} = {{ WORK = {source} }}" for source in sources]
                    match = items[0] if len(items) == 1 else "OR = { " + " ".join(items) + " }"
                    book_checks.append((level, match))
            values += [f"{part}_aid = {{", "\tvalue = 0"]
            teacher_check = (f"{part}_teacher_ceiling >= kehillah_reading_talmud_commentary_ceiling" if talmud
                             else f"kehillah_reading_teacher_available_trigger = {{ WORK = {key} METHOD = {method} }}")
            values += [f"\tif = {{ limit = {{ {teacher_check} }} value = 3 }}"]
            values += [f"\telse_if = {{ limit = {{ {match} }} value = {level} }}" for level, match in book_checks]
            if talmud:
                values += [f"\telse_if = {{ limit = {{ {part}_teacher_ceiling > 0 }} value = 3 }}", "}",
                           f"{part}_ceiling = {{", "\tvalue = kehillah_reading_talmud_solo_ceiling",
                           "\tif = { limit = { has_trait = intellect_good_3 } value = kehillah_reading_genius_solo_ceiling }",
                           f"\tif = {{ limit = {{ {part}_aid = 3 }} value = {part}_teacher_ceiling }}",
                           f"\telse_if = {{ limit = {{ {part}_aid = 2 }} value = kehillah_reading_talmud_commentary_ceiling }}",
                           f"\telse_if = {{ limit = {{ {part}_aid = 1 }} value = kehillah_reading_shelf_ceiling }}", "}"]
            else:
                values += ["}"]
            score_aid = f"{part}_ceiling" if talmud else f"{{ value = {part}_aid multiply = 12 }}"
            # 2026-12-10: an unmastered reading is the better suggestion.
            values += [f"{part}_score = {{", f"\tvalue = kehillah_reading_affinity_{method}", f"\tadd = {score_aid}",
                       f"\tif = {{ limit = {{ NOT = {{ {known(key, method)} }} }} add = kehillah_reading_new_reading_bonus }}", "}"]
        values += [f"{name}_method = {{", f"\tvalue = {METHODS[next(iter(profile))][0]}"]
        # 2026-12-10: a chosen reading counts only while the rite (or the reader) offers it.
        ids = " ".join(f"AND = {{ var:kehillah_study_method ?= {METHODS[method][0]} {name}_{method}_offered_trigger = yes }}" for method in profile)
        allowed = f"OR = {{ {ids} }}" if len(profile) > 1 else ids[len("AND = { "):-2]
        values += [f"\tif = {{ limit = {{ var:kehillah_study_method_work ?= flag:{key} any_scheme = {{ scheme_type = kehillah_study_torah }} NOT = {{ has_variable = kehillah_reading_visit_library }} {allowed} }} value = var:kehillah_study_method }}"]
        # The default: the best-scoring offered reading (ties to the earlier one), else the first offered.
        for index, method in enumerate(profile):
            others = [f"OR = {{ NOT = {{ {name}_{other}_offered_trigger = yes }} {name}_{method}_score {'>' if prior < index else '>='} {name}_{other}_score }}"
                      for prior, other in enumerate(profile) if other != method]
            values.append(f"\telse_if = {{ limit = {{ {name}_{method}_offered_trigger = yes {' '.join(others)} }} value = {METHODS[method][0]} }}")
        values += ["}", f"{name}_aid = {{", "\tvalue = 0", *[
            f"\tif = {{ limit = {{ {name}_method = {METHODS[method][0]} }} value = {name}_{method}_aid }}" for method in profile], "}"]
        if talmud:
            values += [f"kehillah_lib_preparation_ceiling_{key} = {{", "\tvalue = kehillah_reading_talmud_solo_ceiling", *[
                f"\tif = {{ limit = {{ {name}_method = {METHODS[method][0]} }} value = {name}_{method}_ceiling }}" for method in profile],
                # 2026-12-12: a core text's preparation has a fixed ceiling; teachers,
                # commentaries and tools are lines of their own (kehillah_reading_depth.py).
                f"\tif = {{ limit = {{ {name}_core_trigger = yes }} value = kehillah_depth_prep_ceiling if = {{ limit = {{ has_trait = intellect_good_3 }} value = kehillah_depth_prep_ceiling_genius }} }}", "}",
                f"kehillah_lib_preparation_aid_{key} = {{ value = {name}_aid }}",
                f"{name}_preparation_scalar = {{", f"\tvalue = kehillah_lib_preparation_ceiling_{key}",
                f"\tdivide = {{ value = {name}_preparation min = 100 }}", "}"]
        # 2026-12-10: a reread is worth it only for a reading offered and not yet mastered.
        news = [f"AND = {{ {name}_{method}_offered_trigger = yes NOT = {{ {known(key, method)} }} }}" for method in profile]
        triggers += [f"{name}_has_new_method_trigger = {{", "\t" + (news[0] if len(news) == 1 else "OR = { " + " ".join(news) + " }"), "}"]
        # 2026-12-16 (Daniel, option 2): on a book core in the reader's rite, the first
        # Read is plain: no reading recorded or offered, no depth. Tracks open after it.
        read_before = f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }}"
        tracks = f"OR = {{ {name}_core_trigger = no {read_before} }}"
        effects += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} {name}_core_trigger = yes NOT = {{ {read_before} }} }} "
                    f"add_to_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }}"]
        for method in profile:
            number = METHODS[method][0]
            effects += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} {name}_method = {number} {tracks} NOT = {{ {known(key, method)} }} }}",
                        f"\t\tadd_to_variable_list = {{ name = kehillah_mastery_{method}_works target = flag:{key} }}",
                        f"\t\tif = {{ limit = {{ NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} }} }} add_to_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }}",
                        f"\t\tif = {{ limit = {{ always = $REPORT$ }} set_variable = {{ name = kehillah_study_learned_method value = {number} }} }}",
                        # 2026-12-14 study rework, stage 2: a sacred text (Foundational or higher in
                        # the rite) is read only through a reading already open, which it records.
                        f"\t\tif = {{ limit = {{ {name}_sacred_trigger = yes }} kehillah_reading_know_effect = {{ M = {method} }} }}"]
            # 2026-12-12: the 12-10 pioneer event (rite state Unknown or Emerging) is
            # replaced by crossing the rite's frontier (kehillah_depth_crossed_effect).
            effects += ["\t}"]
            # Any other book offers its reading through the Read event, on every successful
            # Read until the reader learns it (scripts/kehillah_reading_read.py).
            # Books that teach no reading (spec D6-D7) offer none; Iyyun on the Oral Torah is
            # opposed by Karaite and Samaritan traditions (E3).
            oral = (" NOT = { rite ?= { OR = { kehillah_rite_toric_trigger = yes kehillah_rite_samaritan_trigger = yes } } }"
                    if is_oral_torah(key) and method == "iyyun" else "")
            if key not in NO_TEACH:
                effects += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} {name}_method = {number} {tracks} {name}_sacred_trigger = no{oral} }} "
                            f"kehillah_reading_read_offer_effect = {{ M = {method} ID = {number} WORK = {key} }} }}"]
    effects += ["\tkehillah_record_primary_reading_effect = { WORK = $WORK$ }", "}"]
    for method in METHODS:
        works = [key for key, profile in profiles.items() if method in profile]
        matches = [f"AND = {{ var:kehillah_study_current_work ?= flag:{key} kehillah_reading_{key}_{method}_offered_trigger = yes }}" for key in works]
        body = matches[0] if len(matches) == 1 else "OR = { " + " ".join(matches) + " }"
        triggers += [f"kehillah_current_reading_allows_{method}_trigger = {{ {body} }}"]
    triggers += ["kehillah_current_reading_has_methods_trigger = {", "\tOR = {"]
    triggers += [f"\t\tvar:kehillah_study_current_work ?= flag:{key}" for key in profiles]
    triggers += ["\t}", "}"]
    talmud = [key for key in profiles if key.startswith(("work_bavli_", "work_yerushalmi_"))]
    triggers += ["kehillah_current_talmud_unguided_trigger = {", "\tOR = {"]
    # 2026-12-16 (Daniel: the note says my teacher doesn't know "this way of
    # reading" before I have chosen one). Shown when no reading the book
    # offers has a teacher or commentary for you, so it holds before choosing.
    triggers += [f"\t\tAND = {{ var:kehillah_study_current_work ?= flag:{key} "
                 + " ".join(f"kehillah_reading_{key}_{m}_aid = 0" for m in profiles[key])
                 + " }" for key in talmud]
    triggers += ["\t}", "}"]
    # 2026-12-10: the opening event previews each method's odds through these.
    values += ["# Reader scope: the open course's method and its aid, whatever the work.",
               "kehillah_reading_current_method = {", "\tvalue = 0"]
    values += [f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} }} value = kehillah_reading_{key}_method }}" for key in profiles]
    values += ["}", "kehillah_reading_current_aid = {", "\tvalue = 0"]
    values += [f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} }} value = kehillah_reading_{key}_aid }}" for key in profiles]
    values += ["}"]
    # 2026-12-10: the exceptional path and the pioneer spark (docs/spec/2026-12-10-reading-traditions.md).
    core = [key for key in profiles if is_core(key)]
    effects += ["", "# Reader scope: save a living master of the open course's reading on its work",
                "# as scope:kehillah_reading_sage (the visiting-sage event).",
                "kehillah_reading_find_sage_effect = {", "\tsave_scope_as = kehillah_reading_sage_student"]
    for key in profiles:
        for method in profiles[key]:
            number = METHODS[method][0]
            effects += [f"\tif = {{ limit = {{ var:kehillah_study_current_work ?= flag:{key} kehillah_reading_{key}_method = {number} kehillah_reading_{key}_core_trigger = yes }}",
                        f"\t\trandom_in_global_list = {{ variable = kehillah_reading_masters_{method} "
                        f"limit = {{ is_alive = yes is_imprisoned = no NOT = {{ this = scope:kehillah_reading_sage_student }} kehillah_reading_{key}_{method}_teacher_trigger = yes }} "
                        "save_scope_as = kehillah_reading_sage }", "\t}"]
    effects += ["}", "", "# Reader scope: the pioneer's spark, in the form that comments on the work.",
                "kehillah_reading_pioneer_spark_effect = {"]
    for key in core:
        form = "torah" if key.startswith("work_tanakh_") else "yerushalmi" if key.startswith("work_yerushalmi_") else "talmud"
        disc = "parshanut" if form == "torah" else "talmudics"
        effects += [f"\tif = {{ limit = {{ var:kehillah_reading_pioneer_work ?= flag:{key} }} kehillah_spark_set_{form}_effect = {{ WORK = flag:{key} }} set_variable = {{ name = kehillah_spark_{disc}_tier value = 3 }} }}"]
    effects += ["}"]
    loc = ["l_english:"]
    sources = sorted({source for profile in profiles.values() for aids in profile.values() for source in aids})
    for source in sources:
        loc += [f' kehillah_reading_mastered_{source}:0 "Mastered $kehillah_lib_name_{source}$"',
                f' kehillah_reading_copy_{source}:0 "$kehillah_lib_name_{source}$ on hand"']
    custom = header + ["KehillahLearnedReadingMethod = {", "\ttype = character"]
    for method, (number, _) in METHODS.items():
        option = reading_option_label(method, number, READING_ACTION[method])
        loc += [f' kehillah_reading_choose_{method}:0 "{option}"']
        custom += [f"\ttext = {{ trigger = {{ var:kehillah_study_learned_method ?= {number} }} localization_key = kehillah_reading_name_{method} }}"]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}"]
    # A first Read is Fundamentals; only later core courses name a reading and depth.
    from kehillah_study_presentation import suffix_lines
    suffix_custom, suffix_loc = suffix_lines(METHODS)
    custom += suffix_custom
    loc += suffix_loc
    # 2026-12-10: the pioneer's reading and the open course's reading, by name.
    custom += ["KehillahPioneerReading = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_reading_pioneer_offer ?= {number} }} localization_key = kehillah_reading_name_{method} }}"
               for method, (number, _) in METHODS.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}"]
    custom += ["KehillahCurrentReadingName = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ kehillah_reading_current_method = {number} }} localization_key = kehillah_reading_name_{method} }}"
               for method, (number, _) in METHODS.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}"]
    custom += ["KehillahSuggestedReadingMethod = {", "\ttype = character"]
    custom += [f"\ttext = {{ trigger = {{ var:kehillah_reading_preview_default ?= {number} }} localization_key = kehillah_reading_name_{method} }}"
               for method, (number, _) in METHODS.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_name_default }", "}"]
    write_traditions(METHODS, profiles, works_all, order, values, triggers, effects, loc, custom, header)
    values += d_values
    triggers += d_triggers
    effects += d_effects
    loc += d_loc
    write(root / "common/script_values/kehillah_mastery_methods_generated_values.txt", values)
    write(root / "common/scripted_triggers/kehillah_mastery_methods_generated_triggers.txt", triggers)
    write(root / "common/scripted_effects/kehillah_mastery_methods_generated_effects.txt", effects)
    custom += d_custom
    write(root / "common/customizable_localization/kehillah_mastery_methods_custom_loc.txt", custom)
    write(root / "localization/english/kehillah_mastery_methods_generated_l_english.yml", loc)
    # 2026-12-14: the Learning window's lists, values and loc (own files).
    write_learning(root, write, header, METHODS, profiles, order)
