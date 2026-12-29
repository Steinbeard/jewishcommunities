"""What books give (docs/spec/2026-12-14-study-rework.md, stage 3: C and D).

FORMS is the catalog's `form` field (written into kehillah_library_catalog.json by
set_forms below, so the catalog holds it as the spec asks).

COMMENTARY (D2): a commentary, translation or midrash collection helps a step of depth on
its target, in each reading it uses, at its own strength. It counts in full once read and at
half from the shelf, and every one stacks (Decisions, "Study bonuses").

FAMILY (C, D3-D7): other books give weaker bonuses, aimed at a reading family, to every core
text's track in those readings. They also count in full once read, half from the shelf. As
built they stack too, but their sum is capped (kehillah_study_family_bonus_max, a tunable this
build adds: fifteen codes would otherwise add +75 to Pesak).
"""
import json
from pathlib import Path

S, M, L = "small", "medium", "large"

TORAH, NEVIIM, KETUVIM = "work_tanakh_torah", "work_tanakh_neviim", "work_tanakh_ketuvim"
MISHNAH, SAMARITAN, ORIT = "work_mishnah", "work_samaritan_pentateuch", "work_orit"
BAVLI = [f"work_bavli_{o}" for o in ("zeraim", "moed", "nashim", "nezikin", "kodashim", "tahorot")]


def bavli(*orders):
    return [f"work_bavli_{o}" for o in orders]


FORMS = {
    **dict.fromkeys(("tanakh_torah", "tanakh_neviim", "tanakh_ketuvim", "samaritan_pentateuch", "orit"), "scripture"),
    **dict.fromkeys(("mishnah", "bavli_zeraim", "bavli_moed", "bavli_nashim", "bavli_nezikin", "bavli_kodashim",
                     "bavli_tahorot", "yerushalmi_zeraim", "yerushalmi_moed", "yerushalmi_nashim",
                     "yerushalmi_nezikin"), "oral_torah"),
    **dict.fromkeys(("targum_onkelos", "targum_jonathan", "targum_pseudo_jonathan", "samaritan_targum"), "translation"),
    **dict.fromkeys(("rashi_torah", "rashi_talmud", "rabbenu_hananel", "tosafot", "siponto_zeraim", "tosefta",
                     "ibn_ezra_torah", "ramban_torah", "yefet_commentary", "salmon_ben_jeroham_commentary",
                     "sefer_hamivhar"), "commentary"),
    **dict.fromkeys(("lekach_tov", "genesis_rabbah", "leviticus_rabbah", "tanhuma", "pesikta_derav_kahana",
                     "mekhilta", "sifra", "sifre_numbers", "sifre_deuteronomy", "lamentations_rabbah",
                     "pirkei_derabbi_eliezer", "seder_olam_rabbah"), "midrash"),
    **dict.fromkeys(("halakhot_gedolot", "hilkhot_harif", "mishneh_torah", "sefer_mitzvot_gadol", "or_zarua",
                     "sefer_hachinukh", "arbaah_turim", "maggid_mishneh", "anan_sefer_hamitzvot", "kitab_alanwar",
                     "levi_ben_yefet_mitzvot", "eshkol_hakofer", "teezaza_sanbat"), "code"),
    **dict.fromkeys(("responsa_maharam", "responsa_rashba"), "responsa"),
    **dict.fromkeys(("seder_rav_amram", "machzor_vitry", "sefer_hamanhig", "defter"), "liturgy"),
    **dict.fromkeys(("chovot_halevavot", "sefer_hasidim", "maalot_hamiddot", "avot_derabbi_natan"), "ethics"),
    **dict.fromkeys(("diwan_dunash", "diwan_samuel_hanagid", "diwan_ibn_gabirol"), "poetry"),
    **dict.fromkeys(("philo_allegorical", "moreh_nevukhim", "ibn_tibbon_moreh", "mekor_hayyim",
                     "theology_of_aristotle", "milhamot_hashem"), "philosophy_allegorical"),
    **dict.fromkeys(("emunot_vedeot", "etz_hayyim_karaite"), "philosophy_rationalist"),
    # Not in the spec's tables: Samaritan theology, given a form with no rewards yet.
    "memar_marqah": "theology",
    "kuzari": "apologetic",
    **dict.fromkeys(("toldot_yeshu", "sefer_haberit"), "polemic"),
    **dict.fromkeys(("sefer_haqabbalah", "iggeret_rav_sherira", "sefer_yosippon", "josephus_jewish_war",
                     "cochin_copper_plates"), "history"),
    **dict.fromkeys(("sefer_yetzirah", "hekhalot_rabbati", "shiur_qomah", "sefer_harazim", "sefer_habahir",
                     "zohar"), "mysticism"),
    **dict.fromkeys(("agron_david_al_fasi", "radak_shorashim"), "grammar"),
    "galen_de_usu_partium": "science",
    # 2026-12-18 catalog audit: 24 works added (docs/implementation/2026-12-18-catalog-audit.md).
    **dict.fromkeys(("kitab_almuhtawi", "or_adonai", "sefer_haikkarim"), "philosophy_rationalist"),
    **dict.fromkeys(("kitab_alkafi", "sefer_hayashar_jeshua", "sheiltot", "sefer_harokeach", "piskei_harosh",
                     "gan_eden"), "code"),
    **dict.fromkeys(("tulida", "gezerot_tatnu", "massaot_binyamin"), "history"),
    **dict.fromkeys(("radak_neviim", "sefer_haarukh"), "commentary"),
    **dict.fromkeys(("enoch", "shaarei_orah", "sefer_hakhmoni"), "mysticism"),
    "jubilees": "midrash", "kitab_altabbakh": "theology", "machberet_menahem": "grammar",
    "piyyutei_kallir": "poetry", "vikuach_haramban": "polemic", "tafsir_saadia": "translation",
    "shaarei_teshuvah": "ethics",
}
FORMS = {f"work_{key}": form for key, form in FORMS.items()}

# D2: source -> [(targets, {reading: size})]. The Mekhilta's "Pesak (Law) S" on the Torah is
# dropped: the Torah has no Pesak track.
COMMENTARY = {
    "work_targum_onkelos": [([TORAH], {"pshat": L})],
    "work_targum_jonathan": [([NEVIIM], {"pshat": M})],
    "work_targum_pseudo_jonathan": [([TORAH], {"midrash": M})],
    "work_samaritan_targum": [([SAMARITAN], {"pshat": M})],
    "work_rashi_torah": [([TORAH], {"pshat": L, "midrash": M})],
    "work_rashi_talmud": [(BAVLI, {"iyyun": L})],
    "work_rabbenu_hananel": [(bavli("moed", "nashim", "nezikin"), {"iyyun": M})],
    "work_tosafot": [(bavli("moed", "nashim", "nezikin", "kodashim"), {"iyyun": L, "pesak": M})],
    "work_siponto_zeraim": [([MISHNAH] + bavli("zeraim"), {"iyyun": M})],
    "work_tosefta": [([MISHNAH], {"iyyun": M})],
    "work_ibn_ezra_torah": [([TORAH], {"pshat": L, "esoteric": S})],
    "work_ramban_torah": [([TORAH], {"esoteric": L, "pshat": M})],
    "work_yefet_commentary": [([TORAH, NEVIIM, KETUVIM], {"pshat": M})],
    "work_salmon_ben_jeroham_commentary": [([NEVIIM, KETUVIM], {"pshat": M})],
    "work_sefer_hamivhar": [([TORAH], {"pshat": M})],
    "work_lekach_tov": [([TORAH], {"midrash": M, "pshat": S})],
    "work_genesis_rabbah": [([TORAH], {"midrash": L})],
    "work_leviticus_rabbah": [([TORAH], {"midrash": M}), ([NEVIIM, KETUVIM], {"midrash": S})],
    "work_tanhuma": [([TORAH], {"midrash": L}), ([NEVIIM, KETUVIM], {"midrash": S})],
    "work_pesikta_derav_kahana": [([NEVIIM], {"midrash": L})],
    "work_mekhilta": [([TORAH], {"midrash": M})],
    "work_sifra": [([TORAH], {"midrash": M})],
    "work_sifre_numbers": [([TORAH], {"midrash": M})],
    "work_sifre_deuteronomy": [([TORAH], {"midrash": M})],
    "work_lamentations_rabbah": [([KETUVIM], {"midrash": M})],
    "work_pirkei_derabbi_eliezer": [([TORAH], {"midrash": M})],
    "work_seder_olam_rabbah": [([TORAH, NEVIIM], {"midrash": S})],
    # 2026-12-18 catalog audit.
    "work_radak_neviim": [([NEVIIM, KETUVIM], {"pshat": L})],
    "work_tafsir_saadia": [([TORAH], {"pshat": M})],
    "work_jubilees": [([ORIT], {"tradition": M})],
    "work_sefer_haarukh": [(BAVLI, {"iyyun": M})],
}

# C and D3-D7: the family each other book helps, as {reading: size} on every core text's
# track in that reading. Analysis is Peshat and Iyyun; Law is Pesak (and Tradition on the
# Orit); Preaching is Aggadah and Devotion; Esoteric is Sod.
ANALYSIS = {"pshat": S, "iyyun": S}
LAW = {"pesak": S, "tradition": S}
PREACHING = {"aggadah": S, "devotion": S}
ESOTERIC = {"esoteric": S}
REMEZ = {"remez": S}
FAMILY = {}
for key, form in FORMS.items():
    if form in ("code", "responsa"):
        FAMILY[key] = dict(LAW)
    elif form in ("liturgy", "ethics", "poetry", "apologetic") and key != "work_sefer_hamanhig":
        FAMILY[key] = dict(PREACHING)
    elif form == "philosophy_allegorical":
        FAMILY[key] = dict(REMEZ)
    elif form == "philosophy_rationalist":
        FAMILY[key] = dict(ANALYSIS)
    elif form == "mysticism":
        FAMILY[key] = dict(ESOTERIC)
    elif form == "grammar":
        FAMILY[key] = {"pshat": S}
FAMILY["work_kitab_alanwar"].update(ANALYSIS)     # rationalist as well as a code
FAMILY["work_mishneh_torah"].update(REMEZ)        # its first book is philosophy
FAMILY["work_mekor_hayyim"].update(ESOTERIC)      # Neoplatonic: Remez and Sod
FAMILY["work_zohar"] = {"esoteric": M}
FAMILY["work_sefer_hayashar_jeshua"].update(ANALYSIS)   # argued from analogy, not ruled (2026-12-18)

# The core texts these bonuses reach (D1).
TARGETS = {TORAH, NEVIIM, KETUVIM, MISHNAH, SAMARITAN, ORIT}


def is_target(key):
    return key in TARGETS or key.startswith(("work_bavli_", "work_yerushalmi_"))


def commentaries_on(key, method):
    """[(source, size)] for one track of a core text."""
    out = []
    for source, entries in COMMENTARY.items():
        for targets, readings in entries:
            if key in targets and method in readings:
                out.append((source, readings[method]))
    return out


def family_on(key, method):
    return [(source, readings[method]) for source, readings in FAMILY.items() if method in readings] if is_target(key) else []


def set_forms(catalog_path):
    """Write `form` into the catalog (idempotent). Works written in play take theirs from
    the writing scheme's kinds (stage 3, not yet)."""
    path = Path(catalog_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    changed = False
    for key, work in data["works"].items():
        form = FORMS.get(key)
        if form and work.get("form") != form:
            work["form"] = form
            changed = True
    missing = [k for k in data["works"] if not k.startswith("work_authored") and k not in FORMS]
    assert not missing, missing
    if changed:
        path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return changed


# ---- What a book pays on its first Read (C and D2-D7) ----------------------------------
# Only rewards that hook a system already built; the rest wait (see the spec's build record).
LEARNING_LARGE = {f"work_{k}" for k in (
    "philo_allegorical", "moreh_nevukhim", "ibn_tibbon_moreh", "mekor_hayyim", "theology_of_aristotle",
    "milhamot_hashem", "emunot_vedeot", "etz_hayyim_karaite", "sefer_haqabbalah", "iggeret_rav_sherira",
    "sefer_yosippon", "josephus_jewish_war", "galen_de_usu_partium")}
LEARNING_SMALL = {"work_seder_olam_rabbah", "work_kitab_alanwar"}
TRAITS = {"mysticism": "lifestyle_mystic", "poetry": "lifestyle_poet", "science": "lifestyle_physician"}
# Stage 4: the fervour books (Decisions; C, D5, D6), counted for the reader's faith each year.
FERVOUR = {f"work_{k}" for k in ("emunot_vedeot", "kuzari", "toldot_yeshu", "sefer_haberit", "sefer_haqabbalah")}


def read_reward_lines(key):
    form = FORMS.get(key)
    out = []
    if key in LEARNING_LARGE or key in LEARNING_SMALL:
        xp = "kehillah_book_learning_xp_large" if key in LEARNING_LARGE else "kehillah_book_learning_xp_small"
        out += [f"\tadd_learning_lifestyle_xp = {xp}", f"\tkehillah_study_reward_lifestyle_effect = {{ XP = {xp} }}"]
    if form == "liturgy":
        out += ["\tadd_piety = kehillah_book_liturgy_piety"]
    if form == "ethics":
        out += ["\tadd_stress = minor_stress_loss"]
    if form == "poetry" or key == "work_sefer_yosippon":
        out += ["\tadd_prestige = minor_prestige_gain"]
    if form in TRAITS:
        trait = TRAITS[form]
        out += [f"\tif = {{ limit = {{ has_trait = {trait} }} add_trait_xp = {{ trait = {trait} value = kehillah_book_trait_xp }} }}",
                f"\telse = {{ add_trait = {trait} }}"]
    if key == "work_sefer_yosippon":
        out += ["\tkehillah_sefer_teach_tenet_effect = { TENET = tenet_kehillah_kiddush_hashem }"]
    if key in FERVOUR:
        out += ["\tfaith = { kehillah_fervour_read_effect = yes }"]
    # D4, D6: books with rewards of their own (kehillah_book_read_extras_effects.txt).
    extra = {"work_sefer_haberit": "haberit", "work_sefer_haqabbalah": "haqabbalah",
             "work_iggeret_rav_sherira": "sherira", "work_josephus_jewish_war": "josephus",
             "work_diwan_samuel_hanagid": "nagid"}.get(key)
    if extra:
        out += [f"\tkehillah_book_read_{extra}_effect = yes"]
    return out


def write_read_rewards(order, path):
    """common/scripted_effects/kehillah_book_read_generated_effects.txt: one effect per work,
    run on its first Read (kehillah_sefer_after_study_effect)."""
    lines = ["\ufeff# GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file.",
             "# What each book pays on its first Read, by its form (docs/spec/2026-12-14-study-rework.md, C, D).",
             "# Reader scope."]
    for key in order:
        body = read_reward_lines(key)
        lines += [f"kehillah_book_read_{key}_effect = {{"] + (body or ["\t# nothing beyond the shared rewards"]) + ["}"]
    Path(path).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


# ---- Stage 5 (F): what the book card says a book gives ---------------------------------
# kehillah_book_gives_<work>: its study bonuses as sizes (never numbers), each reading linked
# to its own concept (kehillah_reading_<m>, generated here). The first-Read rewards are shown
# by the game itself, from a scripted GUI per work whose effect is kehillah_book_read_<work>_effect
# (BuildTooltip). kehillah_book_read_state_<work>, for the card: units 1 read, 2 on your shelf
# unread; +10 when it has study bonuses; +100 when it has first-Read rewards; +1000 on a core
# text, whose steps count toward the reading-family modifiers.
READING_ABOUT = {
    "midrash": "Scripture opened verse by verse through the sages' midrash.",
    "pshat": "The plain sense of the verse, read word by word and in its context.",
    "esoteric": "The hidden order beneath the words, kept for the few.",
    "iyyun": "Close analysis of the Talmud's argument, line set against line.",
    "pesak": "The text read for its law: what it requires, and on whose authority.",
    "aggadah": "The Talmud's stories and sayings, read for what they teach.",
    "philosophy": "The faith set out by reason, against its doubters.",
    "tradition": "The text as the community has always kept and recited it.",
    "devotion": "The text read as prayer, and as a discipline of the heart.",
    "mysticism": "Creation, the divine chariot and the Names, read for what lies behind them.",
    "remez": "The hint in the verse: an allegory pointing past its plain sense.",
}
# 2026-12-29: which kind of answer a reading carries in the Bet Din (common/game_concepts/kehillah_din_concepts.txt).
READING_AT_COURT = {
    "iyyun": "At court it carries [Concept('kehillah_din_another_reading','another reading')|E].",
    "pesak": "At court it carries [Concept('kehillah_din_settled_law','settled law')|E].",
    "aggadah": "At court it carries [Concept('kehillah_din_another_reading','another reading')|E].",
}
SIZE_WORD = {S: "Small", M: "Medium", L: "Large"}


# 2026-12-15 (Daniel: the reward must read as "a precise mechanical reward backed by the game"):
# each study bonus shows its number, read from the script value it adds, so the two cannot drift.
def bonus_pct(size, shelf=False):
    value = f"kehillah_study_{'shelf' if shelf else 'bonus'}_{size}"
    return f"#P +[GetPlayer.MakeScope.ScriptValue('{value}')|0]%#!"


def study_bonus_line(size, description, read=False, family=False):
    lines = [f"• {description}: {bonus_pct(size)}" + (" #weak after reading#!" if not read else "")]
    if not read:
        lines.append(f"  #weak Unread on your shelf:#! {bonus_pct(size, True)}")
    if family:
        lines.append("  #weak Combined family bonus cap:#! "
                     "#P +[GetPlayer.MakeScope.ScriptValue('kehillah_study_family_bonus_max')|0]%#!")
    return "\\n".join(lines)


# The words for a modifier's stats, in the card's reward lines.
STAT_WORD = {"learning": "Learning", "stewardship": "Stewardship", "diplomacy": "Diplomacy", "intrigue": "Intrigue",
             "monthly_piety_gain_mult": "monthly Piety", "stress_loss_mult": "Stress loss"}


def level_text(level):
    parts = []
    for k, v in level.items():
        if k.endswith("_mult"):
            parts.append(f"#P +{round(float(v) * 100)}%#! {STAT_WORD[k]}")
        else:
            parts.append(f"#P +{v}#! {STAT_WORD[k]}")
    return " and ".join(parts)


# 2026-12-15 (Daniel: "too much info"; every level should give something): the card's reward
# hover is a rule line by the book's kind in your rite, then two summary lines the GUI builds from
# kehillah_book_rw_<e|r>_<stat>_<work> (kehillah_reading_rewards.SUMMARY). Each reading's own
# ladder is in its track tooltip (kehillah_track_ladder_<reading id>_<max depth>).
RULE = {0: "Each level gives lasting XP in its skill.",
        1: "Each level gives lasting XP; the last gives more.",
        2: "Each level gives lasting XP; the last two give more."}


def ladder_loc(methods):
    """kehillah_track_ladder_<id>_<max depth>: one reading's rewards, level by level."""
    from kehillah_reading_rewards import READING_STAT, STAT_LEVELS, XP_SKILL, XP_STEP
    out = []
    for m, (number, _label) in methods.items():
        for mx in range(6):
            if m not in READING_STAT or mx == 0:
                out.append(f' kehillah_track_ladder_{number}_{mx}:0 ""')
                continue
            kind = 2 if mx >= 4 else 1 if mx == 3 else 0
            cap = mx - kind
            xp = STAT_WORD_XP[XP_SKILL[m]]
            # 2026-12-15 (Daniel: the five lines took too much space): two lines, as a vanilla
            # modifier tooltip would put them.
            lines = [f"Each level: #P +{XP_STEP}%#! {xp}, up to #P +{cap * XP_STEP}%#!" if cap > 1
                     else f"Level 1: #P +{XP_STEP}%#! {xp}"]
            if kind:
                lines.append(" · ".join(f"Level {cap + f}: {level_text(STAT_LEVELS[READING_STAT[m]][f - 1])}"
                                        for f in range(1, kind + 1)))
            out.append(f' kehillah_track_ladder_{number}_{mx}:0 "\\n#weak Lasting reward#!\\n' + "\\n".join(lines) + '"')
    return out


STAT_WORD_XP = {"learning": "Learning XP", "stewardship": "Stewardship XP", "diplomacy": "Diplomacy XP",
                "intrigue": "Intrigue XP"}


def step_icons(key, track_readings):
    from kehillah_reading_rewards import READING_STAT, STAT_ICON
    return [STAT_ICON[READING_STAT[m]] for m in track_readings if m in READING_STAT]


def reading_link(m):
    return f"[kehillah_reading_{m}|E]"


def name_list(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


# The core texts as they read inside a sentence (their card names begin "The Torah",
# "Talmud Bavli: Moed"). A Bavli order is named by its card's tractate where it has one.
IN_SENTENCE = {TORAH: "the Torah", NEVIIM: "Nevi'im", KETUVIM: "Ketuvim", MISHNAH: "the Mishnah",
               SAMARITAN: "the Samaritan Pentateuch", ORIT: "the Orit"}
BAVLI_NAME = {"work_bavli_zeraim": "Berakhot", "work_bavli_moed": "Moed", "work_bavli_nashim": "Nashim",
              "work_bavli_nezikin": "Nezikin", "work_bavli_kodashim": "Kodashim", "work_bavli_tahorot": "Niddah"}


def target_names(targets):
    bavli_part = [t for t in targets if t in BAVLI_NAME]
    parts = [IN_SENTENCE[t] for t in targets if t not in BAVLI_NAME]
    if bavli_part:
        parts.append("every order of the Bavli" if sorted(bavli_part) == sorted(BAVLI)
                     else "the Bavli's " + name_list([BAVLI_NAME[t] for t in bavli_part]))
    return name_list(parts)


def gives_lines(key, read=False):
    out = []
    for targets, readings in COMMENTARY.get(key, ()):
        for m, size in readings.items():
            out.append(study_bonus_line(size, f"Each step of {reading_link(m)} on {target_names(targets)}", read))
    fam = FAMILY.get(key, {})
    by_size = {}
    for m, size in fam.items():
        by_size.setdefault(size, []).append(m)
    for size in (L, M, S):
        if size in by_size:
            out.append(study_bonus_line(size, f"Each step of {name_list([reading_link(m) for m in by_size[size]])} "
                                        "on every core text", read, family=True))
    if FORMS.get(key) == "grammar":
        out.append("#P +[GetPlayer.MakeScope.ScriptValue('kehillah_book_grammar_bonus')|0]%#! to the chance of mastering every Hebrew book")
    # Lasting effects that are not study bonuses (D6).
    out += {
        "work_toldot_yeshu": ["Its readers have their answers ready when a priest comes to argue",
                              "#N Under a Christian lord, a library that holds it makes an accusation likelier#!"],
        "work_sefer_haqabbalah": ["Your reviews of Karaite books carry more weight"],
        "work_cochin_copper_plates": ["Your Shtadlan's petitions for a better charter succeed more often"],
    }.get(key, [])
    return out


# 2026-12-15 (Daniel: "maybe just reward: icons and the tooltip shows the detailed mechanical
# rewards"): one icon per kind of reward, in a fixed order; the card's hover gives the numbers.
EXTRA_ICONS = {"work_sefer_haberit": ["opinion_icon"], "work_sefer_haqabbalah": ["opinion_icon", "religious_icon"],
               "work_iggeret_rav_sherira": ["opinion_icon"], "work_josephus_jewish_war": ["opinion_icon"],
               "work_diwan_samuel_hanagid": ["martial_lifestyle_icon", "opinion_icon"],
               "work_toldot_yeshu": ["religious_icon"], "work_cochin_copper_plates": ["diplomacy_lifestyle_icon"]}


def reward_icons(key):
    form = FORMS.get(key)
    icons = []
    if gives_lines(key):
        icons.append("skill_learning_icon")
    if key in LEARNING_LARGE or key in LEARNING_SMALL:
        icons.append("learning_lifestyle_icon")
    if form == "liturgy":
        icons.append("piety_icon")
    if form == "ethics":
        icons.append("stress_loss_icon")
    if form == "poetry" or key == "work_sefer_yosippon":
        icons.append("prestige_icon")
    if form in TRAITS or key == "work_sefer_yosippon":
        icons.append("lifestyle_icon")
    if key in FERVOUR:
        icons.append("fervor_icon")
    for icon in EXTRA_ICONS.get(key, []):
        if icon not in icons:
            icons.append(icon)
    return icons


def way_place(m):
    """Which kinds of text this reading is the way's name on."""
    from kehillah_reading_traditions import WAY_CELLS
    kinds = ("as read on Scripture", "as read on the Talmud", "as read on books of thought")
    places = [k for cells in WAY_CELLS.values() for k, ms in zip(kinds, cells) if m in ms]
    return places[0] if len(places) == 1 else places[0] + " and " + places[1].replace("as read ", "")


def write_card_lines(root, order, methods, short_name, family_of, family_name, court=None):
    """Stage 5: the per-reading concepts, the gives text, the read-state code and the
    first-Read scripted GUIs (docs/spec/2026-12-14-study-rework.md, F)."""
    from kehillah_reading_traditions import FAMILY_LINK, WAY_CELLS, about_short
    root = Path(root)
    concepts = ["\ufeff# GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file.",
                "# One concept per reading, linked wherever a reading is named (study rework, F).", ""]
    loc = ["\ufeffl_english:", " # GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file."]
    for m in methods:
        concepts += [f"kehillah_reading_{m} = {{", "\tparent = kehillah_reading",
                     '\ttexture = "gfx/interface/icons/icon_skill_learning.dds"', "}"]
        loc += [f' game_concept_kehillah_reading_{m}:0 "{short_name[m]}"',
                f' game_concept_kehillah_reading_{m}_desc:0 "{READING_ABOUT[m]}{" " + READING_AT_COURT[m] if m in READING_AT_COURT else ""}\\n\\n'
                f'#weak A [kehillah_reading|E], of the way called #!{FAMILY_LINK[family_of[m]]}#weak , {way_place(m)}.#!"']
    # The six ways of reading (2026-12-21): one concept each, with its cells.
    kinds = ("On Scripture", "On the Talmud", "On books of thought")
    for way, cells in WAY_CELLS.items():
        concepts += [f"kehillah_way_{way} = {{", "\tparent = kehillah_reading",
                     '\ttexture = "gfx/interface/icons/icon_skill_learning.dds"', "}"]
        body = "\\n".join(f"{kind}: {' or '.join(f'[kehillah_reading_{m}|E]' for m in ms)}" for kind, ms in zip(kinds, cells) if ms)
        loc += [f' game_concept_kehillah_way_{way}:0 "{family_name[way]}"',
                f' game_concept_kehillah_way_{way}_desc:0 "{about_short[way]}\\n\\n{body}\\n\\n'
                f'#weak The same habit of mind, applied to a different kind of book. Each is learned on its own: knowing one does not open another.#!"']
    values = ["\ufeff# GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file.",
              "# Character scope: what the book card shows of a book's gifts (study rework, F).", ""]
    guis = ["\ufeff# GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file.",
            "# Never executed: the book card shows each effect's tooltip, what a first Read pays.", ""]
    loc += [' KEHILLAH_BOOK_WHEN_READ:0 "When read"',
            ' KEHILLAH_BOOK_SHELF_HALF:0 "On your shelf now: half of these study bonuses."',
            ' KEHILLAH_BOOK_READ_MARK:0 "Read @check_icon!"',
            ' KEHILLAH_BOOK_LASTING_HEAD:0 "#T What it gives you#!\\n"',
            ' KEHILLAH_BOOK_REWARD_HEAD:0 "#weak Reward:#!"',
            ' KEHILLAH_BOOK_REWARD_READ:0 "#weak Read @check_icon!  Reward:#!"',
            ' KEHILLAH_BOOK_FIRST_READ_HEAD:0 "#T First read#!"',
            ' KEHILLAH_BOOK_STUDY_HEAD:0 "#T Study benefits#!"',
            ' KEHILLAH_BOOK_STUDY_HEAD_READ:0 "#T Study benefits#!"',
            ' kehillah_book_reward_icons_none:0 ""',
            ' KEHILLAH_LIB_SPACE:0 " "']
    from kehillah_track_chance import track_profiles
    tracks = track_profiles(root, methods)
    from kehillah_reading_rewards import GROUPS, SUMMARY, summary_zero_values
    loc += [' KEHILLAH_BOOK_STEPS_HEAD:0 "#T Going deeper#!"', ' kehillah_book_steps_none:0 ""',
            *[f' KEHILLAH_BOOK_RULE_{k}:0 "#weak {v}#!"' for k, v in RULE.items()],
            ' KEHILLAH_RW_EARNED:0 "#T Earned:#!"', ' KEHILLAH_RW_LEFT:0 "#T Still to earn:#!"',
            ' KEHILLAH_RW_SEP:0 "  ·  "', ' KEHILLAH_RW_LEAD:0 "  "',
            ' KEHILLAH_RW_XP_OPEN:0 " (+"', ' KEHILLAH_RW_XP_CLOSE:0 "% XP)"',
            *[f' KEHILLAH_RW_I_{g}:0 "@{i}! +"' for g, _f, _x, i, _w in GROUPS],
            *[f' KEHILLAH_RW_W_{g}:0 "{"%" if not x else ""} {w}"' for g, _f, x, _i, w in GROUPS],
            *[f' KEHILLAH_RW_XPW_{g}:0 "% {w} XP"' for g, _f, x, _i, w in GROUPS if x]]
    loc += ladder_loc(methods)
    for key in order:
        # 2026-12-21: what a judge may cite it on (scripts/kehillah_din_topics.py).
        court_lines = [court[key]] if court and court.get(key) else []
        lines = gives_lines(key) + court_lines
        rewards = bool(read_reward_lines(key))
        has_steps = key in tracks
        static = (10 if lines else 0) + (100 if rewards else 0)
        if key not in tracks:
            # The card's reward lines and track ladders read these for every book.
            values += [f"kehillah_track_reward_kind_{key} = {{ value = 0 }}", f"kehillah_reading_{key}_max_depth = {{ value = 0 }}",
                       *summary_zero_values(key)]
        loc += [
                f' kehillah_book_gives_read_{key}:0 "{(chr(92) + "n").join(gives_lines(key, True) + court_lines)}"']
        if static or has_steps:
            values += [f"kehillah_book_read_state_{key} = {{", f"\tvalue = {static}",
                       *([f"\tif = {{ limit = {{ kehillah_reading_{key}_max_depth > 0 }} add = 1000 }}"] if has_steps else []),
                       f"\tif = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} }} add = 1 }}",
                       f"\telse_if = {{ limit = {{ kehillah_reading_shelf_aid_trigger = {{ WORK = {key} }} }} add = 2 }}", "}"]
        else:
            values += [f"kehillah_book_read_state_{key} = {{ value = 0 if = {{ limit = {{ is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{key} }} }} add = 1 }} }}"]
        body = "\\n".join(lines)
        loc += [f' kehillah_book_gives_{key}:0 "{body}"',
                f' kehillah_book_reward_icons_{key}:0 "{" ".join("@" + i + "!" for i in reward_icons(key) + [i for i in dict.fromkeys(step_icons(key, tracks.get(key, ()))) if is_target(key) and i not in reward_icons(key)])}"']
        guis += [f"kehillah_book_when_read_{key} = {{", "\tscope = character",
                 f"\teffect = {{ kehillah_book_read_{key}_effect = yes }}", "}"]
    # Any scope: is this work Karaite? (Sefer ha-Qabbalah's readers review those with more weight.)
    data = json.loads((root / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8"))["works"]
    trig = ["\ufeff# GENERATED by scripts/kehillah_book_forms.py -- edit the generator, not this file.",
            "# Any scope: the work is of the Karaite tradition (catalog `tradition`).", ""]
    for key in order:
        karaite = (data.get(key) or {}).get("tradition") == "karaite"
        trig += [f"kehillah_book_is_karaite_{key}_trigger = {{ always = {'yes' if karaite else 'no'} }}"]
    (root / "common/scripted_triggers/kehillah_book_tradition_generated_triggers.txt").write_bytes(("\n".join(trig) + "\n").encode("utf-8"))
    (root / "common/game_concepts/kehillah_reading_method_concepts.txt").write_bytes(("\n".join(concepts) + "\n").encode("utf-8"))
    (root / "common/script_values/kehillah_book_read_state_generated_values.txt").write_bytes(("\n".join(values) + "\n").encode("utf-8"))
    (root / "common/scripted_guis/kehillah_book_when_read_generated_gui.txt").write_bytes(("\n".join(guis) + "\n").encode("utf-8"))
    (root / "localization/english/kehillah_book_gives_generated_l_english.yml").write_bytes(("\n".join(loc) + "\n").encode("utf-8"))
