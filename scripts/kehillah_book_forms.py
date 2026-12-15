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
    "work_leviticus_rabbah": [([TORAH], {"midrash": M}), ([NEVIIM, KETUVIM], {"homiletics": S})],
    "work_tanhuma": [([TORAH], {"midrash": L}), ([NEVIIM, KETUVIM], {"homiletics": S})],
    "work_pesikta_derav_kahana": [([NEVIIM], {"homiletics": L, "midrash": S})],
    "work_mekhilta": [([TORAH], {"midrash": M})],
    "work_sifra": [([TORAH], {"midrash": M})],
    "work_sifre_numbers": [([TORAH], {"midrash": M})],
    "work_sifre_deuteronomy": [([TORAH], {"midrash": M})],
    "work_lamentations_rabbah": [([KETUVIM], {"midrash": M, "homiletics": S})],
    "work_pirkei_derabbi_eliezer": [([TORAH], {"midrash": M})],
    "work_seder_olam_rabbah": [([TORAH, NEVIIM], {"midrash": S})],
}

# C and D3-D7: the family each other book helps, as {reading: size} on every core text's
# track in that reading. Analysis is Peshat and Iyyun; Law is Pesak (and Tradition on the
# Orit); Preaching is Homiletics and Aggadah (and Devotion on the Orit); Esoteric is Sod.
ANALYSIS = {"pshat": S, "iyyun": S}
LAW = {"pesak": S, "tradition": S}
PREACHING = {"homiletics": S, "aggadah": S, "devotion": S}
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
