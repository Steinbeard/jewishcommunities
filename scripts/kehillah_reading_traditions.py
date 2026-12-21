"""Reading traditions (docs/spec/2026-12-10-reading-traditions.md).

Families, each work's primary reading, carriers, rite states and their yearly
trend, a reader's known readings, and the four display slots per work.
Called from kehillah_mastery_methods.write_methods.
"""

# 2026-12-21 (docs/spec/2026-12-20-ways-of-reading-addendum.md, section 2): six WAYS replace the
# five families. A way has one name on each kind of text; every reading id is one cell of the grid.
# (The code still says "family" for the grouping.)
FAMILY = {
    "pshat": "plain", "iyyun": "plain", "midrash": "derash", "aggadah": "derash",
    "remez": "philosophy", "philosophy": "philosophy", "esoteric": "hidden", "mysticism": "hidden",
    "pesak": "law", "tradition": "law", "devotion": "devotion",
}
# The grid's columns. Devotion on the Writings and on books of thought is one id.
WAY_CELLS = {
    "plain": (("pshat",), ("iyyun",), ()),
    "derash": (("midrash",), ("aggadah",), ()),
    "philosophy": (("remez",), (), ("philosophy",)),
    "hidden": (("esoteric",), (), ("mysticism",)),
    "law": ((), ("pesak", "tradition"), ()),
    "devotion": (("devotion",), (), ("devotion",)),
}
FAMILY_FORMAT = {
    "plain": "color_light_blue", "derash": "color_green", "philosophy": "color_white",
    "hidden": "color_porple", "law": "color_light_red", "devotion": "color_goldy_yellow",
}
# 2026-12-10 (Daniel: "keep the 11 names as flavor, but make the generic names
# prominent"): the family is the reading's plain-language name, shown first.
# 2026-12-11 (Daniel: "make the flavored names the ones that are shown, and the
# category shown in the tooltip and via the color"): the library row shows
# these short names in the family colour; the tooltip gives the full name and
# family. Sod is the S of PaRDeS, the hidden sense.
SHORT_NAME = {
    "midrash": "Midrash", "pshat": "Peshat", "esoteric": "Sod",
    "iyyun": "Iyyun", "pesak": "Pesak", "aggadah": "Aggadah", "philosophy": "Philosophy",
    "tradition": "Tradition", "devotion": "Devotion", "mysticism": "Mysticism", "remez": "Remez",
}

FAMILY_NAME = {
    "plain": "Plain Sense", "derash": "Derash", "philosophy": "Philosophy", "hidden": "The Hidden",
    "law": "Law", "devotion": "Devotion",
}
# Each way is a game concept of its own (written by kehillah_book_forms.write_card_lines).
FAMILY_LINK = {way: f"[kehillah_way_{way}|E]" for way in FAMILY_NAME}
# 2026-12-14 study rework, stage 1 (docs/spec/2026-12-14-study-rework.md): a rite's
# state in a reading is no longer a yearly score. It is computed from the rite's
# tradition and tenets (reading-traditions R1): 0 not held (or opposed), 2 held (a base
# reading of the tradition), 3 favoured (a tenet of the rite favours it). 1 is unused.
STATE_NAME = ("Not held", "Not held", "Held", "Favoured")

# The tradition layer (R1). 2026-12-18 (Daniel): ONE base reading per genre, in the order of
# GENRE_READINGS. Everything else opens through a tenet, a book or a teacher.
# Each tradition's trigger is rite scope (common/scripted_triggers/kehillah_rite_tradition_triggers.txt).
TRADITIONS = {
    "rabbanite": "kehillah_rite_rabbanite_trigger = yes",
    "toric": "kehillah_rite_toric_trigger = yes",
    "samaritan": "kehillah_rite_samaritan_trigger = yes",
    "priestly": "kehillah_rite_haymanot_trigger = yes",
}
BASE = {
    "rabbanite": ("midrash", "iyyun", "devotion"),
    "toric": ("pshat", "iyyun", "philosophy"),
    "samaritan": ("pshat", "tradition", "philosophy"),
    "priestly": ("pshat", "tradition", "devotion"),
}
# The genre each reading counts under (the rite readings tooltip and the one-base rule).
GENRE_READINGS = {
    "parshanut": ("pshat", "remez", "midrash", "esoteric"),
    "talmudics": ("iyyun", "pesak", "aggadah", "tradition"),
    "machshavah": ("philosophy", "devotion", "mysticism"),
}
GENRE_OF = {m: g for g, ms in GENRE_READINGS.items() for m in ms}
assert set(GENRE_OF) == set(FAMILY)
assert all(tuple(GENRE_OF[m] for m in ms) == tuple(GENRE_READINGS) for ms in BASE.values())
# R6: Karaite and Samaritan traditions oppose derash. A reading the rite opposes is
# closed to its members, whatever they hold or learned (they keep it as foreign).
OPPOSES = {"toric": ("midrash", "aggadah"), "samaritan": ("midrash", "aggadah")}
# The tenet layer (R1 table, with Remez for Reasoned Theology, study-rework E3).
FAVOURED_BY = {
    "midrash": ("tenet_kehillah_scholarly_study",), "iyyun": ("tenet_kehillah_scholarly_study",),
    # 2026-12-21 (addendum 12): Covenant Community favours Aggadah, now that Homiletics is gone.
    "aggadah": ("tenet_kehillah_scholarly_study", "tenet_kehillah_covenant_community"),
    "pshat": ("tenet_literalism",),
    "pesak": ("tenet_religious_legal_pronouncements",), "tradition": ("tenet_religious_legal_pronouncements",),
    "remez": ("tenet_kehillah_hokhmah",), "philosophy": ("tenet_kehillah_hokhmah",),
    "devotion": ("tenet_kehillah_sacred_liturgy", "tenet_asceticism"),
    "esoteric": ("tenet_esotericism",), "mysticism": ("tenet_esotericism",),
}
OPPOSABLE = tuple(sorted({m for ms in OPPOSES.values() for m in ms}))
# Karaite and Samaritan rites forbid Iyyun on the Oral Torah, though not Iyyun as such (spec E3).
# 2026-12-21 (Daniel: "no way of reading is a hard wall"): it is taken up like any other forbidden
# way. Its flag in kehillah_defiant_readings, and the id its offer uses in the Read event.
ORAL_IYYUN, ORAL_IYYUN_ID = "iyyun_oral", 13
# 2026-12-21 (addendum section 6): a rite's Guarded Study doctrine discourages a way. It is not
# closed; its steps pay no Piety and are harder (kehillah_reading_stance_effects.txt).
DISCOURAGED_BY = {
    "philosophy": "kehillah_wary_of_philosophy_doctrine", "remez": "kehillah_wary_of_philosophy_doctrine",
    "mysticism": "kehillah_wary_of_the_hidden_doctrine", "esoteric": "kehillah_wary_of_the_hidden_doctrine",
}


def defied(method):
    """Character scope: he has taken up a reading his rite forbids."""
    return f"is_target_in_variable_list = {{ name = kehillah_defiant_readings target = flag:{method} }}"


def base_trigger(method):
    """Rite scope: the rite's tradition gives this reading."""
    parts = [TRADITIONS[tr] for tr, ms in BASE.items() if method in ms]
    return "always = no" if not parts else parts[0] if len(parts) == 1 else "OR = { " + " ".join(parts) + " }"


def oppose_trigger(method):
    """Rite scope: the rite's tradition opposes this reading."""
    parts = [TRADITIONS[tr] for tr, ms in OPPOSES.items() if method in ms]
    return "always = no" if not parts else parts[0] if len(parts) == 1 else "OR = { " + " ".join(parts) + " }"


def favour_trigger(method, personal=False):
    """Rite scope (or, with personal, character scope): a tenet favours this reading."""
    test = "has_personal_tenet" if personal else "rite_has_tenet"
    parts = [f"{test} = {tenet}" for tenet in FAVOURED_BY.get(method, ())]
    return "always = no" if not parts else parts[0] if len(parts) == 1 else "OR = { " + " ".join(parts) + " }"
# 2026-12-13: the one-line "what it is" of the shared reading tooltip.
about_short = {
    "plain": "What the words say, and why they are set down as they are.",
    "derash": "What the Sages drew out of the text for those who hear it.",
    "philosophy": "What reason finds in the text.",
    "hidden": "The hidden order beneath the words, kept for the few.",
    "law": "What the text requires, and how to defend it.",
    "devotion": "The text as prayer, and as a discipline of the heart.",
}

# Works with one fixed reading: the reading each practises. Canonical texts and
# the pilot works of thought keep their multi-reading profiles instead.
PRIMARY = {
    # Law: codes, responsa, liturgical law and the commandments.
    **dict.fromkeys((
        "halakhot_gedolot", "seder_rav_amram", "anan_sefer_hamitzvot", "kitab_alanwar",
        "hilkhot_harif", "mishneh_torah", "sefer_mitzvot_gadol", "or_zarua", "sefer_hachinukh",
        "arbaah_turim", "maggid_mishneh", "machzor_vitry", "sefer_hamanhig", "responsa_maharam",
        "responsa_rashba", "levi_ben_yefet_mitzvot", "eshkol_hakofer", "teezaza_sanbat",
        # 2026-12-18 catalog audit.
        "sheiltot", "sefer_harokeach", "piskei_harosh", "gan_eden"), "pesak"),
    # Analysis of the Oral Torah.
    **dict.fromkeys(("mishnah", "tosefta", "rabbenu_hananel", "rashi_talmud", "tosafot", "siponto_zeraim",
                     "sefer_hayashar_jeshua", "sefer_haarukh"), "iyyun"),
    # Midrash: halakhic and aggadic midrash on Scripture.
    **dict.fromkeys((
        "mekhilta", "genesis_rabbah", "pirkei_derabbi_eliezer", "sifra", "sifre_numbers",
        "sifre_deuteronomy", "seder_olam_rabbah", "leviticus_rabbah", "lamentations_rabbah",
        "lekach_tov", "targum_pseudo_jonathan",
        # 2026-12-21: Homiletics folded into Midrash (ways-of-reading addendum, section 4).
        "tanhuma", "pesikta_derav_kahana"), "midrash"),
    # The plain sense: targumim, grammar and contextual commentary.
    **dict.fromkeys((
        "targum_onkelos", "targum_jonathan", "yefet_commentary", "rashi_torah", "ibn_ezra_torah",
        "sefer_hamivhar", "salmon_ben_jeroham_commentary", "agron_david_al_fasi", "radak_shorashim",
        "samaritan_targum", "samaritan_pentateuch", "orit",
        "radak_neviim", "machberet_menahem", "tafsir_saadia"), "pshat"),
    "ramban_torah": "esoteric",
    **dict.fromkeys(("sefer_habahir", "shiur_qomah", "sefer_harazim", "enoch", "shaarei_orah", "sefer_hakhmoni"), "mysticism"),
    **dict.fromkeys((
        "galen_de_usu_partium", "etz_hayyim_karaite", "memar_marqah",
        "kitab_almuhtawi", "kitab_altabbakh", "or_adonai", "sefer_haikkarim",
        # 2026-12-21 (addendum sections 3 and 12, reversing study-rework D5): a book of thought
        # teaches Philosophy. Remez on Scripture opens by a tenet, a teacher or a commentary.
        # Their study bonuses to the Torah's Remez track stay (kehillah_book_forms.FAMILY).
        "mekor_hayyim", "theology_of_aristotle", "philo_allegorical", "milhamot_hashem",
        "ibn_tibbon_moreh"), "philosophy"),
    **dict.fromkeys((
        "sefer_hasidim", "maalot_hamiddot", "avot_derabbi_natan", "diwan_dunash",
        "diwan_samuel_hanagid", "diwan_ibn_gabirol", "defter", "piyyutei_kallir", "shaarei_teshuvah"), "devotion"),
    **dict.fromkeys(("iggeret_rav_sherira", "sefer_haqabbalah", "sefer_haberit", "toldot_yeshu"), "tradition"),
    # 2026-12-18 (Daniel: "make a judgement on if tradition books can teach"): the four above stay
    # in NO_TEACH (D6: their rewards are fervour, opinion and XP). The books below are a rite's own
    # inherited law and its chain of priests, which is what Tradition means for the Samaritan and
    # Priestly traditions, so they teach it. The Vikuach is a polemic and joins NO_TEACH.
    **dict.fromkeys(("kitab_alkafi", "tulida", "jubilees", "vikuach_haramban"), "tradition"),
    # 2026-12-14 study rework (spec D5-D7): the works of thought had two-reading profiles
    # (THOUGHT, scripts/kehillah_mastery_methods.py); each now teaches one main reading.
    "emunot_vedeot": "philosophy", "moreh_nevukhim": "philosophy", "kuzari": "devotion",
    "chovot_halevavot": "devotion",
    **dict.fromkeys(("sefer_yetzirah", "hekhalot_rabbati", "zohar"), "mysticism"),
}
PRIMARY = {f"work_{key}": method for key, method in PRIMARY.items()}

# 2026-12-14 study rework: the second readings of 2026-12-10 (SECONDARY, the slot rule of
# spec section 3) are gone. A book teaches one reading; the sacred texts keep their tracks.

# Family frames on the icon and ribbon strips: frame = (family - 1) * 3 + state,
# state 1 offered (outline), 2 mastered (filled), 3 foreign (dim).
FAMILY_INDEX = {way: i for i, way in enumerate(FAMILY_NAME, 1)}


def icon_frame(method, state):
    return (FAMILY_INDEX[FAMILY[method]] - 1) * 3 + state


# Authored works: the reading a book carries, set when it is written (by its form,
# or the pioneer reading of its author). Stored as global kehillah_wk_<slot>_reading.
AUTHORED_PREFIX = "work_authored_"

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


def is_oral_torah(key):
    """The works on which Karaite and Samaritan traditions oppose Iyyun (spec E3)."""
    return key == "work_mishnah" or key.startswith(("work_bavli_", "work_yerushalmi_"))


# Spec D6-D7: books that teach no reading ("—"); their Read offers none.
NO_TEACH = {f"work_{key}" for key in (
    "iggeret_rav_sherira", "sefer_haqabbalah", "sefer_haberit", "toldot_yeshu", "galen_de_usu_partium",
    "vikuach_haramban")}


def known_trigger(method):
    return f"kehillah_reading_known_{method}_trigger = yes"


def write_rite_panel(values, loc):
    """The rite readings tooltip (gui type kehillah_reading_rite_tooltip, laid out by
    scripts/kehillah_reading_ways_gui.py): the grid of ways and kinds of text. Each cell is
    kehillah_rite_cell_<reading>_<state>, state from the value kehillah_rite_cell_<reading>:
    0 not held, 1 base, 2 favoured by a tenet, 3 rejected, 4 not held but open to this character,
    5 rejected but taken up by this character, 6 discouraged by the rite's Guarded Study doctrine."""
    values += ["", "# Rite readings tooltip: each cell of the grid of ways (character scope, 2026-12-21)."]
    # Iyyun only: 7 held but forbidden on the Talmud, 8 taken up there regardless.
    words = {7: " #weak Held#!, #N not on the Talmud#!", 8: " #weak Held#!, #V on the Talmud too#!", 0: "", 1: " #weak Held#!", 2: " #P Favoured#!", 3: " #N Rejected#!", 4: " #V Open to you#!",
             5: " #N Rejected#!, #V open to you#!", 6: " #N Discouraged#!"}
    for m in FAMILY:
        values += [f"kehillah_rite_cell_{m} = {{", "\tvalue = 0",
                   *([f"\tif = {{ limit = {{ rite ?= {{ kehillah_reading_doctrine_caps_{m}_trigger = yes }} {known_trigger(m)} }} value = 5 }}"] if m in OPPOSABLE else ["\tif = { limit = { always = no } value = 5 }"]),
                   f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_reading_doctrine_caps_{m}_trigger = yes }} }} value = 3 }}",
                   *([f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_reading_discouraged_{m}_trigger = yes }} }} value = 6 }}"] if m in DISCOURAGED_BY else []),
                   *([f"\telse_if = {{ limit = {{ kehillah_reading_closed_{ORAL_IYYUN}_trigger = yes {known_trigger(m)} }} value = 7 }}",
                      f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_reading_doctrine_caps_{ORAL_IYYUN}_trigger = yes }} {known_trigger(m)} }} value = 8 }}"] if m == "iyyun" else []),
                   f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_rite_reading_favoured_{m}_trigger = yes }} }} value = 2 }}",
                   f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_rite_reading_base_{m}_trigger = yes }} }} value = 1 }}",
                   f"\telse_if = {{ limit = {{ {known_trigger(m)} }} value = 4 }}", "}"]
        loc += [f' kehillah_rite_cell_{m}_{s}:0 "[kehillah_reading_{m}|E]{w}"' for s, w in words.items() if s < 7 or m == "iyyun"]
    loc += [f' KEHILLAH_LIB_WAY_{way.upper()}:0 "{link}"' for way, link in FAMILY_LINK.items()]
    loc += [' KEHILLAH_LIB_RITE_READINGS:0 "Readings of [GetPlayer.GetRite.GetNameNoTooltip]"',
            ' KEHILLAH_LIB_RITE_READINGS_TT:0 "What the rite holds is open to every member of it."',
            ' KEHILLAH_LIB_WAY_HEAD:0 "#weak Way#!"', ' KEHILLAH_LIB_WAY_SCRIPTURE:0 "#weak On Scripture#!"',
            ' KEHILLAH_LIB_WAY_TALMUD:0 "#weak On the Talmud#!"', ' KEHILLAH_LIB_WAY_THOUGHT:0 "#weak On books of thought#!"',
            ' KEHILLAH_LIB_WAY_NONE:0 "#weak –#!"',
            ' KEHILLAH_LIB_RITE_READINGS_OTHERS:0 "Learn any other [kehillah_reading|E] from a book, a teacher or a tenet of your own."']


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
    # 2026-12-14: the state comes from the rite's tradition and tenets; say which.
    for state in (0, 2, 3):
        effects.append(f"\t\t\ttriggered_desc = {{ trigger = {{ scope:kr_notice_state = {state} }} desc = kehillah_reading_notice_cause_{state} }}")
    effects += [
        "\t\t\ttriggered_desc = { trigger = { scope:kr_notice_books > 0 } desc = kehillah_reading_notice_books }",
        "\t\t}",
        "\t}",
        "}", "",
    ]
    effects.append("kehillah_reading_notice_authored_effect = {")
    for key in authored:
        effects.append(f"\tif = {{ limit = {{ global_var:kehillah_wk_{key}_reading ?= $METHOD$ }} kehillah_reading_notice_book_effect = {{ WORK = {key} INDEX = {book_ids[key]} }} }}")
    effects += ["}", ""]

    # 2026-12-16: the message runs in rite scope, where ROOT.Char is empty; name the saved rite.
    rite = "[kehillah_reading_changed_rite.GetNameNoTooltip]"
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
            loc.append(f' kehillah_reading_notice_{method}_state_{state}:0 "{subject} is now {state_name.lower()} in the rite."')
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
        ' kehillah_reading_notice_cause_0:0 "\\nNeither the rite\'s tradition nor its tenets hold it now. Members who learned it from a book or a teacher can still study it."',
        ' kehillah_reading_notice_cause_2:0 "\\nIt is the rite\'s base reading in its genre, open to every member."',
        ' kehillah_reading_notice_cause_3:0 "\\nA tenet of the rite favours it: every member can study it, with a bonus."',
        f' kehillah_reading_notice_books:0 "\\nSupporting works: [SCOPE.GetValue(\'kr_notice_books\')|0], including [{book}] ([{tier}])."',
    ]
    loc += [f' kehillah_reading_notice_book_{index}:0 "$kehillah_lib_name_{key}$"' for key, index in book_ids.items()]


def write_traditions(methods, profiles, works, order, values, triggers, effects, loc, custom, header):
    assert set(FAMILY) == set(methods) == set(SHORT_NAME)
    assert all(key in works for key in PRIMARY), [k for k in PRIMARY if k not in works]
    carry = carriers(profiles, works)
    authored = [key for key in order if key.startswith(AUTHORED_PREFIX)]
    ids = {method: number for method, (number, _) in methods.items()}

    # ---- Rite scope: holds (2026-12-14 study rework, stage 1) -------------------
    # Replaces the 2026-12-10 trend score (reading-traditions R5). A rite holds a reading
    # from its tradition, and a tenet of the rite favours it; its tradition may oppose it.
    values += ["", "# ---- Reading traditions: rite scope, holds from tradition and tenets (2026-12-14) ----"]
    for method in methods:
        triggers += [f"kehillah_rite_reading_base_{method}_trigger = {{ {base_trigger(method)} }}",
                     f"kehillah_rite_reading_favoured_{method}_trigger = {{ {favour_trigger(method)} }}"]
        values += [f"kehillah_rite_reading_hold_{method} = {{", "\tvalue = 0",
                   f"\tif = {{ limit = {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} value = 0 }}",
                   f"\telse_if = {{ limit = {{ kehillah_rite_reading_favoured_{method}_trigger = yes }} value = 3 }}",
                   f"\telse_if = {{ limit = {{ kehillah_rite_reading_base_{method}_trigger = yes }} value = 2 }}", "}"]

    # ---- Rite scope: the yearly update ---------------------------------------
    effects += ["", "# ---- Reading traditions: rite scope. SILENT = yes at game start (no hysteresis, no toasts). ----",
                "kehillah_reading_update_rite_states_effect = {"]
    for method in methods:
        effects += [f"\tkehillah_reading_update_one_state_effect = {{ M = {method} METHOD = {ids[method]} SILENT = $SILENT$ }}"]
    effects += ["}", ""]
    # One reading: score, doctrine cap, hysteresis, then a toast to the rite's players on change.
    # 2026-12-14: the stored state follows the hold. It is kept only so a change (a tenet
    # taken up or dropped at the Synod) toasts the rite's players at the next reckoning.
    effects += ["kehillah_reading_update_one_state_effect = {",
                "\tset_local_variable = { name = kr_old value = 0 }",
                # 2026-12-16 (Daniel: seven "Gains Status" notices at once, a rite first scored at a
                # yearly reckoning): a reading with no stored state is recorded silently, as at game start.
                "\tset_local_variable = { name = kr_seen value = 0 }",
                "\tif = { limit = { has_variable = kehillah_reading_state_$M$ } set_local_variable = { name = kr_old value = var:kehillah_reading_state_$M$ } set_local_variable = { name = kr_seen value = 1 } }",
                "\tset_local_variable = { name = kr_new value = kehillah_rite_reading_hold_$M$ }",
                "\tset_variable = { name = kehillah_reading_state_$M$ value = local_var:kr_new }",
                "\tif = {",
                "\t\tlimit = { NOT = { always = $SILENT$ } local_var:kr_seen = 1 NOT = { local_var:kr_new = local_var:kr_old } }",
                "\t\tsave_scope_as = kehillah_reading_changed_rite",
                "\t\tif = {",
                "\t\t\tlimit = { any_player = { rite ?= scope:kehillah_reading_changed_rite } }",
                "\t\t\tkehillah_reading_notice_effect = { M = $M$ METHOD = $METHOD$ }",
                "\t\t}",
                "\t}",
                "}", ""]
    # 2026-12-14: the rite's tradition opposes the reading (R6). Rite scope.
    for method in methods:
        triggers += [f"kehillah_reading_doctrine_caps_{method}_trigger = {{ {oppose_trigger(method)} }}",
                     # Rite scope: discouraged by its Guarded Study doctrine.
                     f"kehillah_reading_discouraged_{method}_trigger = {{ {'rite_has_doctrine = ' + DISCOURAGED_BY[method] if method in DISCOURAGED_BY else 'always = no'} }}",
                     # Character scope: his rite forbids it and he has not taken it up regardless.
                     f"kehillah_reading_closed_{method}_trigger = {{ " + (f"rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} NOT = {{ {defied(method)} }}" if method in OPPOSABLE else "always = no") + " }"]
    triggers += ["# Iyyun on the Oral Torah, for a rite without one: forbidden (rite scope), and closed to this reader.",
                 f"kehillah_reading_doctrine_caps_{ORAL_IYYUN}_trigger = {{ OR = {{ kehillah_rite_toric_trigger = yes kehillah_rite_samaritan_trigger = yes }} }}",
                 f"kehillah_reading_closed_{ORAL_IYYUN}_trigger = {{ rite ?= {{ kehillah_reading_doctrine_caps_{ORAL_IYYUN}_trigger = yes }} NOT = {{ {defied(ORAL_IYYUN)} }} }}",
                 "# He has taken it up against his rite, so the Talmud is a text he can study in depth.",
                 f"kehillah_reading_oral_defiant_trigger = {{ {defied(ORAL_IYYUN)} rite ?= {{ kehillah_reading_doctrine_caps_{ORAL_IYYUN}_trigger = yes }} }}"]
    write_reading_notices(methods, carry, authored, effects, loc)
    effects += ["# Every living Jewish rite. Global scope.",
                "kehillah_reading_update_all_rites_effect = {",
                "\treligion:judaism_religion = {",
                "\t\tevery_faith = {",
                "\t\t\tevery_faith_rite = {",
                "\t\t\t\tlimit = { is_inactive_rite = no }",
                "\t\t\t\tkehillah_rite_study_doctrines_effect = yes",
                "\t\t\t\tkehillah_rite_canon_effect = yes",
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
                "\t\t\t\t\tkehillah_rite_study_doctrines_effect = yes",
                "\t\t\t\t\tkehillah_rite_canon_effect = yes",
                "\t\t\t\t\tkehillah_reading_update_rite_states_effect = { SILENT = yes }",
                "\t\t\t\t}", "\t\t\t}", "\t\t}", "\t}", "}", ""]

    # ---- Character scope: rite state, knowledge ------------------------------
    values += ["", "# ---- Reading traditions: character scope ----"]
    for method in methods:
        # 2026-12-14: computed live from the rite's tenets, so a tenet taken up at the Synod
        # opens its reading at once.
        values += [f"kehillah_reading_rite_state_{method} = {{", "\tvalue = 0",
                   f"\tif = {{ limit = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = no kehillah_rite_reading_favoured_{method}_trigger = yes }} }} value = 3 }}",
                   f"\telse_if = {{ limit = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = no kehillah_rite_reading_base_{method}_trigger = yes }} }} value = 2 }}", "}"]
        # Study rework H (2026-12-14): open unless the rite opposes it, when the rite holds it,
        # the character holds a tenet that favours it, or the character learned it (from a
        # book or a teacher), whether or not they took its tenet.
        personal = f"is_target_in_variable_list = {{ name = kehillah_known_readings target = flag:{method} }}"
        tenet = favour_trigger(method, personal=True)
        tenet = "" if tenet == "always = no" else f" {tenet}"
        # 2026-12-21: or he has taken it up against his rite.
        triggers += [f"kehillah_reading_known_{method}_trigger = {{ NOT = {{ kehillah_reading_closed_{method}_trigger = yes }} "
                     f"OR = {{ kehillah_reading_rite_state_{method} >= 2 {personal}{tenet} }} }}",
                     # Favoured for this reader: the rite's tenet or the reader's own (R2).
                     f"kehillah_reading_favoured_{method}_trigger = {{ NOT = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }} "
                     f"OR = {{ kehillah_reading_rite_state_{method} >= 3{tenet} }} }}"]

    # Reader scope, after a step: the rite forbids, or discourages, the reading just gone deeper in.
    for name, test, ms in (("forbidden", "doctrine_caps", OPPOSABLE), ("discouraged", "discouraged", tuple(DISCOURAGED_BY))):
        triggers += [f"kehillah_study_step_{name}_trigger = {{", "\tOR = {"]
        triggers += [f"\t\tAND = {{ var:kehillah_study_depth_method ?= {ids[m]} rite ?= {{ kehillah_reading_{test}_{m}_trigger = yes }} }}" for m in ms]
        if name == "forbidden":
            oral = " ".join(f"var:kehillah_study_current_work ?= flag:{key}" for key in profiles if is_oral_torah(key))
            triggers += [f"\t\tAND = {{ var:kehillah_study_depth_method ?= {ids['iyyun']} rite ?= {{ kehillah_reading_doctrine_caps_{ORAL_IYYUN}_trigger = yes }} OR = {{ {oral} }} }}"]
        triggers += ["\t}", "}"]
    # Reader scope: the study partner knows the reading of the open course.
    triggers += ["kehillah_reading_partner_knows_current_trigger = {", "\tOR = {"]
    triggers += [f"\t\tAND = {{ kehillah_reading_current_method = {methods[m][0]} var:kehillah_study_chavrusa ?= {{ {known_trigger(m)} }} }}" for m in methods]
    triggers += ["\t}", "}"]

    # ---- Character scope: what each multi-reading work offers -----------------
    # 2026-12-14 study rework, stage 1: a sacred text (Foundational or higher in the reader's
    # rite) offers each of its readings that is open to the reader (R0 step 4, loosened by H).
    # Any other book offers its main reading, which it teaches, unless the rite rejects it.
    # This replaces the slot rule (section 3).
    for key, profile in profiles.items():
        name = f"kehillah_reading_{key}"
        methods_here = list(profile)
        for index, method in enumerate(methods_here):
            opposed = f"kehillah_reading_closed_{method}_trigger = yes"
            if method == "iyyun" and is_oral_torah(key):
                opposed = f"kehillah_reading_closed_{ORAL_IYYUN}_trigger = yes"
            if index == 0:
                gate = f"OR = {{ {name}_sacred_trigger = no {known_trigger(method)} }}"
            else:
                gate = f"{name}_sacred_trigger = yes {known_trigger(method)}"
            triggers += [f"{name}_{method}_offered_trigger = {{ NOT = {{ {opposed} }} {gate} }}"]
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
                           # 2026-12-14 study rework H: foreign only where the rite opposes it.
                           f"\t\tif = {{ limit = {{ {mastered} {known_trigger(method)} }} value = {number * 10 + 2} }}",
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
                           *[f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} = {number * 10 + s} }} value = {icon_frame(method, s)} }}" for s in (1, 2, 3)],
                           # 2026-12-21: a reading taken up against the rite still shows as foreign to it.
                           *([f"\tif = {{ limit = {{ kehillah_lib_reading_slot_{key}_{slot} = {number * 10 + 2} rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }} value = {icon_frame(method, 3)} }}"]
                             if method in OPPOSABLE else []), "}"]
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
                       # 2026-12-14 study rework H: a learned reading stays yours after a conversion;
                       # it is foreign (state 3) only where the new rite's tradition rejects it.
                       f"\tif = {{ limit = {{ {mastered} {known_trigger(method)} }} value = {number * 10 + 2} }}",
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
    # family 1-6 (FAMILY_INDEX), core 1 on a core text for this reader, state 1 open,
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
    # 2026-12-16 (Daniel: an Authoritative book showed five pips): the deepest step the
    # slot's book allows in the viewer's rite, so the GUI draws only those pips. 0 when
    # the slot is empty, authored, or the book has no depth.
    for key in order:
        readings = readings_of(key, profiles) if not key.startswith(AUTHORED_PREFIX) else []
        for slot in range(1, 5):
            if key in profiles and slot <= len(readings):
                values += [f"kehillah_lib_reading_max_{key}_{slot} = {{ value = kehillah_reading_{key}_max_depth }}"]
            else:
                values += [f"kehillah_lib_reading_max_{key}_{slot} = {{ value = 0 }}"]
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
        fam = FAMILY_LINK[FAMILY[method]]
        # Plain names: mastered brightest, open plain, another rite's grey italic, closed grey.
        loc += [f' kehillah_reading_plain_{number * 10 + 1}:0 "{name}"',
                f' kehillah_reading_plain_{number * 10 + 2}:0 "#high {name}#!"',
                f' kehillah_reading_plain_{number * 10 + 3}:0 "#weak;italic {name}#!"',
                f' kehillah_reading_plain_{number * 10 + 4}:0 "#weak {name}#!"']
        head = f"#T {name}#! #weak · {fam}#!\\n{about_short[FAMILY[method]]}"
        loc += [f' kehillah_reading_tip_{number * 10 + 1}:0 "{head}"',
                f' kehillah_reading_tip_{number * 10 + 2}:0 "{head}\\n\\nYou have read this book this way."',
                f' kehillah_reading_tip_{number * 10 + 3}:0 "{head}\\n\\nYou learned it, but your present rite\'s tradition rejects it."',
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
                # 2026-12-15 (Daniel, on the Esteemed Tosefta's "Iyyun · Open"): a book with no
                # depth in your rite is read or not read; "Open" read as a track.
                elif state == 1:
                    word = "#weak Not yet read#!"
                elif state == 2:
                    word = "#high Read#!"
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
                f' kehillah_pip_tt_{k * 10 + 3}:0 "#T {w}#!\\nKnown in your rite. Relevant commentaries or a qualified teacher may help you reach it."',
                f' kehillah_pip_tt_{k * 10 + 4}:0 "#T {w}#!\\nNot reached in your rite. Reached in another rite of your faith: "',
                f' kehillah_pip_tt_{k * 10 + 5}:0 "#T {w}#!\\nThis depth is not currently preserved in your rite. Studying for it carries a #N -[GetPlayer.MakeScope.ScriptValue(\'kehillah_depth_frontier_penalty\')|0]%#! frontier penalty."']
    loc += [' KEHILLAH_PIP_TT_END:0 "."']
    # The depth part of the tooltip on a core text: depth * 100 + frontier * 10 + received.
    # 2026-12-15 (F2 blocks 3-4, stage 5 part 2): your depth "n of max" and the next step's
    # chance, your rite's deepest and who reached it, and what helps are the track's own lines
    # (scripts/kehillah_track_chance.py). What is left here: a former teacher's gift, and a
    # warning when the next step passes your rite's deepest.
    for d in range(0, 6):
        for f in range(0, 6):
            for r in range(0, 6):
                lines = []
                if r:
                    lines.append(f"Received from a teacher: #V {depth_word[r]}#!")
                if d < 5 and d >= f:
                    lines.append("#weak The next step goes past your rite's deepest, so it is harder.#!")
                body = "\\n".join(lines)
                loc += [f' kehillah_reading_tipd_{d * 100 + f * 10 + r}:0 "{body}"']
    loc += [' KEHILLAH_TRACK_NL:0 "\\n"']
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
                "# Reader scope: take up a reading the rite forbids (kehillah_reading_defy_effect).",
                "kehillah_reading_defy_by_id_effect = {"]
    effects += [f"\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ $ID$ = {ids[m]} }} kehillah_reading_defy_effect = {{ M = {m} }} }}"
                for i, m in enumerate(OPPOSABLE)]
    effects += [f"\telse_if = {{ limit = {{ $ID$ = {ORAL_IYYUN_ID} }} kehillah_reading_know_effect = {{ M = iyyun }} kehillah_reading_defy_cost_effect = {{ M = {ORAL_IYYUN} }} }}"]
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
    about = about_short
    status = {1: "#weak open to study#!", 2: "#P mastered#!", 3: "#weak #I mastered, rejected by your present rite#!#!", 4: "#N unknown to you#!"}
    # 2026-12-11: help lines link the reading concepts (common/game_concepts/kehillah_reading_concepts.txt).
    help_line = {1: "A master who knows this reading, or a commentary written in it, helps most. See [kehillah_reading|E].",
                 2: "You can teach it to others who study this work.",
                 3: "Your present rite's tradition rejects this reading. You keep what you learned, but cannot study through it while you belong to this rite.",
                 4: "You cannot study this work this way yet. It opens when your rite holds the reading, you hold a tenet that favours it, or you learn it from a book that teaches it, and the book has enough [kehillah_book_standing|E] in your rite to offer it."}
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        for state in (1, 2, 3, 4):
            loc += [f' kehillah_reading_icon_tt_{number * 10 + state}:0 "{FAMILY_LINK[FAMILY[method]]} · {label}, {status[state]}\\n{about[FAMILY[method]]}\\n#weak {help_line[state]}#!"']
    loc += [' kehillah_reading_icon_tt_0:0 ""', ' kehillah_reading_name_0:0 ""']
    write_rite_panel(values, loc)
    loc += [
            ' KEHILLAH_LIB_ROW_READINGS_LABEL:0 "Readings"',
            ' KEHILLAH_LIB_READINGS_NONE:0 "#weak None open to you yet#!"',
            ' KEHILLAH_LIB_READINGS_NONE_TT:0 "This work offers no [kehillah_reading|E] you can study yet. A reading opens when your rite [kehillah_reading_recognized|E] it, when you hold a tenet that favours it, or when you have learned it from a book or a teacher, and when this book has enough [kehillah_book_standing|E] in your rite to carry it."',
            ' KEHILLAH_LIB_READING_FRACTION_TT:0 "Readings of this work you have mastered, of those open to you."']
    loc += [' KEHILLAH_LIB_ROW_READINGS:0 "Readings"',
            ' KEHILLAH_LIB_ROW_READINGS_TT:0 "The ways this work can be read: ' + ', '.join(FAMILY_LINK.values()) + '. A check marks one you have mastered. A grey name is not open to you yet. Hover a name for its reading. See [kehillah_reading|E]."']

    write_debug_window(methods, carry, ids, values, effects, loc)
    # 2026-12-14 study rework, stage 2: the Read event (scripts/kehillah_reading_read.py).
    from kehillah_reading_read import write_read_event
    write_read_event(methods, order, triggers, effects, loc, custom)
    # Stage 3: depth-step Piety and the reading-family modifiers (scripts/kehillah_reading_rewards.py).
    from kehillah_reading_rewards import write_rewards
    write_rewards(methods, profiles, values, triggers, effects, loc)


# ---- Debug window (2026-12-11, Daniel: "build some UI to help me understand
# what's going on ... a temporary window I can pull up with a console command").
# `event kehillah_reading_debug.1`: the player's rite, reading by reading, with
# the parts of each score; its options open the books behind each family.
# Hidden from play: nothing fires these events. Generated into
# events/kehillah_reading_debug_generated_events.txt.
def write_debug_window(methods, carry, ids, values, effects, loc):
    # 2026-12-14 study rework, stage 1: the score is gone (reading-traditions R5); the
    # window lists what the rite holds and the source of each hold.
    import os
    loc += [' kehillah_reading_debug.1.t:0 "Debug: How Your Rite Reads"',
            ' kehillah_reading_debug.1.desc:0 "What your rite holds, from its tradition and its tenets. Held readings are open to every member; favoured ones also get a bonus."',
            ' kehillah_reading_debug.1.recompute:0 "Reckon again now (like 1 January)"',
            ' kehillah_reading_debug.1.close:0 "Close"',
            ' kehillah_reading_dbg_src_base:0 " #weak (base reading of the tradition)#!"',
            ' kehillah_reading_dbg_src_tenet:0 " #weak (a tenet of the rite favours it)#!"',
            ' kehillah_reading_dbg_src_opposed:0 " #N (the tradition rejects it)#!"']
    for method, (number, label) in methods.items():
        fmt = FAMILY_FORMAT[FAMILY[method]]
        state = f"[Localize( Concatenate( \'kehillah_reading_state_name_\', IntToString( FixedPointToInt( GetPlayer.MakeScope.ScriptValue( \'kehillah_reading_rite_state_{method}\' ) ) ) ) )]"
        loc += [f' kehillah_reading_dbg_line_{method}:0 "\\n#{fmt} {label}#! #weak ({FAMILY_NAME[FAMILY[method]]})#!: #bold {state}#!"']
    ev = ["\ufeffnamespace = kehillah_reading_debug", "",
          "# GENERATED by scripts/kehillah_reading_traditions.py (write_debug_window).",
          "# Console only: `event kehillah_reading_debug.1`. Nothing in play fires these.", ""]
    ev += ["kehillah_reading_debug.1 = {", "\ttype = character_event", "\ttitle = kehillah_reading_debug.1.t",
           "\tdesc = {", "\t\tdesc = kehillah_reading_debug.1.desc"]
    for method in methods:
        ev += [f"\t\tdesc = kehillah_reading_dbg_line_{method}",
               f"\t\ttriggered_desc = {{ trigger = {{ rite ?= {{ kehillah_reading_doctrine_caps_{method}_trigger = yes }} }} desc = kehillah_reading_dbg_src_opposed }}",
               f"\t\ttriggered_desc = {{ trigger = {{ kehillah_reading_rite_state_{method} = 3 }} desc = kehillah_reading_dbg_src_tenet }}",
               f"\t\ttriggered_desc = {{ trigger = {{ kehillah_reading_rite_state_{method} = 2 }} desc = kehillah_reading_dbg_src_base }}"]
    ev += ["\t}", "\ttheme = learning", "\tleft_portrait = root",
           "\toption = {", "\t\tname = kehillah_reading_debug.1.recompute",
           "\t\tkehillah_reading_update_all_rites_effect = { SILENT = no }",
           "\t\ttrigger_event = kehillah_reading_debug.1", "\t}",
           "\toption = { name = kehillah_reading_debug.1.close }", "}", ""]
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "events", "kehillah_reading_debug_generated_events.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ev))
