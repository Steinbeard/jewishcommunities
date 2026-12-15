"""Reading traditions (docs/spec/2026-12-10-reading-traditions.md).

Families, each work's primary reading, carriers, rite states and their yearly
trend, a reader's known readings, and the four display slots per work.
Called from kehillah_mastery_methods.write_methods.
"""

FAMILY = {
    "midrash": "exposition", "pshat": "analysis", "homiletics": "preaching",
    "esoteric": "esoteric", "iyyun": "analysis", "pesak": "law", "aggadah": "preaching",
    "philosophy": "analysis", "tradition": "law", "devotion": "preaching", "mysticism": "esoteric",
}
FAMILY_FORMAT = {
    "analysis": "color_light_blue", "law": "color_light_red", "preaching": "color_goldy_yellow",
    "exposition": "color_green", "esoteric": "color_porple",
}
# 2026-12-10 (Daniel: "keep the 11 names as flavor, but make the generic names
# prominent"): the family is the reading's plain-language name, shown first.
# 2026-12-11 (Daniel: "make the flavored names the ones that are shown, and the
# category shown in the tooltip and via the color"): the library row shows
# these short names in the family colour; the tooltip gives the full name and
# family. Sod is the S of PaRDeS, the hidden sense.
SHORT_NAME = {
    "midrash": "Midrash", "pshat": "Peshat", "homiletics": "Homiletics", "esoteric": "Sod",
    "iyyun": "Iyyun", "pesak": "Pesak", "aggadah": "Aggadah", "philosophy": "Philosophy",
    "tradition": "Tradition", "devotion": "Devotion", "mysticism": "Mysticism",
}

FAMILY_NAME = {
    "analysis": "Analysis", "law": "Law", "preaching": "Preaching",
    "exposition": "Exposition", "esoteric": "Esoteric",
}
STATE_NAME = ("Unknown", "Emerging", "Recognized", "Normative")
# 2026-12-13: the one-line "what it is" of the shared reading tooltip.
about_short = {
    "analysis": "What the text says, and why it says it.",
    "law": "What the text requires, and how to defend it.",
    "preaching": "What the text asks of the heart.",
    "exposition": "Scripture opened verse by verse through the sages' midrash.",
    "esoteric": "The hidden order beneath the words, kept for the few.",
}

# Works with one fixed reading: the reading each practises. Canonical texts and
# the pilot works of thought keep their multi-reading profiles instead.
PRIMARY = {
    # Law: codes, responsa, liturgical law and the commandments.
    **dict.fromkeys((
        "halakhot_gedolot", "seder_rav_amram", "anan_sefer_hamitzvot", "kitab_alanwar",
        "hilkhot_harif", "mishneh_torah", "sefer_mitzvot_gadol", "or_zarua", "sefer_hachinukh",
        "arbaah_turim", "maggid_mishneh", "machzor_vitry", "sefer_hamanhig", "responsa_maharam",
        "responsa_rashba", "levi_ben_yefet_mitzvot", "eshkol_hakofer", "teezaza_sanbat"), "pesak"),
    # Analysis of the Oral Torah.
    **dict.fromkeys(("mishnah", "tosefta", "rabbenu_hananel", "rashi_talmud", "tosafot", "siponto_zeraim"), "iyyun"),
    # Midrash: halakhic and aggadic midrash on Scripture.
    **dict.fromkeys((
        "mekhilta", "genesis_rabbah", "pirkei_derabbi_eliezer", "sifra", "sifre_numbers",
        "sifre_deuteronomy", "seder_olam_rabbah", "leviticus_rabbah", "lamentations_rabbah",
        "lekach_tov", "targum_pseudo_jonathan"), "midrash"),
    **dict.fromkeys(("tanhuma", "pesikta_derav_kahana"), "homiletics"),
    # The plain sense: targumim, grammar and contextual commentary.
    **dict.fromkeys((
        "targum_onkelos", "targum_jonathan", "yefet_commentary", "rashi_torah", "ibn_ezra_torah",
        "sefer_hamivhar", "salmon_ben_jeroham_commentary", "agron_david_al_fasi", "radak_shorashim",
        "samaritan_targum", "samaritan_pentateuch", "orit"), "pshat"),
    "ramban_torah": "esoteric",
    **dict.fromkeys(("sefer_habahir", "shiur_qomah", "sefer_harazim"), "mysticism"),
    **dict.fromkeys((
        "mekor_hayyim", "theology_of_aristotle", "galen_de_usu_partium", "philo_allegorical",
        "milhamot_hashem", "etz_hayyim_karaite", "ibn_tibbon_moreh", "memar_marqah"), "philosophy"),
    **dict.fromkeys((
        "sefer_hasidim", "maalot_hamiddot", "avot_derabbi_natan", "diwan_dunash",
        "diwan_samuel_hanagid", "diwan_ibn_gabirol", "defter"), "devotion"),
    **dict.fromkeys(("iggeret_rav_sherira", "sefer_haqabbalah", "sefer_haberit", "toldot_yeshu"), "tradition"),
}
PRIMARY = {f"work_{key}": method for key, method in PRIMARY.items()}

# 2026-12-10: a second reading, of another family, that a work opens once it is
# Esteemed or better in the reader's rite (the slot rule of spec section 3). These
# works become two-reading profiles; the rest keep their one reading.
SECONDARY = {f"work_{key}": method for key, method in {
    "rashi_torah": "midrash", "ibn_ezra_torah": "esoteric", "ramban_torah": "pshat",
    "lekach_tov": "pshat", "yefet_commentary": "pesak", "sefer_hamivhar": "pesak",
    "genesis_rabbah": "homiletics", "leviticus_rabbah": "homiletics", "tanhuma": "midrash",
    "pesikta_derav_kahana": "midrash", "pirkei_derabbi_eliezer": "aggadah", "mekhilta": "pesak",
    "sifra": "pesak", "mishnah": "pesak", "tosafot": "pesak", "avot_derabbi_natan": "midrash",
    "mishneh_torah": "philosophy", "seder_rav_amram": "devotion", "machzor_vitry": "devotion",
    "kitab_alanwar": "philosophy", "sefer_haqabbalah": "philosophy", "sefer_hasidim": "pesak",
    "mekor_hayyim": "mysticism",
}.items()}
assert all(FAMILY[SECONDARY[key]] != FAMILY[PRIMARY[key]] for key in SECONDARY), "second reading shares a family"

# Family frames on the icon and ribbon strips: frame = (family - 1) * 3 + state,
# state 1 offered (outline), 2 mastered (filled), 3 foreign (dim).
FAMILY_INDEX = {"analysis": 1, "law": 2, "preaching": 3, "exposition": 4, "esoteric": 5}


def icon_frame(method, state):
    return (FAMILY_INDEX[FAMILY[method]] - 1) * 3 + state


# Authored works: the reading a book carries, set when it is written (by its form,
# or the pioneer reading of its author). Stored as global kehillah_wk_<slot>_reading.
AUTHORED_PREFIX = "work_authored_"

# A rite that rejects the Oral Torah or derash keeps these readings at Emerging.
SCRIPTURE_ONLY_BLOCK = ("midrash", "aggadah", "iyyun")
ESOTERIC = ("esoteric", "mysticism")
THRESHOLDS = (8, 20, 45)      # Emerging, Recognized, Normative
FALL_BELOW = (5, 13, 30)      # leave Emerging, Recognized, Normative
WEIGHTS = ((9, "kehillah_reading_weight_canon"), (8, "kehillah_reading_weight_authoritative"),
           (7, "kehillah_reading_weight_esteemed"), (6, "kehillah_reading_weight_celebrated"),
           (5, "kehillah_reading_weight_popular"))


def readings_of(key, profiles):
    """The readings a work affords, primary first."""
    if key in profiles:
        return list(profiles[key])
    if key in PRIMARY:
        return [PRIMARY[key]]
    return []


def carriers(profiles, works):
    """Reading -> works that practise it. Talmuds and works of thought carry their own
    readings; every commentary or aid carries the readings it guides."""
    out = {}
    for key, profile in profiles.items():
        for method, sources in profile.items():
            if key.startswith(("work_bavli_", "work_yerushalmi_")) or not key.startswith("work_tanakh_"):
                out.setdefault(method, set()).add(key)
            out.setdefault(method, set()).update(sources)
    for key, method in PRIMARY.items():
        if key not in profiles:
            out.setdefault(method, set()).add(key)
    return {method: sorted(keys & set(works)) for method, keys in out.items()}


def single_primary(profiles):
    """Works with one fixed reading (not a profile)."""
    return {key: method for key, method in PRIMARY.items() if key not in profiles}


def known_trigger(method):
    return f"kehillah_reading_known_{method}_trigger = yes"


def write_reading_notices(methods, carry, authored, effects, loc):
    # Snapshot the contributors only when a rite changes state. The scholar
    # count is uncapped, while the recognition score still caps its weight.
    book_keys = sorted(set(authored).union(*carry.values()))
    book_ids = {key: index for index, key in enumerate(book_keys, 1)}
    effects += [
        "kehillah_reading_notice_book_effect = {",
        "\tif = {",
        "\t\tlimit = { kehillah_lib_available_$WORK$_trigger = yes kehillah_lib_rite_standing_$WORK$ >= 5 }",
        "\t\tchange_local_variable = { name = kr_notice_books add = 1 }",
        "\t\tif = {",
        "\t\t\tlimit = { kehillah_lib_rite_standing_$WORK$ > local_var:kr_notice_tier }",
        "\t\t\tset_local_variable = { name = kr_notice_tier value = kehillah_lib_rite_standing_$WORK$ }",
        "\t\t\tsave_scope_value_as = { name = kr_notice_book value = $INDEX$ }",
        "\t\t}",
        "\t}",
        "}", "",
        "kehillah_reading_notice_effect = {",
        "\tset_local_variable = { name = kr_notice_books value = 0 }",
        "\tset_local_variable = { name = kr_notice_tier value = 0 }",
        "\tset_local_variable = { name = kr_notice_scholars value = 0 }",
        "\tevery_in_global_list = {",
        "\t\tvariable = kehillah_reading_masters_$M$",
        "\t\tlimit = { is_alive = yes rite ?= scope:kehillah_reading_changed_rite }",
        "\t\tchange_local_variable = { name = kr_notice_scholars add = 1 }",
        "\t}",
        "\tkehillah_reading_notice_books_$M$_effect = yes",
        "\tkehillah_reading_notice_authored_effect = { METHOD = $METHOD$ }",
        "\tsave_scope_value_as = { name = kr_notice_scholars value = local_var:kr_notice_scholars }",
        "\tsave_scope_value_as = { name = kr_notice_books value = local_var:kr_notice_books }",
        "\tsave_scope_value_as = { name = kr_notice_tier value = local_var:kr_notice_tier }",
        "\tsave_scope_value_as = { name = kr_notice_state value = local_var:kr_new }",
        "\tevery_player = {",
        "\t\tlimit = { rite ?= scope:kehillah_reading_changed_rite }",
        "\t\tif = { limit = { local_var:kr_new > local_var:kr_old } kehillah_reading_send_notice_effect = { M = $M$ DIR = rise } }",
        "\t\telse = { kehillah_reading_send_notice_effect = { M = $M$ DIR = fall } }",
        "\t}",
        "}", "",
        "kehillah_reading_send_notice_effect = {",
        "\tsend_interface_message = {",
        "\t\ttype = msg_kehillah_reading_$DIR$",
        "\t\ttitle = kehillah_reading_notice_$DIR$_$M$",
        "\t\tdesc = {",
    ]
    for state in range(4):
        effects.append(f"\t\t\ttriggered_desc = {{ trigger = {{ scope:kr_notice_state = {state} }} desc = kehillah_reading_notice_$M$_state_{state} }}")
    effects += [
        "\t\t\tdesc = kehillah_reading_notice_scholars",
        "\t\t\ttriggered_desc = { trigger = { scope:kr_notice_books > 0 } desc = kehillah_reading_notice_books }",
        "\t\t}",
        "\t}",
        "}", "",
    ]
    effects.append("kehillah_reading_notice_authored_effect = {")
    for key in authored:
        effects.append(f"\tif = {{ limit = {{ global_var:kehillah_wk_{key}_reading ?= $METHOD$ }} kehillah_reading_notice_book_effect = {{ WORK = {key} INDEX = {book_ids[key]} }} }}")
    effects += ["}", ""]

    rite = "[ROOT.Char.GetRite.GetNameNoTooltip]"
    for method, (_, label) in methods.items():
        name = "Midrashic Interpretation" if method == "midrash" else label
        subject = (
            "Midrashic study of #tooltip:kehillah_lib_tt_work_tanakh_torah #L Torah#!#!"
            if method == "midrash" else name
        )
        loc += [
            f' kehillah_reading_notice_rise_{method}:0 "{name} Gains Status in {rite}"',
            f' kehillah_reading_notice_fall_{method}:0 "{name} Loses Status in {rite}"',
        ]
        for state, state_name in enumerate(STATE_NAME):
            loc.append(f' kehillah_reading_notice_{method}_state_{state}:0 "{subject} is now {state_name} in the rite."')
        effects.append(f"kehillah_reading_notice_books_{method}_effect = {{")
        for key in carry.get(method, ()):
            effects.append(f"\tkehillah_reading_notice_book_effect = {{ WORK = {key} INDEX = {book_ids[key]} }}")
        effects += ["}", ""]

    book = "Localize(Concatenate('kehillah_reading_notice_book_', IntToString(FixedPointToInt(SCOPE.GetValue('kr_notice_book')))))"
    tier = "Localize(Concatenate('KEHILLAH_STANDING_', IntToString(FixedPointToInt(SCOPE.GetValue('kr_notice_tier')))))"
    loc += [
        ' message_filter_kehillah_reading_milestone:0 "Rite Reading Milestones"',
        ' message_filter_kehillah_reading_milestone_desc:0 "A reading method gains or loses status in your rite."',
        ' kehillah_reading_notice_scholars:0 "\\nLiving scholars in the rite who have mastered it: [SCOPE.GetValue(\'kr_notice_scholars\')|0]"',
        f' kehillah_reading_notice_books:0 "\\nSupporting works: [SCOPE.GetValue(\'kr_notice_books\')|0], including [{book}] ([{tier}])."',
    ]
    loc += [f' kehillah_reading_notice_book_{index}:0 "$kehillah_lib_name_{key}$"' for key, index in book_ids.items()]


def write_traditions(methods, profiles, works, order, values, triggers, effects, loc, custom, header):
    assert set(FAMILY) == set(methods) == set(SHORT_NAME)
    assert all(key in works for key in PRIMARY), [k for k in PRIMARY if k not in works]
    carry = carriers(profiles, works)
    authored = [key for key in order if key.startswith(AUTHORED_PREFIX)]
    ids = {method: number for method, (number, _) in methods.items()}

    # ---- Authored works: each written book carries one reading ----------------
    for key in authored:
        weight = " ".join(
            f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ kehillah_lib_rite_standing_{key} >= {tier} }} value = {name} }}"
            for i, (tier, name) in enumerate(WEIGHTS))
        values += [f"kehillah_reading_authored_weight_{key} = {{ value = 0 if = {{ limit = {{ kehillah_lib_available_{key}_trigger = yes }} {weight} }} }}"]

    # ---- Rite scope: trend scores ------------------------------------------
    values += ["", "# ---- Reading traditions: rite scope (2026-12-10) ----",
               "kehillah_reading_weight_canon = 12", "kehillah_reading_weight_authoritative = 8",
               "kehillah_reading_weight_esteemed = 5", "kehillah_reading_weight_celebrated = 3",
               "kehillah_reading_weight_popular = 1", "kehillah_reading_master_weight = 2",
               "kehillah_reading_master_cap = 20"]
    for index, threshold in enumerate(THRESHOLDS, 1):
        values += [f"kehillah_reading_threshold_{index} = {threshold}"]
    for index, threshold in enumerate(FALL_BELOW, 1):
        values += [f"kehillah_reading_fall_below_{index} = {threshold}"]
    # 2026-12-11: the score is split into its parts (classic books, books
    # written in play, scholars) so the debug window can show each.
    for method in methods:
        values += [f"kehillah_reading_trend_{method} = {{ value = kehillah_reading_books_{method} add = kehillah_reading_new_books_{method} add = kehillah_reading_scholars_{method} }}"]
        values += [f"kehillah_reading_books_{method} = {{", "\tvalue = 0"]
        for key in carry.get(method, []):
            weight = " ".join(
                f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ kehillah_lib_rite_standing_{key} >= {tier} }} value = {name} }}"
                for i, (tier, name) in enumerate(WEIGHTS))
            values += [f"\tif = {{ limit = {{ kehillah_lib_available_{key}_trigger = yes }} add = {{ value = 0 {weight} }} }}"]
        values += ["}", f"kehillah_reading_new_books_{method} = {{", "\tvalue = 0"]
        for key in authored:
            values += [f"\tif = {{ limit = {{ global_var:kehillah_wk_{key}_reading ?= {ids[method]} }} add = kehillah_reading_authored_weight_{key} }}"]
        values += ["}", f"kehillah_reading_scholars_{method} = {{", "\tvalue = 0", "\tadd = {", "\t\tvalue = 0",
                   "\t\tif = {", "\t\t\tlimit = { save_temporary_scope_as = kehillah_reading_trend_rite }",
                   f"\t\t\tevery_in_global_list = {{ variable = kehillah_reading_masters_{method} "
                   "limit = { is_alive = yes rite ?= scope:kehillah_reading_trend_rite } add = kehillah_reading_master_weight }",
                   "\t\t}", "\t\tmax = kehillah_reading_master_cap", "\t}", "}"]

    # ---- Rite scope: the yearly update ---------------------------------------
    effects += ["", "# ---- Reading traditions: rite scope. SILENT = yes at game start (no hysteresis, no toasts). ----",
                "kehillah_reading_update_rite_states_effect = {"]
    for method in methods:
        effects += [f"\tkehillah_reading_update_one_state_effect = {{ M = {method} METHOD = {ids[method]} SILENT = $SILENT$ }}"]
    effects += ["}", ""]
    # One reading: score, doctrine cap, hysteresis, then a toast to the rite's players on change.
    effects += ["kehillah_reading_update_one_state_effect = {",
                "\tset_local_variable = { name = kr_score value = kehillah_reading_trend_$M$ }",
                "\t# The rite readings panel's arrow compares this year's score with last year's.",
                "\tif = { limit = { has_variable = kehillah_reading_score_$M$ } set_variable = { name = kehillah_reading_prev_score_$M$ value = var:kehillah_reading_score_$M$ } }",
                "\telse = { set_variable = { name = kehillah_reading_prev_score_$M$ value = local_var:kr_score } }",
                "\tset_variable = { name = kehillah_reading_score_$M$ value = local_var:kr_score }",
                "\tset_local_variable = { name = kr_target value = 0 }",
                "\tif = { limit = { local_var:kr_score >= kehillah_reading_threshold_1 } set_local_variable = { name = kr_target value = 1 } }",
                "\tif = { limit = { local_var:kr_score >= kehillah_reading_threshold_2 } set_local_variable = { name = kr_target value = 2 } }",
                "\tif = { limit = { local_var:kr_score >= kehillah_reading_threshold_3 } set_local_variable = { name = kr_target value = 3 } }",
                "\tif = { limit = { kehillah_reading_doctrine_caps_$M$_trigger = yes local_var:kr_target > 1 } set_local_variable = { name = kr_target value = 1 } }",
                "\tset_local_variable = { name = kr_old value = 0 }",
                "\tif = { limit = { has_variable = kehillah_reading_state_$M$ } set_local_variable = { name = kr_old value = var:kehillah_reading_state_$M$ } }",
                "\tset_local_variable = { name = kr_new value = local_var:kr_old }",
                "\tif = { limit = { always = $SILENT$ } set_local_variable = { name = kr_new value = local_var:kr_target } }",
                "\telse_if = { limit = { local_var:kr_target > local_var:kr_old } set_local_variable = { name = kr_new value = local_var:kr_target } }",
                "\telse_if = {",
                "\t\tlimit = {",
                "\t\t\tlocal_var:kr_target < local_var:kr_old",
                "\t\t\tOR = {",
                "\t\t\t\tAND = { local_var:kr_old = 3 local_var:kr_score < kehillah_reading_fall_below_3 }",
                "\t\t\t\tAND = { local_var:kr_old = 2 local_var:kr_score < kehillah_reading_fall_below_2 }",
                "\t\t\t\tAND = { local_var:kr_old = 1 local_var:kr_score < kehillah_reading_fall_below_1 }",
                "\t\t\t}",
                "\t\t}",
                "\t\tset_local_variable = { name = kr_new value = local_var:kr_target }",
                "\t}",
                "\tset_variable = { name = kehillah_reading_state_$M$ value = local_var:kr_new }",
                "\tif = {",
                "\t\tlimit = { NOT = { always = $SILENT$ } NOT = { local_var:kr_new = local_var:kr_old } }",
                "\t\tsave_scope_as = kehillah_reading_changed_rite",
                "\t\tif = {",
                "\t\t\tlimit = { any_player = { rite ?= scope:kehillah_reading_changed_rite } }",
                "\t\t\tkehillah_reading_notice_effect = { M = $M$ METHOD = $METHOD$ }",
                "\t\t}",
                "\t}",
                "}", ""]
    for method in methods:
        cap = []
        if method in SCRIPTURE_ONLY_BLOCK:
            cap.append("kehillah_rite_toric_trigger = yes")
            cap.append("kehillah_rite_samaritan_trigger = yes")
        if method in ESOTERIC:
            cap.append("NOT = { rite_has_tenet = tenet_esotericism }")
        body = ("always = no" if not cap else cap[0] if len(cap) == 1 else "OR = { " + " ".join(cap) + " }")
        triggers += [f"kehillah_reading_doctrine_caps_{method}_trigger = {{ {body} }}"]
    write_reading_notices(methods, carry, authored, effects, loc)
    effects += ["# Every living Jewish rite. Global scope.",
                "kehillah_reading_update_all_rites_effect = {",
                "\treligion:judaism_religion = {",
                "\t\tevery_faith = {",
                "\t\t\tevery_faith_rite = {",
                "\t\t\t\tlimit = { is_inactive_rite = no }",
                "\t\t\t\tkehillah_reading_update_rite_states_effect = { SILENT = $SILENT$ }",
                "\t\t\t}", "\t\t}", "\t}", "}", ""]
    # 2026-12-10 live test: Minhag Ashkenaz, Sepharad and Yerushalmi are made by
    # the Synod's own game-start hook, which can run after the library's, and a
    # Synod can found a rite in play. Each founding calls this, so a new rite
    # is scored at once instead of a year later. Before the library's own seed
    # it does nothing: that seed scores every rite.
    effects += ["# Rites not yet scored (just founded). Any scope.",
                "kehillah_reading_update_new_rites_effect = {",
                "\tif = {",
                "\t\tlimit = { has_global_variable = kehillah_reading_traditions_seeded }",
                "\t\treligion:judaism_religion = {",
                "\t\t\tevery_faith = {",
                "\t\t\t\tevery_faith_rite = {",
                "\t\t\t\t\tlimit = { is_inactive_rite = no NOT = { has_variable = kehillah_reading_state_midrash } }",
                "\t\t\t\t\tkehillah_reading_update_rite_states_effect = { SILENT = yes }",
                "\t\t\t\t}", "\t\t\t}", "\t\t}", "\t}", "}", ""]

    # ---- Character scope: rite state, knowledge ------------------------------
    values += ["", "# ---- Reading traditions: character scope ----"]
    for method in methods:
        values += [f"kehillah_reading_rite_state_{method} = {{", "\tvalue = 0",
                   f"\tif = {{ limit = {{ rite ?= {{ has_variable = kehillah_reading_state_{method} }} }} value = rite.var:kehillah_reading_state_{method} }}", "}",
                   # 0 steady, 1 rising, 2 falling (this year's score against last year's).
                   f"kehillah_reading_rite_trend_{method} = {{", "\tvalue = 0",
                   f"\tif = {{ limit = {{ rite ?= {{ has_variable = kehillah_reading_prev_score_{method} "
                   f"var:kehillah_reading_score_{method} > var:kehillah_reading_prev_score_{method} }} }} value = 1 }}",
                   f"\telse_if = {{ limit = {{ rite ?= {{ has_variable = kehillah_reading_prev_score_{method} "
                   f"var:kehillah_reading_score_{method} < var:kehillah_reading_prev_score_{method} }} }} value = 2 }}", "}"]
        personal = f"is_target_in_variable_list = {{ name = kehillah_known_readings target = flag:{method} }}"
        extra = ""
        if method in ESOTERIC:
            # A personal Esotericism opens what the rite holds only as Emerging.
            extra = f" AND = {{ has_personal_tenet = tenet_esotericism kehillah_reading_rite_state_{method} >= 1 }}"
        if method == "pshat":
            # 2026-12-12 (docs/spec/2026-12-12-mastery-depth-and-lineages.md, section 4):
            # Peshat is a base reading of the Rabbanite tradition. Without grammars
            # or a teacher it stays shallow: its depth is the hard part, not access.
            extra += " rite ?= { kehillah_rite_rabbanite_trigger = yes }"
        triggers += [f"kehillah_reading_known_{method}_trigger = {{ OR = {{ kehillah_reading_rite_state_{method} >= 2 {personal}{extra} }} }}"]

    # Reader scope: the study partner knows the reading of the open course.
    triggers += ["kehillah_reading_partner_knows_current_trigger = {", "\tOR = {"]
    triggers += [f"\t\tAND = {{ kehillah_reading_current_method = {methods[m][0]} var:kehillah_study_chavrusa ?= {{ {known_trigger(m)} }} }}" for m in methods]
    triggers += ["\t}", "}"]

    # ---- Character scope: what each multi-reading work offers -----------------
    for key, profile in profiles.items():
        name = f"kehillah_reading_{key}"
        values += [f"{name}_slots = {{", "\tvalue = 1",
                   f"\tif = {{ limit = {{ kehillah_lib_standing_{key} >= 9 }} value = 9 }}",
                   f"\telse_if = {{ limit = {{ kehillah_lib_standing_{key} >= 7 }} value = 2 }}", "}"]
        methods_here = list(profile)
        for index, method in enumerate(methods_here):
            values += [f"{name}_{method}_rank = {{", "\tvalue = 0",
                       *[f"\tif = {{ limit = {{ {known_trigger(prior)} }} add = 1 }}" for prior in methods_here[:index]], "}"]
            triggers += [f"{name}_{method}_offered_trigger = {{ {known_trigger(method)} {name}_{method}_rank < {name}_slots }}"]
        values += [f"{name}_offered_count = {{", "\tvalue = 0",
                   *[f"\tif = {{ limit = {{ {name}_{method}_offered_trigger = yes }} add = 1 }}" for method in methods_here], "}"]
    triggers += ["# The open course offers a choice of two readings or more.",
                 "kehillah_current_reading_has_choice_trigger = {", "\tOR = {",
                 *[f"\t\tAND = {{ var:kehillah_study_current_work ?= flag:{key} kehillah_reading_{key}_offered_count >= 2 }}" for key in profiles],
                 "\t}", "}"]

    # ---- Display slots: four per work, code = reading id * 10 + state ----------
    # state 1 offered, 2 mastered and recognized, 3 mastered but foreign to the rite,
    # 4 (2026-12-11) a reading the work has that is not open to this reader: shown grey.
    values += ["", "# Library rows: kehillah_lib_reading_slot_<work>_<n> (character scope).",
               "# kehillah_lib_reading_icon_<work>_<n>: the frame on the family icon and ribbon strips.",
               "# kehillah_lib_reading_done/open_<work>: the ledger fraction (mastered / shown)."]
    frames = {code: icon_frame(method, code % 10) for method, (number, _) in methods.items() for code in
              (number * 10 + 1, number * 10 + 2, number * 10 + 3)}
    for key in order:
        if key.startswith(AUTHORED_PREFIX):
            # One reading, chosen when the book is written.
            reading = f"global_var:kehillah_wk_{key}_reading"
            mastered = f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }}"
            values += [f"kehillah_lib_reading_count_{key} = {{ value = 0 if = {{ limit = {{ has_global_variable = kehillah_wk_{key}_reading }} value = 1 }} }}",
                       f"kehillah_lib_reading_slot_{key}_1 = {{", "\tvalue = 0"]
            for i, (method, number) in enumerate(ids.items()):
                values += [f"\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ {reading} ?= {number} }}",
                           f"\t\tvalue = {number * 10 + 1}",
                           f"\t\tif = {{ limit = {{ {mastered} kehillah_reading_rite_state_{method} >= 2 }} value = {number * 10 + 2} }}",
                           f"\t\telse_if = {{ limit = {{ {mastered} }} value = {number * 10 + 3} }}", "\t}"]
            values += ["}"]
            values += [f"kehillah_lib_reading_slot_{key}_{slot} = {{ value = 0 }}" for slot in range(2, 5)]
            values += [f"kehillah_lib_reading_icon_{key}_1 = {{", "\tvalue = 0",
                       *[f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_1 = {code} }} value = {frame} }}" for code, frame in frames.items()], "}"]
            values += [f"kehillah_lib_reading_icon_{key}_{slot} = {{ value = 0 }}" for slot in range(2, 5)]
            values += [f"kehillah_lib_reading_done_{key} = {{ value = 0 if = {{ limit = {{ kehillah_lib_reading_icon_{key}_1 > 0 {mastered} }} value = 1 }} }}",
                       f"kehillah_lib_reading_ribbon_{key}_1 = {{ value = 0 if = {{ limit = {{ kehillah_lib_reading_icon_{key}_1 > 0 {mastered} }} value = kehillah_lib_reading_icon_{key}_1 }} }}",
                       *[f"kehillah_lib_reading_ribbon_{key}_{slot} = {{ value = 0 }}" for slot in range(2, 5)],
                       f"kehillah_lib_reading_open_{key} = {{ value = kehillah_lib_reading_count_{key} }}"]
            continue
        readings = readings_of(key, profiles)
        values += [f"kehillah_lib_reading_count_{key} = {{ value = {len(readings)} }}"]
        for slot in range(1, 5):
            method = readings[slot - 1] if slot <= len(readings) else None
            if method is None:
                values += [f"kehillah_lib_reading_icon_{key}_{slot} = {{ value = 0 }}",
                           f"kehillah_lib_reading_ribbon_{key}_{slot} = {{ value = 0 }}"]
            else:
                number = methods[method][0]
                values += [f"kehillah_lib_reading_icon_{key}_{slot} = {{", "\tvalue = 0",
                           *[f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} = {number * 10 + s} }} value = {icon_frame(method, s)} }}" for s in (1, 2, 3)], "}"]
                # A ribbon hangs only for a mastered reading.
                values += [f"kehillah_lib_reading_ribbon_{key}_{slot} = {{ value = 0 if = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} > {number * 10 + 1} kehillah_lib_reading_slot_{key}_{slot} < {number * 10 + 4} }} value = kehillah_lib_reading_icon_{key}_{slot} }} }}"]
        values += [f"kehillah_lib_reading_done_{key} = {{", "\tvalue = 0",
                   *[f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} > {methods[readings[slot - 1]][0] * 10 + 1} kehillah_lib_reading_slot_{key}_{slot} < {methods[readings[slot - 1]][0] * 10 + 4} }} add = 1 }}"
                     for slot in range(1, len(readings) + 1)], "}",
                   f"kehillah_lib_reading_open_{key} = {{", "\tvalue = 0",
                   *[f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} > 0 kehillah_lib_reading_slot_{key}_{slot} < {methods[readings[slot - 1]][0] * 10 + 4} }} add = 1 }}" for slot in range(1, len(readings) + 1)], "}"]
        for slot in range(1, 5):
            if slot > len(readings):
                values += [f"kehillah_lib_reading_slot_{key}_{slot} = {{ value = 0 }}"]
                continue
            method = readings[slot - 1]
            number = methods[method][0]
            mastered = f"is_target_in_variable_list = {{ name = kehillah_mastery_{method}_works target = flag:{key} }}"
            if slot == 1:
                legacy = (f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }}" if key not in profiles else
                          f"AND = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} "
                          f"NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }} }}")
                mastered = f"OR = {{ {mastered} {legacy} }}"
            offered = (f"kehillah_reading_{key}_{method}_offered_trigger = yes" if key in profiles else "always = yes")
            values += [f"kehillah_lib_reading_slot_{key}_{slot} = {{", "\tvalue = 0",
                       f"\tif = {{ limit = {{ {mastered} kehillah_reading_rite_state_{method} >= 2 }} value = {number * 10 + 2} }}",
                       f"\telse_if = {{ limit = {{ {mastered} }} value = {number * 10 + 3} }}",
                       f"\telse_if = {{ limit = {{ {offered} }} value = {number * 10 + 1} }}",
                       *([f"\telse = {{ value = {number * 10 + 4} }}"] if key in profiles else []), "}"]

    # ---- 2026-12-12: depth on a core text, per display slot ----------------------
    # dtag: depth * 10 + first (first in the rite to reach it); 0 off a core text.
    # dtt: 1000 + depth * 100 + frontier * 10 + first on a core text; 0 otherwise.
    values += ["", "# Library rows: depth per reading on a core text (scripts/kehillah_reading_traditions.py)."]
    for key in order:
        readings = readings_of(key, profiles) if key in profiles else []
        for slot in range(1, 5):
            method = readings[slot - 1] if slot <= len(readings) else None
            if method is None:
                values += [f"kehillah_lib_reading_dtag_{key}_{slot} = {{ value = 0 }}",
                           f"kehillah_lib_reading_dtt_{key}_{slot} = {{ value = 0 }}"]
                continue
            part = f"kehillah_reading_{key}_{method}"
            core = f"kehillah_reading_{key}_core_trigger = yes"
            values += [f"kehillah_lib_reading_dtag_{key}_{slot} = {{ value = 0 if = {{ limit = {{ {core} {part}_depth > 0 }} value = {{ value = {part}_depth multiply = 10 add = {part}_first }} }} }}",
                       f"kehillah_lib_reading_dtt_{key}_{slot} = {{ value = 0 if = {{ limit = {{ {core} }} value = {{ value = 1000 add = {{ value = {part}_depth multiply = 100 }} add = {{ value = {part}_frontier multiply = 10 }} add = {part}_first }} }} }}"]

    # Book card: the aids for the reader's next step on a core text, as one code
    # 1000 + teacher band * 100 + commentary band * 10 + tools (0 none, 1 some,
    # 2 several); 0 when the work is not a core text for him.
    values += ["", "# Book card: aids for the next step of depth (scripts/kehillah_reading_traditions.py)."]
    for key in order:
        if key not in profiles:
            values += [f"kehillah_lib_aids_code_{key} = {{ value = 0 }}"]
            continue
        n = f"kehillah_reading_{key}"
        values += [f"kehillah_lib_aids_code_{key} = {{", "\tvalue = 0", "\tif = {",
                   f"\t\tlimit = {{ {n}_core_trigger = yes }}", "\t\tvalue = 1000",
                   f"\t\tadd = {{ value = {n}_cur_teacher_band multiply = 100 }}",
                   f"\t\tadd = {{ value = {n}_cur_guide_band multiply = 10 }}",
                   f"\t\tif = {{ limit = {{ {n}_cur_tools_count >= 2 }} add = 2 }}",
                   f"\t\telse_if = {{ limit = {{ {n}_cur_tools_count >= 0.5 }} add = 1 }}", "\t}", "}"]
    for t in range(6):
        for g in range(6):
            for k in range(3):
                loc += [f' kehillah_depth_aids_{1000 + t * 100 + g * 10 + k}:0 "$kehillah_depth_aid_teacher_{t}$ · $kehillah_depth_aid_guide_{g}$ · $kehillah_depth_aid_tools_{k}$"']

    # ---- 2026-12-13: the shared readings widget (library redesign) --------------
    # Daniel approved the mock-up ("Kehillah library redesign mock-up", artboard 2).
    # One code per display slot, character scope, read by the GUI with integer maths:
    #   family * 100000 + core * 10000 + state * 1000 + depth * 100 + frontier * 10 + received
    # family 1-5 (FAMILY_INDEX), core 1 on a core text for this reader, state 1 open,
    # 2 mastered, 3 learned in another rite, 4 closed to you; depth, frontier (the rite's
    # deepest) and received (the deepest a rebbe taught him) 0-5, on a core text only.
    # The marks strip frame is (family - 1) * 4 + state; the pips frame depth * 6 + frontier + 1
    # (kehillah_reading_ui_assets.py). 0: no reading in this slot.
    values += ["", "# Readings widget: one code per slot (scripts/kehillah_reading_traditions.py, 2026-12-13)."]
    for key in order:
        readings = readings_of(key, profiles) if not key.startswith(AUTHORED_PREFIX) else []
        for slot in range(1, 5):
            code = f"kehillah_lib_reading_slot_{key}_{slot}"
            lines = [f"kehillah_lib_reading_view_{key}_{slot} = {{", "\tvalue = 0", "\tif = {", f"\t\tlimit = {{ {code} > 0 }}"]
            if key.startswith(AUTHORED_PREFIX):
                if slot > 1:
                    values += [f"kehillah_lib_reading_view_{key}_{slot} = {{ value = 0 }}"]
                    continue
                for i, (method, number) in enumerate(ids.items()):
                    lines += [f"\t\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ global_var:kehillah_wk_{key}_reading ?= {number} }} value = {FAMILY_INDEX[FAMILY[method]] * 100000} }}"]
                lines += [f"\t\tadd = {{ value = {code} multiply = 1000 }}",
                          *[f"\t\tif = {{ limit = {{ global_var:kehillah_wk_{key}_reading ?= {number} }} subtract = {number * 10000} }}" for method, number in ids.items()]]
            else:
                if slot > len(readings):
                    values += [f"kehillah_lib_reading_view_{key}_{slot} = {{ value = 0 }}"]
                    continue
                method = readings[slot - 1]
                number = methods[method][0]
                lines += [f"\t\tvalue = {FAMILY_INDEX[FAMILY[method]] * 100000}",
                          f"\t\tadd = {{ value = {code} subtract = {number * 10} multiply = 1000 }}"]
                if key in profiles:
                    part = f"kehillah_reading_{key}_{method}"
                    lines += [f"\t\tif = {{", f"\t\t\tlimit = {{ kehillah_reading_{key}_core_trigger = yes }}", "\t\t\tadd = 10000",
                              f"\t\t\tadd = {{ value = {part}_depth multiply = 100 }}",
                              f"\t\t\tadd = {{ value = {part}_frontier multiply = 10 }}",
                              f"\t\t\tif = {{ limit = {{ has_variable = kehillah_received_{key}_{method} }} add = var:kehillah_received_{key}_{method} }}",
                              "\t\t}"]
            values += lines + ["\t}", "}"]
    # Your study on a core text: the deepest reading, as reading id * 10 + depth (0 when
    # none is begun or the work is not a core text for him); and the depth alone, which
    # orders the living masters (kehillah_lib_readers_<work>).
    values += ["", "# Book card and masters: the deepest reading begun on a core text."]
    for key in order:
        if key not in profiles:
            values += [f"kehillah_lib_best_code_{key} = {{ value = 0 }}", f"kehillah_lib_best_depth_{key} = {{ value = 0 }}"]
            continue
        profile = readings_of(key, profiles)
        lines = [f"kehillah_lib_best_depth_{key} = {{", "\tvalue = 0"]
        # min = X raises the value to X when it is lower: the maximum of the depths.
        lines += [f"\tmin = kehillah_reading_{key}_{m}_depth" for m in profile]
        lines += ["}", f"kehillah_lib_best_code_{key} = {{", "\tvalue = 0", "\tif = {",
                  f"\t\tlimit = {{ kehillah_reading_{key}_core_trigger = yes kehillah_lib_best_depth_{key} > 0 }}"]
        for i, m in enumerate(profile):
            lines += [f"\t\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ kehillah_reading_{key}_{m}_depth >= kehillah_lib_best_depth_{key} }} value = {methods[m][0] * 10} }}"]
        lines += [f"\t\tadd = kehillah_lib_best_depth_{key}", "\t}", "}"]
        values += lines
    # 2026-12-13 (Daniel: "show better visually what's known in your rite and what's known in
    # your faith ... what's normal learning and what's frontier"): each faith keeps, per work
    # and card slot, the deepest any of its rites has reached (kehillah_ffront_<work>_<slot>) and
    # that rite (kehillah_ffront_rite_<work>_<slot>, always set once the pass has run, so the
    # pips' hover can name it). Rebuilt with the yearly frontier reckoning.
    ff = []
    for key in order:
        if key in profiles:
            for slot, method in enumerate(readings_of(key, profiles), start=1):
                ff.append((key, slot, method))
    effects += ["", "# Global scope: each Jewish faith's deepest point per work and card slot (2026-12-13).",
                "kehillah_depth_faith_frontiers_effect = {",
                "\treligion:judaism_religion = {", "\t\tevery_faith = {",
                "\t\t\tlimit = { any_faith_rite = { is_inactive_rite = no } }",
                "\t\t\tsave_scope_as = kehillah_ff_faith",
                "\t\t\trandom_faith_rite = { limit = { is_inactive_rite = no } save_scope_as = kehillah_ff_any }",
                "\t\t\tkehillah_depth_faith_frontiers_reset_effect = yes",
                "\t\t\tevery_faith_rite = { limit = { is_inactive_rite = no } kehillah_depth_faith_frontiers_take_effect = yes }",
                "\t\t}", "\t}", "}", "",
                "# Faith scope (scope:kehillah_ff_any = one of its rites).",
                "kehillah_depth_faith_frontiers_reset_effect = {"]
    effects += [f"\tset_variable = {{ name = kehillah_ffront_{k}_{s} value = 0 }} set_variable = {{ name = kehillah_ffront_rite_{k}_{s} value = scope:kehillah_ff_any }}" for k, s, m in ff]
    effects += ["}", "", "# Rite scope, inside its faith (scope:kehillah_ff_faith).",
                "kehillah_depth_faith_frontiers_take_effect = {", "\tsave_scope_as = kehillah_ff_rite"]
    effects += [f"\tif = {{ limit = {{ has_variable = kehillah_frontier_{k}_{m} var:kehillah_frontier_{k}_{m} > scope:kehillah_ff_faith.var:kehillah_ffront_{k}_{s} }} "
                f"scope:kehillah_ff_faith = {{ set_variable = {{ name = kehillah_ffront_{k}_{s} value = scope:kehillah_ff_rite.var:kehillah_frontier_{k}_{m} }} "
                f"set_variable = {{ name = kehillah_ffront_rite_{k}_{s} value = scope:kehillah_ff_rite }} }} }}" for k, s, m in ff]
    effects += ["}", ""]
    # Character scope: the faith's deepest for one slot, never below his own rite's.
    values += ["", "# Pips: the deepest reached in the reader's faith, per card slot (2026-12-13)."]
    with_ff = {(k, s): m for k, s, m in ff}
    for key in order:
        for slot in range(1, 5):
            m = with_ff.get((key, slot))
            if not m:
                values += [f"kehillah_lib_reading_faith_{key}_{slot} = {{ value = 0 }}"]
                continue
            values += [f"kehillah_lib_reading_faith_{key}_{slot} = {{", f"\tvalue = kehillah_reading_{key}_{m}_frontier",
                       f"\tif = {{ limit = {{ faith = {{ has_variable = kehillah_ffront_{key}_{slot} }} }} min = faith.var:kehillah_ffront_{key}_{slot} }}", "}"]
    depth_word = ("", "Acquainted", "Versed", "Learned", "Expert", "Master")
    for method, (number, label) in methods.items():
        name = SHORT_NAME[method]
        fam = FAMILY_NAME[FAMILY[method]]
        # Plain names: mastered brightest, open plain, another rite's grey italic, closed grey.
        loc += [f' kehillah_reading_plain_{number * 10 + 1}:0 "{name}"',
                f' kehillah_reading_plain_{number * 10 + 2}:0 "#high {name}#!"',
                f' kehillah_reading_plain_{number * 10 + 3}:0 "#weak;italic {name}#!"',
                f' kehillah_reading_plain_{number * 10 + 4}:0 "#weak {name}#!"']
        head = f"#T {name}#! #weak · {fam}#!\\n{about_short[FAMILY[method]]}"
        loc += [f' kehillah_reading_tip_{number * 10 + 1}:0 "{head}"',
                f' kehillah_reading_tip_{number * 10 + 2}:0 "{head}\\n\\nYou have #high mastered#! this reading."',
                f' kehillah_reading_tip_{number * 10 + 3}:0 "{head}\\n\\nYou learned it, but your present rite does not hold it."',
                f' kehillah_reading_tip_{number * 10 + 4}:0 "#T {name}: Locked#!"']
        for d in range(1, 6):
            loc += [f' kehillah_study_deepest_{number * 10 + d}:0 "Deepest in {name}: #high {depth_word[d]}#!"',
                    f' kehillah_reading_short_{number * 10 + d}:0 "{name} {d}"']
    loc += [' kehillah_reading_plain_0:0 ""', ' kehillah_reading_tip_0:0 ""', ' kehillah_study_deepest_0:0 ""', ' kehillah_reading_short_0:0 ""']
    # The state word after the track: key core * 100 + state * 10 + depth.
    # 2026-12-13 (Daniel: the card "feels a little busy"): on a core text the word is only a
    # real depth; a reading not begun shows its mark and empty pips and no word, and another
    # rite's depth is the depth word in grey italic, without ", another rite".
    for core in (0, 1):
        for state in (1, 2, 3, 4):
            for d in range(0, 6):
                if core and d:
                    word = {3: f"#weak;italic {depth_word[d]}#!", 4: f"#weak {depth_word[d]}#!"}.get(state, depth_word[d])
                elif core and state != 2:
                    word = ""
                elif state == 4:
                    word = "#weak Closed#!"
                elif state == 1:
                    word = "#weak Open#!"
                elif state == 2:
                    word = "#high Mastered#!"
                else:
                    word = "#weak;italic Another rite's#!"
                loc += [f' kehillah_reading_word_{core * 100 + state * 10 + d}:0 "{word}"']
    # One hover per pip: kehillah_pip_tt_<level * 10 + state>; state 1 reached, 2 reached past
    # your rite's deepest, 3 known in your rite, 4 reached only in another rite of your faith
    # (the GUI adds that rite's name and KEHILLAH_PIP_TT_END), 5 reached by no one in your faith.
    for k in range(1, 6):
        w = depth_word[k]
        loc += [f' kehillah_pip_tt_{k * 10 + 1}:0 "#T {w}#!\\nYou have reached it."',
                f' kehillah_pip_tt_{k * 10 + 2}:0 "#T {w}#!\\nYou reached it first in your rite."',
                f' kehillah_pip_tt_{k * 10 + 3}:0 "#T {w}#!\\nKnown in your rite. A teacher of your rite who reached it can teach it."',
                f' kehillah_pip_tt_{k * 10 + 4}:0 "#T {w}#!\\nNot reached in your rite. Reached in another rite of your faith: "',
                f' kehillah_pip_tt_{k * 10 + 5}:0 "#T {w}#!\\nNo one of your rite has reached it yet. Studying for it carries a #N -[GetPlayer.MakeScope.ScriptValue(\'kehillah_depth_frontier_penalty\')|0]%#! frontier penalty."']
    loc += [' KEHILLAH_PIP_TT_END:0 "."']
    # The depth part of the tooltip on a core text: depth * 100 + frontier * 10 + received.
    for d in range(0, 6):
        for f in range(0, 6):
            for r in range(0, 6):
                lines = [f"You: #V {depth_word[d]}#!" if d else "You: #weak not begun#!",
                         f"Your rite's deepest: #V {depth_word[f]}#!" if f else "Your rite's deepest: #weak no one yet#!"]
                if r:
                    lines.append(f"Received from a teacher: #V {depth_word[r]}#!")
                if d >= 5:
                    lines.append("#weak Nothing deeper remains in this reading.#!")
                elif f and d >= f:
                    lines.append(f"#weak Would help: a teacher or commentary that reaches {depth_word[d + 1]}. Past your rite's deepest, each step is harder.#!")
                else:
                    lines.append(f"#weak Would help: a teacher or commentary that reaches {depth_word[d + 1]}.#!")
                body = "\\n".join(lines)
                loc += [f' kehillah_reading_tipd_{d * 100 + f * 10 + r}:0 "\\n\\n{body}"']
    loc += [' KEHILLAH_READINGS_TRACK_LEGEND:0 "#weak Pips: your depth · mark: your rite\'s deepest#!"',
            ' KEHILLAH_READINGS_TRACK_LEGEND_TT:0 "On a core text you go deeper in each reading, from Acquainted to Master. Filled pips are your depth. The mark under a pip is the deepest anyone of your rite has gone; pips past it are gold. See [kehillah_reading|E]."']

    # ---- Recording: carriers teach their reading -------------------------------
    effects += ["# Reader scope: a mastered single-reading work records its reading; any",
                "# mastered reading becomes known and counts the reader among its masters.",
                "kehillah_record_primary_reading_effect = {"]
    for key, method in single_primary(profiles).items():
        effects += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} }} kehillah_reading_learn_effect = {{ M = {method} WORK = {key} }} }}"]
    for key in authored:
        effects += [f"\tif = {{ limit = {{ $WORK$ ?= flag:{key} has_global_variable = kehillah_wk_{key}_reading }} "
                    f"kehillah_reading_learn_by_id_effect = {{ ID = global_var:kehillah_wk_{key}_reading WORK = {key} }} "
                    # 2026-12-12: a commentary written in play guides its reader's study of its target.
                    f"kehillah_depth_learn_written_guide_effect = {{ SLOT = {key} }} }}"]
    # Seeding: characters who start with masteries (history, older saves) know their
    # readings and count among the masters (the trend and the visiting sage).
    effects += ["}", "",
                "# Reader scope: know every reading this character's masteries imply. Run once",
                "# for every living character with masteries, before the first rite pass.",
                "kehillah_reading_seed_known_effect = {"]
    for method in methods:
        effects += [f"\tif = {{ limit = {{ has_variable_list = kehillah_mastery_{method}_works }} kehillah_reading_know_effect = {{ M = {method} }} }}"]
    legacy = [(key, next(iter(profile))) for key, profile in profiles.items()]
    for key, method in legacy:
        effects += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} "
                    f"NOT = {{ is_target_in_variable_list = {{ name = kehillah_mastery_typed_first_works target = flag:{key} }} }} }} "
                    f"kehillah_reading_know_effect = {{ M = {method} }} }}"]
    for key, method in single_primary(profiles).items():
        effects += [f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} }} "
                    f"kehillah_reading_learn_effect = {{ M = {method} WORK = {key} }} }}"]
    effects += ["}", "", "# Global scope.", "kehillah_reading_seed_all_known_effect = {",
                "\tevery_living_character = {", "\t\tlimit = { has_variable_list = kehillah_mastered_works }",
                "\t\tkehillah_reading_seed_known_effect = yes", "\t}", "}", "",
                "# Reader scope: learn the reading with stable id ID on WORK (authored books).",
                "kehillah_reading_learn_by_id_effect = {"]
    effects += [f"\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ $ID$ = {number} }} kehillah_reading_learn_effect = {{ M = {method} WORK = $WORK$ }} }}"
                for i, (method, number) in enumerate(ids.items())]
    effects += ["}", "",
                "# Reader scope: know the reading with stable id ID (no work recorded).",
                "kehillah_reading_know_by_id_effect = {"]
    effects += [f"\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ $ID$ = {number} }} kehillah_reading_know_effect = {{ M = {method} }} }}"
                for i, (method, number) in enumerate(ids.items())]
    effects += ["}", "",
                "kehillah_reading_learn_effect = {",
                "\tif = { limit = { NOT = { is_target_in_variable_list = { name = kehillah_mastery_$M$_works target = flag:$WORK$ } } } add_to_variable_list = { name = kehillah_mastery_$M$_works target = flag:$WORK$ } }",
                "\tkehillah_reading_know_effect = { M = $M$ }",
                "}", "",
                "kehillah_reading_know_effect = {",
                "\tif = { limit = { NOT = { is_target_in_variable_list = { name = kehillah_known_readings target = flag:$M$ } } } add_to_variable_list = { name = kehillah_known_readings target = flag:$M$ } }",
                "\tif = { limit = { NOT = { is_target_in_global_variable_list = { name = kehillah_reading_masters_$M$ target = this } } } add_to_global_variable_list = { name = kehillah_reading_masters_$M$ target = this } }",
                "}", ""]

    # ---- Localization ----------------------------------------------------------
    loc += [" kehillah_reading_seg_0:0 \"\""]
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        fam = FAMILY_NAME[FAMILY[method]]
        loc += [f' kehillah_reading_seg_{number * 10 + 1}:0 "#weak {fam} ({label})#!   "',
                f' kehillah_reading_seg_{number * 10 + 2}:0 "#{fmt} {fam}#! #weak ({label})#!   "',
                f' kehillah_reading_seg_{number * 10 + 3}:0 "#weak #I {fam} ({label})#!#!   "',
                f' kehillah_reading_seg_{number * 10 + 4}:0 ""',
                # 2026-12-11 (Daniel: the symbols are confusing; "color-coded descriptive
                # names, with unavailable ones shown but grayed out"): the library's
                # Readings row names each reading. Open: family colour. Mastered: a check
                # before it. Mastered but foreign: grey italic. Not open to you: grey.
                f' kehillah_reading_name_{number * 10 + 1}:0 "#{fmt} {SHORT_NAME[method]}#!"',
                f' kehillah_reading_name_{number * 10 + 2}:0 "@check_icon!#{fmt} {SHORT_NAME[method]}#!"',
                f' kehillah_reading_name_{number * 10 + 3}:0 "@check_icon!#weak;italic {SHORT_NAME[method]}#!"',
                f' kehillah_reading_name_{number * 10 + 4}:0 "#weak {SHORT_NAME[method]}#!"',
                f' kehillah_reading_family_{method}:0 "{FAMILY_NAME[FAMILY[method]]}"']
    for state, label in enumerate(STATE_NAME):
        loc += [f' kehillah_reading_state_name_{state}:0 "{label}"']
    # Family icons: one tooltip per slot code (reading x state).
    about = {
        "analysis": "A reading of analysis: what the text says, and why it says it.",
        "law": "A reading of law and disputation: what the text requires, and how to defend it.",
        "preaching": "A reading of preaching and teaching: what the text asks of the heart.",
        "exposition": "A reading of exposition: Scripture opened verse by verse through the sages' midrash.",
        "esoteric": "An esoteric reading: the hidden order beneath the words, kept for the few.",
    }
    status = {1: "#weak open to study#!", 2: "#P mastered#!", 3: "#weak #I mastered, foreign to your present rite#!#!", 4: "#N unknown to you#!"}
    # 2026-12-11: help lines link the reading concepts (common/game_concepts/kehillah_reading_concepts.txt).
    help_line = {1: "A master who knows this reading, or a commentary written in it, helps most. See [kehillah_reading|E].",
                 2: "You can teach it to others who study this work.",
                 3: "Your present rite does not hold this reading. It counts again if your rite comes to [kehillah_reading_recognition|E] it.",
                 4: "You cannot study this work this way yet. It opens once your rite holds the reading as [kehillah_reading_recognized|E], or you learn it by mastering a book that carries it, and the book has enough [kehillah_book_standing|E] in your rite to carry it."}
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        for state in (1, 2, 3, 4):
            loc += [f' kehillah_reading_icon_tt_{number * 10 + state}:0 "#{fmt} {FAMILY_NAME[FAMILY[method]]}#! · {label}, {status[state]}\\n{about[FAMILY[method]]}\\n#weak {help_line[state]}#!"']
    loc += [' kehillah_reading_icon_tt_0:0 ""', ' kehillah_reading_name_0:0 ""']
    # Rite readings panel: one line per reading, state and trend (0 steady, 1 rising, 2 falling).
    trend_text = {0: "", 1: " #P rising#!", 2: " #N falling#!"}
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        for state, state_label in enumerate(STATE_NAME):
            fam = FAMILY_NAME[FAMILY[method]]
            name = f"#{fmt} {fam}#! · {label}" if state >= 2 else f"#weak {fam} · {label}#!"
            for trend, text in trend_text.items():
                loc += [f' kehillah_reading_panel_{method}_{state}{trend}:0 "{name}: {state_label}{text}"']
    loc += [' KEHILLAH_LIB_RITE_READINGS:0 "Readings of your rite"',
            ' KEHILLAH_LIB_RITE_READINGS_TT:0 "A [kehillah_reading|E] is a way of studying a book. Each work names its readings in their colours: #color_light_blue Analysis#!, #color_light_red Law#!, #color_goldy_yellow Preaching#!, #color_green Exposition#!, #color_porple Esoteric#!. A check marks one you have mastered. A grey name is not open to you yet.\\n\\nYour rite opens a reading to everyone once it is [kehillah_reading_recognized|E]. That happens as the books that practise it gain [kehillah_book_standing|E] and scholars master it. Each 1 January it is reckoned again.\\n\\nYou can also learn a reading yourself, by mastering a book that carries it. A [kehillah_reading_pioneer|E] who does can carry it into your rite."',
            ' KEHILLAH_LIB_ROW_READINGS_LABEL:0 "Readings"',
            ' KEHILLAH_LIB_READINGS_NONE:0 "#weak None open to you yet#!"',
            ' KEHILLAH_LIB_READINGS_NONE_TT:0 "This work offers no [kehillah_reading|E] you can study yet. A reading opens when your rite holds it as [kehillah_reading_recognized|E] or when you have learned it by mastering another book that carries it, and when this book has enough [kehillah_book_standing|E] in your rite to carry it."',
            ' KEHILLAH_LIB_READING_FRACTION_TT:0 "Readings of this work you have mastered, of those open to you."']
    loc += [' KEHILLAH_LIB_ROW_READINGS:0 "Readings"',
            ' KEHILLAH_LIB_ROW_READINGS_TT:0 "The ways this work can be read: #color_light_blue Analysis#!, #color_light_red Law#!, #color_goldy_yellow Preaching#!, #color_green Exposition#!, #color_porple Esoteric#!. A check marks one you have mastered. A grey name is not open to you yet. Hover a name for its reading. See [kehillah_reading|E]."']

    write_debug_window(methods, carry, ids, values, effects, loc)


# ---- Debug window (2026-12-11, Daniel: "build some UI to help me understand
# what's going on ... a temporary window I can pull up with a console command").
# `event kehillah_reading_debug.1`: the player's rite, reading by reading, with
# the parts of each score; its options open the books behind each family.
# Hidden from play: nothing fires these events. Generated into
# events/kehillah_reading_debug_generated_events.txt.
def write_debug_window(methods, carry, ids, values, effects, loc):
    import os
    parts = ("books", "new_books", "scholars")
    effects += ["# Rite scope: a snapshot of every reading's score parts for the debug window.",
                "kehillah_reading_debug_snapshot_effect = {"]
    for method in methods:
        for part in parts:
            effects += [f"\tset_variable = {{ name = kehillah_dbg_{part}_{method} value = kehillah_reading_{part}_{method} }}"]
    effects += ["}", ""]
    values += ["", "# ---- Reading traditions: debug window (character scope) ----"]
    for method in methods:
        for part in parts + ("score",):
            var = f"kehillah_dbg_{part}_{method}" if part != "score" else f"kehillah_reading_score_{method}"
            values += [f"kehillah_reading_dbg_{part}_{method} = {{ value = 0 if = {{ limit = {{ rite ?= {{ has_variable = {var} }} }} value = rite.var:{var} }} }}"]
    books = sorted({key for keys in carry.values() for key in keys})
    for key in books:
        weight = " ".join(
            f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ kehillah_lib_standing_{key} >= {tier} }} value = {name} }}"
            for i, (tier, name) in enumerate(WEIGHTS))
        values += [f"kehillah_reading_dbg_weight_{key} = {{ value = 0 {weight} }}"]
        loc += [f' kehillah_reading_dbg_book_{key}:0 "    $kehillah_lib_name_{key}$ #weak ([Localize( Concatenate( \'KEHILLAH_STANDING_\', IntToString( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( \'kehillah_lib_standing_{key}\' ) ) ) ) )])#! +[GetPlayer.MakeScope.ScriptValue( \'kehillah_reading_dbg_weight_{key}\' )|0]\\n"']
    sv = lambda name: f"[GetPlayer.MakeScope.ScriptValue( \'{name}\' )|0]"
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        state = f"[Localize( Concatenate( \'kehillah_reading_state_name_\', IntToString( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( \'kehillah_reading_rite_state_{method}\' ) ) ) ) )]"
        trend = f"[Localize( Concatenate( \'kehillah_reading_dbg_trend_\', IntToString( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( \'kehillah_reading_rite_trend_{method}\' ) ) ) ) )]"
        loc += [f' kehillah_reading_dbg_line_{method}:0 "#{fmt} {label}#! #weak ({FAMILY_NAME[FAMILY[method]]})#!: #bold {state}#!{trend} · score {sv("kehillah_reading_dbg_score_" + method)} #weak (last reckoned)#!\\n    now: books {sv("kehillah_reading_dbg_books_" + method)} + new books {sv("kehillah_reading_dbg_new_books_" + method)} + scholars {sv("kehillah_reading_dbg_scholars_" + method)}\\n"',
                f' kehillah_reading_dbg_cap_{method}:0 "    #N Capped at Emerging by your rite\'s doctrine.#!\\n"',
                f' kehillah_reading_dbg_head_{method}:0 "\\n#{fmt} #bold {label}#!#!\\n"',
                f' kehillah_reading_dbg_tail_{method}:0 "    #weak Books written in play: +{sv("kehillah_reading_dbg_new_books_" + method)} · Scholars of your rite who mastered it: +{sv("kehillah_reading_dbg_scholars_" + method)} (2 each, at most 20)#!\\n"']
    loc += [' kehillah_reading_dbg_trend_0:0 ""', ' kehillah_reading_dbg_trend_1:0 " #P rising#!"', ' kehillah_reading_dbg_trend_2:0 " #N falling#!"',
            ' kehillah_reading_debug.1.t:0 "Debug: How Your Rite Reads"',
            ' kehillah_reading_debug.1.desc:0 "Each reading\'s state in your rite, and the score behind it, as of the last 1 January reckoning.\\n#weak Score: Emerging at 8, Recognized at 20, Normative at 45. A reading only falls when the score drops a third below its threshold (5, 13, 30), so the state can sit above what the score alone would give. Books count by their standing in your rite: Foundational and above 12, Authoritative 8, Esteemed 5, Celebrated 3, Popular 1, lower 0.#!\\n\\n"',
            ' kehillah_reading_debug.1.recompute:0 "Reckon again now (like 1 January)"',
            ' kehillah_reading_debug.1.close:0 "Close"',
            ' kehillah_reading_debug.back:0 "Back to the overview"',
            ' kehillah_reading_debug.none:0 "#weak No book of this reading exists in the world yet.#!\\n"']
    fams = []
    for method in methods:
        if FAMILY[method] not in fams:
            fams.append(FAMILY[method])
    for n, fam in enumerate(fams, 2):
        loc += [f' kehillah_reading_debug.{n}.t:0 "Debug: The Books Behind {FAMILY_NAME[fam]}"',
                f' kehillah_reading_debug.{n}.desc:0 "Every book that carries a reading of this family, as it counts in your rite: its standing here, then what it adds to the reading\'s score. Books that are not yet written are left out.\\n"',
                f' kehillah_reading_debug.open_{fam}:0 "The books behind #{FAMILY_FORMAT[fam]} {FAMILY_NAME[fam]}#!"']
    ev = ["\ufeffnamespace = kehillah_reading_debug", "",
          "# GENERATED by scripts/kehillah_reading_traditions.py (write_debug_window).",
          "# Console only: `event kehillah_reading_debug.1`. Nothing in play fires these.", ""]
    ev += ["kehillah_reading_debug.1 = {", "\ttype = character_event", "\ttitle = kehillah_reading_debug.1.t",
           "\tdesc = {", "\t\tdesc = kehillah_reading_debug.1.desc"]
    for method in methods:
        ev += [f"\t\tdesc = kehillah_reading_dbg_line_{method}",
               f"\t\ttriggered_desc = {{ trigger = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }} desc = kehillah_reading_dbg_cap_{method} }}"]
    ev += ["\t}", "\ttheme = learning", "\tleft_portrait = root",
           "\timmediate = { rite ?= { kehillah_reading_debug_snapshot_effect = yes } }"]
    for n, fam in enumerate(fams, 2):
        ev += [f"\toption = {{ name = kehillah_reading_debug.open_{fam} trigger_event = kehillah_reading_debug.{n} }}"]
    ev += ["\toption = {", "\t\tname = kehillah_reading_debug.1.recompute",
           "\t\tkehillah_reading_update_all_rites_effect = { SILENT = no }",
           "\t\ttrigger_event = kehillah_reading_debug.1", "\t}",
           "\toption = { name = kehillah_reading_debug.1.close }", "}", ""]
    for n, fam in enumerate(fams, 2):
        ev += [f"kehillah_reading_debug.{n} = {{", "\ttype = character_event", f"\ttitle = kehillah_reading_debug.{n}.t",
               "\tdesc = {", f"\t\tdesc = kehillah_reading_debug.{n}.desc"]
        for method in [m for m in methods if FAMILY[m] == fam]:
            ev += [f"\t\tdesc = kehillah_reading_dbg_head_{method}"]
            keys = carry.get(method, [])
            for key in keys:
                ev += [f"\t\ttriggered_desc = {{ trigger = {{ kehillah_lib_available_{key}_trigger = yes }} desc = kehillah_reading_dbg_book_{key} }}"]
            if not keys:
                ev += ["\t\tdesc = kehillah_reading_debug.none"]
            ev += [f"\t\tdesc = kehillah_reading_dbg_tail_{method}"]
        ev += ["\t}", "\ttheme = learning", "\tleft_portrait = root",
               "\timmediate = { rite ?= { kehillah_reading_debug_snapshot_effect = yes } }",
               "\toption = { name = kehillah_reading_debug.back trigger_event = kehillah_reading_debug.1 }",
               "\toption = { name = kehillah_reading_debug.1.close }", "}", ""]
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "events", "kehillah_reading_debug_generated_events.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ev))
