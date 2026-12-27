"""Generate the writing inspirations (2026-12-21, stage 8): triggers, values, effects, events,
localization, scripted guis and the Learning window's cards.

docs/spec/2026-12-20-ways-of-reading-addendum.md, section 13, and the open genres of
docs/spec/2026-12-24-books-as-objects-and-open-genres.md. The code keeps the old word
"spark"; the player reads "inspiration". An inspiration names a niche, a kind of book
(scripts/kehillah_writing_niches.py), and shows what its author still needs. When every line is
met the book can be written, and it takes a lasting place in the Ledger. No kind is ever full.

Two places per discipline, six slots: parshanut_1 .. hashkafa_2. Slot variables, on the writer:
  kehillah_spark_<slot>_niche   flag:<niche>          _form, _genre   flags
  kehillah_spark_<slot>_work    flag: the text, the glossed commentary, or the book it came from
  kehillah_spark_<slot>_track   flag:t_<text>_<reading> (a gloss: the commentary's), or none
  kehillah_spark_<slot>_way     the reading's id, 0 none
  kehillah_spark_<slot>_tenet, _topic_1, _topic_2     flags, or none
  kehillah_spark_<slot>_tenet_is   the tenet itself, for rules; set only where there is one
  kehillah_spark_<slot>_could   flag: the historical work it could become, or none
  kehillah_spark_<slot>_hist    flag: a historical author's own work, or none
  kehillah_spark_<slot>_r1..r3  1 met, 0 not, -1 no such line; _l1..l3 flag: the line's text
  kehillah_spark_<slot>_have, _need, _count, _raised    the first line's progress: how far of how much,
                                1 if the line shows it, 1 if a book his rite esteems set the mark
  kehillah_spark_<slot>_left    lines still unmet;  _could_left the same for the historical work
  kehillah_spark_<slot>_told    1 told it is one line short, 2 told it is ready
Each measure runs on local variables (kehillah_in_*, kehillah_out_*) through one shared
dispatch, so a slot costs two copies and not a copy of the whole table.
"""

import json
from pathlib import Path

import kehillah_book_subjects as subjects
import kehillah_writing_landmarks as landmarks
import kehillah_writing_niches as N
import kehillah_tenets as tenets
from kehillah_din_topics import DOMAINS, TOPICS, TOPIC_NAMES, TOPIC_ORDERS, topics_of_orders, work_topics


ROOT = Path(__file__).resolve().parents[1]
OUT = {
    "triggers": ROOT / "common/scripted_triggers/kehillah_writing_spark_generated_triggers.txt",
    "values": ROOT / "common/script_values/kehillah_writing_spark_generated_values.txt",
    "effects": ROOT / "common/scripted_effects/kehillah_writing_spark_generated_effects.txt",
    "events": ROOT / "events/kehillah_spark_events.txt",
    "custom": ROOT / "common/customizable_localization/kehillah_spark_custom_loc.txt",
    "sgui": ROOT / "common/scripted_guis/kehillah_spark_generated_gui.txt",
    "loc": ROOT / "localization/english/kehillah_writing_spark_generated_l_english.yml",
    "gui": ROOT / "gui/kehillah_spark_cards.gui",
}
WORKS = json.loads((ROOT / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8"))["works"]

DISCS = {
    # key (= Rabbi trait track): (display name, aptitude value key)
    "parshanut": ("Parshanut", "parshanut"),
    "talmudics": ("Talmudics", "talmudics"),
    "hashkafa": ("Machshavah", "machshava"),
}
DISC_COLOR = {"parshanut": "0.22 0.40 0.66", "talmudics": "0.62 0.20 0.17", "hashkafa": "0.20 0.52 0.42"}
SLOTS = [f"{d}_{n}" for d in DISCS for n in (1, 2)]
# form: (discipline, book genre for the scheme, noun phrase, title case)
FORMS = {
    "torah": ("parshanut", "parshanut", "a Torah commentary", "Torah Commentary"),
    "midrash": ("parshanut", "parshanut", "a midrashic exposition", "Midrashic Exposition"),
    "poetry": ("parshanut", "poetry", "a cycle of sacred poems", "Sacred Poems"),
    "grammar": ("parshanut", "parshanut", "a grammar of the holy tongue", "Grammar of the Holy Tongue"),
    "chronicle": ("parshanut", "parshanut", "a chronicle of our people", "Chronicle"),
    "talmud": ("talmudics", "talmudics", "a Talmud commentary", "Talmud Commentary"),
    "yerushalmi": ("talmudics", "talmudics", "a Yerushalmi commentary", "Yerushalmi Commentary"),
    "law": ("talmudics", "talmudics", "a halakhic treatise", "Halakhic Treatise"),
    "responsa": ("talmudics", "talmudics", "a collection of responsa", "Responsa"),
    "minhag": ("talmudics", "talmudics", "a book of customs", "Book of Customs"),
    "siddur": ("talmudics", "talmudics", "an order of prayer", "Order of Prayer"),
    "tradition_history": ("talmudics", "talmudics", "a chain of the sages", "Chain of the Sages"),
    "scriptural_law": ("talmudics", "talmudics", "a book of Scripture's commandments", "Book of Commandments"),
    "dialogue": ("hashkafa", "hashkafa", "a dialogue on Scripture and law", "Dialogue"),
    "systematic_dialogue": ("hashkafa", "hashkafa", "a dialogue on faith and reason", "Faith and Reason"),
    "mystical": ("hashkafa", "hashkafa", "a work on the hidden order of creation", "Hidden Order of Creation"),
    "disputation": ("hashkafa", "hashkafa", "a disputation for our tradition", "Disputation"),
    "translation": ("hashkafa", "hashkafa", "a glossed translation", "Glossed Translation"),
    "ethics": ("hashkafa", "hashkafa", "an exhortation on righteous conduct", "Ethical Exhortation"),
    "devotion": ("hashkafa", "hashkafa", "a work on the duties of the heart", "Duties of the Heart"),
}
SCRIPTURE = "kehillah_writing_scripture_language_trigger = yes"
RABBANITE_RITE = "rite ?= { kehillah_rite_rabbanite_trigger = yes }"
BASE_GATE = {
    "torah": SCRIPTURE, "midrash": SCRIPTURE, "poetry": f"{SCRIPTURE} has_trait = lifestyle_poet",
    "grammar": SCRIPTURE, "chronicle": f"{SCRIPTURE} learning >= 12",
    "talmud": f"{RABBANITE_RITE} knows_language = language_aramaic", "yerushalmi": "knows_language = language_aramaic",
    "law": RABBANITE_RITE, "responsa": f"{RABBANITE_RITE} kehillah_lib_bavli_mastered_count_value >= 1",
    "minhag": SCRIPTURE, "siddur": f"{RABBANITE_RITE} knows_language = language_israelite",
    # 2026-12-18: a chain of the priests is the Samaritans' own tradition history (the Tulida).
    "tradition_history": "rite ?= { OR = { kehillah_rite_rabbanite_trigger = yes kehillah_rite_samaritan_trigger = yes } }",
    "scriptural_law": "rite ?= { kehillah_rite_toric_trigger = yes }",
    "dialogue": SCRIPTURE,
    "systematic_dialogue": "OR = { knows_language = language_israelite knows_language = language_arabic knows_language = language_greek }",
    "mystical": SCRIPTURE, "disputation": SCRIPTURE,
    "translation": "knows_language = language_israelite OR = { knows_language = language_greek knows_language = language_arabic }",
    "ethics": SCRIPTURE, "devotion": SCRIPTURE,
}

# The book a spark grows from. A work not listed sparks a random form of its
# own discipline.
PREFERRED = {
    "work_tanakh_torah": ["torah"], "work_samaritan_pentateuch": ["torah"], "work_orit": ["torah", "minhag"],
    "work_tanakh_neviim": ["torah", "chronicle", "ethics"], "work_tanakh_ketuvim": ["poetry", "ethics", "chronicle"],
    "work_genesis_rabbah": ["midrash"], "work_leviticus_rabbah": ["midrash"], "work_lamentations_rabbah": ["midrash"],
    "work_pesikta_derav_kahana": ["midrash"], "work_tanhuma": ["midrash"], "work_mekhilta": ["midrash", "law"],
    "work_sifra": ["midrash", "law"], "work_sifre_numbers": ["midrash"], "work_sifre_deuteronomy": ["midrash"],
    "work_pirkei_derabbi_eliezer": ["midrash"],
    "work_targum_onkelos": ["grammar"], "work_targum_jonathan": ["grammar"], "work_targum_pseudo_jonathan": ["grammar"],
    "work_samaritan_targum": ["grammar"],
    "work_josephus_jewish_war": ["chronicle"], "work_seder_olam_rabbah": ["chronicle", "tradition_history"],
    "work_sefer_yosippon": ["chronicle"],
    "work_diwan_dunash": ["poetry"], "work_diwan_samuel_hanagid": ["poetry"], "work_diwan_ibn_gabirol": ["poetry"],
    "work_bavli_zeraim": ["talmud", "law"], "work_bavli_moed": ["talmud", "law"], "work_bavli_nashim": ["talmud", "law"],
    "work_bavli_nezikin": ["talmud", "law"], "work_bavli_kodashim": ["talmud"], "work_bavli_tahorot": ["talmud"],
    "work_yerushalmi_zeraim": ["yerushalmi"], "work_yerushalmi_moed": ["yerushalmi"],
    "work_yerushalmi_nashim": ["yerushalmi"], "work_yerushalmi_nezikin": ["yerushalmi"],
    "work_mishnah": ["minhag", "siddur", "tradition_history"], "work_tosefta": ["law", "minhag"],
    "work_halakhot_gedolot": ["law"], "work_hilkhot_harif": ["law"], "work_mishneh_torah": ["law"],
    "work_seder_rav_amram": ["siddur"], "work_iggeret_rav_sherira": ["tradition_history"],
    "work_avot_derabbi_natan": ["ethics", "tradition_history"],
    "work_anan_sefer_hamitzvot": ["scriptural_law"], "work_levi_ben_yefet_mitzvot": ["scriptural_law"],
    "work_sefer_yetzirah": ["mystical"], "work_hekhalot_rabbati": ["mystical"], "work_shiur_qomah": ["mystical"],
    "work_sefer_harazim": ["mystical"], "work_sefer_habahir": ["mystical"], "work_zohar": ["mystical"],
    "work_emunot_vedeot": ["systematic_dialogue", "disputation"], "work_kuzari": ["systematic_dialogue", "disputation"],
    "work_moreh_nevukhim": ["systematic_dialogue"], "work_mekor_hayyim": ["systematic_dialogue"],
    "work_chovot_halevavot": ["devotion", "ethics"], "work_sefer_hasidim": ["devotion", "ethics"],
    "work_philo_allegorical": ["dialogue", "ethics"], "work_memar_marqah": ["dialogue", "ethics"],
    "work_theology_of_aristotle": ["translation"], "work_galen_de_usu_partium": ["translation"],
    "work_kitab_alanwar": ["disputation"], "work_toldot_yeshu": ["disputation"],
    # 2026-11-24: books that fell to a random pick.
    "work_or_zarua": ["law"], "work_arbaah_turim": ["law"], "work_sefer_mitzvot_gadol": ["law"],
    "work_sefer_hachinukh": ["law", "ethics"], "work_teezaza_sanbat": ["minhag"], "work_defter": ["minhag"],
    "work_agron_david_al_fasi": ["grammar"], "work_cochin_copper_plates": ["chronicle"],
    # 2026-11-25: the new historical Great Works, once written, spark their kind.
    "work_lekach_tov": ["midrash"], "work_machzor_vitry": ["siddur", "minhag"],
    "work_eshkol_hakofer": ["scriptural_law", "disputation"], "work_siponto_zeraim": ["yerushalmi"],
    "work_sefer_haqabbalah": ["tradition_history", "chronicle"], "work_sefer_haberit": ["dialogue", "disputation"],
    "work_ibn_tibbon_moreh": ["translation", "systematic_dialogue"], "work_sefer_hamanhig": ["minhag"],
    "work_radak_shorashim": ["grammar"], "work_responsa_maharam": ["responsa", "law"],
    "work_maalot_hamiddot": ["ethics"], "work_responsa_rashba": ["responsa", "law"],
    "work_milhamot_hashem": ["systematic_dialogue"], "work_etz_hayyim_karaite": ["systematic_dialogue", "disputation"],
    # 2026-12-18 catalog audit.
    "work_kitab_almuhtawi": ["systematic_dialogue"], "work_kitab_alkafi": ["minhag"], "work_tulida": ["tradition_history"],
    "work_jubilees": ["minhag", "chronicle"], "work_sefer_hayashar_jeshua": ["scriptural_law"],
    "work_kitab_altabbakh": ["disputation"], "work_enoch": ["mystical"], "work_machberet_menahem": ["grammar"],
    "work_sheiltot": ["law"], "work_gezerot_tatnu": ["chronicle"], "work_piyyutei_kallir": ["poetry"],
    "work_sefer_harokeach": ["law", "devotion"], "work_piskei_harosh": ["law"], "work_shaarei_orah": ["mystical"],
    "work_vikuach_haramban": ["disputation"], "work_or_adonai": ["systematic_dialogue", "disputation"],
    "work_sefer_haikkarim": ["systematic_dialogue"], "work_gan_eden": ["scriptural_law"],
    "work_massaot_binyamin": ["chronicle"], "work_sefer_hakhmoni": ["mystical"], "work_shaarei_teshuvah": ["devotion", "ethics"],
}
PREFERRED = {k: v for k, v in PREFERRED.items() if k in WORKS}


def sources_of(form: str) -> list[str]:
    return [w for w, fs in PREFERRED.items() if form in fs]


# Each Great Work path's character, without naming the historical book.
# The deeds counted over a life (kehillah_deed_<deed>_count).
DEEDS = ("sermon", "ruling", "letter", "debate")

NICHE_HINT = {
    "work_emunot_vedeot": "Belief defended by reason",
    "work_chovot_halevavot": "The inner duties of the heart",
    "work_kuzari": "A king's dialogue on faith",
    "work_seder_rav_amram": "A prayer order for distant communities",
    "work_iggeret_rav_sherira": "A letter tracing the chain of sages",
    "work_rabbenu_hananel": "A concise gloss from the Maghreb",
    "work_mekor_hayyim": "A treatise on the source of being",
    "work_kitab_alanwar": "A survey of sects and their law",
    "work_yefet_commentary": "Scripture read word for word",
    "work_rashi_torah": "Plain sense for every reader",
    "work_rashi_talmud": "A line-by-line Talmud gloss",
    "work_hilkhot_harif": "The Talmud distilled to its law",
    "work_mishneh_torah": "The whole law in one code",
    "work_moreh_nevukhim": "Reason and revelation reconciled",
    "work_sefer_habahir": "Early teaching on the divine emanations",
    "work_sefer_hasidim": "Counsel for the pious of the Rhine",
    "work_tosafot": "Dialectic additions to a classic gloss",
    "work_zohar": "A mystical reading of the Torah",
    "work_sefer_yosippon": "A Hebrew history of the Second Temple",
    "work_toldot_yeshu": "A polemical counter-history",
    "work_diwan_dunash": "Hebrew verse in Arabic metre",
    "work_diwan_samuel_hanagid": "A statesman's poems of war and wine",
    "work_diwan_ibn_gabirol": "Poems of the soul's longing",
    "work_agron_david_al_fasi": "A dictionary of Scripture's Hebrew",
    "work_salmon_ben_jeroham_commentary": "A literalist reading of the Prophets",
    "work_levi_ben_yefet_mitzvot": "The commandments, from Scripture alone",
    "work_teezaza_sanbat": "The Sabbath laws of a distant community",
    "work_cochin_copper_plates": "The record of a royal charter",
    "work_ibn_ezra_torah": "Plain sense by grammar and reason",
    "work_sefer_mitzvot_gadol": "The commandments, numbered and taught",
    "work_or_zarua": "Rulings gathered from the northern academies",
    "work_ramban_torah": "Plain sense with hidden depths",
    "work_sefer_hamivhar": "A late literalist commentary",
    "work_sefer_hachinukh": "The commandments for the young",
    "work_arbaah_turim": "The law arranged in four rows",
    "work_maggid_mishneh": "A defence of the great code",
    # 2026-11-25 niches.
    "work_lekach_tov": "Midrash for the Greek-speaking communities",
    "work_machzor_vitry": "The prayers of the year with a master's rulings",
    "work_eshkol_hakofer": "All of the law and all of knowledge, in rhyme",
    "work_siponto_zeraim": "The order of Seeds through the western Talmud",
    "work_sefer_haqabbalah": "The unbroken chain, told against the sectarians",
    "work_sefer_haberit": "A believer answers a heretic",
    "work_ibn_tibbon_moreh": "A philosophy carried into the holy tongue",
    "work_sefer_hamanhig": "The customs of many lands, compared",
    "work_radak_shorashim": "Every root of Scripture's Hebrew, in Hebrew",
    "work_responsa_maharam": "Answers that become the law of a land",
    "work_maalot_hamiddot": "A ladder of the virtues",
    "work_responsa_rashba": "Answers for a whole sea of communities",
    "work_milhamot_hashem": "Reason followed past the master",
    "work_etz_hayyim_karaite": "Scripture's answer to the philosophers",
    # 2026-12-18 catalog audit.
    "work_kitab_almuhtawi": "Faith proved by reason alone",
    "work_kitab_alkafi": "The law of the mountain, set in order",
    "work_tulida": "The chain of the high priests",
    "work_radak_neviim": "The Prophets by grammar and plain sense",
    "work_sefer_hayashar_jeshua": "The forbidden degrees, argued anew",
    "work_kitab_altabbakh": "The mountain and the scroll defended",
    "work_machberet_menahem": "The roots of Scripture, in Hebrew",
    "work_sefer_haarukh": "Every hard word of the Talmud",
    "work_gezerot_tatnu": "The martyrs of the Rhine remembered",
    "work_sefer_harokeach": "The law and piety of the Rhine",
    "work_piskei_harosh": "The north's learning brought to rulings",
    "work_shaarei_orah": "The names of God, gate by gate",
    "work_vikuach_haramban": "A disputation before a king",
    "work_or_adonai": "The philosophers' proofs taken apart",
    "work_sefer_haikkarim": "The faith reduced to three roots",
    "work_gan_eden": "The whole law from Scripture, decided",
    "work_tafsir_saadia": "The Torah in the language of the day",
    "work_massaot_binyamin": "The communities of the world, counted",
    "work_sefer_hakhmoni": "Creation read through stars and body",
    "work_shaarei_teshuvah": "The road back from sin",
}
def _author_slugs() -> dict[str, str]:
    import re
    text = (ROOT / "common/scripted_effects/kehillah_library_authors_effects.txt").read_text(encoding="utf-8-sig")
    return dict(re.findall(r"name = kehillah_lib_author_(\w+) value = character:(\w+)", text))


# 2026-11-24 (Daniel: "make it possible and more likely for historical AI
# authors like Rashi and the Rif to write their own historical works"): niche
# -> the character who wrote it historically, where the mod has him.
_SLUGS = _author_slugs()
HIST_AUTHOR = {}
for _k in landmarks.FORMS:
    _w = WORKS[_k]
    _ref = _w.get("historical_author") or _SLUGS.get(_w.get("composer_char") or "")
    if _ref:
        HIST_AUTHOR[_k] = str(_ref)

# Readable labels for the landmark conditions in kehillah_writing_landmarks.py.
RITE_LABEL = {
    landmarks.RABBANITE: "Rabbanite rite",
    landmarks.KARAITE: "Karaite rite",
    landmarks.HAYMANOT: "Haymanot rite",
    landmarks.SAMARITAN: "Samaritan rite",
}
MAX_CONDITIONS = 8


# The ten historical ambitions (common/scripted_triggers/kehillah_sefer_
# ambition_triggers.txt), spelled out as their general path. Each line marked
# True also accepts the historical author's shorter path (SHORTCUT), so that
# author sees every line ticked when he qualifies. Keep in step with the
# triggers; the landmark itself is still decided by them.
def xp(track: str, n: int) -> str:
    return f"has_trait_xp = {{ trait = kehillah_rabbi_trait track = {track} value >= {n} }}"


def mastered_any(*works: str) -> str:
    return "OR = { " + " ".join(landmarks.mastered(w) for w in works) + " }"


def name(work: str) -> str:
    return f"$kehillah_lib_name_{work}$"


RABBI = ("has_trait = kehillah_rabbi_trait", "Be a Rabbi", False)
SHORTCUT = {
    "work_rashi_torah": f"AND = {{ character:9000201 ?= this {xp('parshanut', 30)} }}",
    "work_rashi_talmud": "AND = { character:9000201 ?= this kehillah_lib_bavli_mastered_count_value >= 2 }",
    "work_hilkhot_harif": "AND = { character:9001101 ?= this kehillah_lib_bavli_mastered_count_value >= 3 }",
    "work_tosafot": "AND = { character:9001123 ?= this kehillah_lib_bavli_mastered_count_value >= 3 }",
    "work_mishneh_torah": "character:maimonides_1 ?= this",
    "work_moreh_nevukhim": "character:maimonides_1 ?= this",
}
NAMED = {
    "work_rashi_torah": [
        ("learning >= 14", "Learning 14", True),
        (xp("parshanut", 65), "Parshanut experience 65", False),
        (landmarks.mastered("work_targum_onkelos"), f"Master {name('work_targum_onkelos')}", True),
        (mastered_any("work_genesis_rabbah", "work_mekhilta"),
         f"Master {name('work_genesis_rabbah')} or {name('work_mekhilta')}", True),
        # 2026-11-25: these two lines were shown but never checked; the
        # ambition trigger now requires them too (Rashi himself excepted).
        ("kehillah_writing_parshanut_mastered_value >= 6", "Master 6 Parshanut works", True),
        ("kehillah_lib_tanakh_rounds_value >= 2", "Read the Tanakh twice through", True),
        (landmarks.mastered("work_tanakh_torah"), f"Master {name('work_tanakh_torah')}", False),
    ],
    "work_rashi_talmud": [
        ("learning >= 15", "Learning 15", True),
        (xp("talmudics", 60), "Talmudics experience 60", True),
        # 2026-12-27 (Daniel: he should have to work toward it): a player's Rashi masters the
        # four orders like anyone else; an AI one keeps the short road ("ai").
        ("kehillah_lib_bavli_mastered_count_value >= 4", "Master 4 Bavli orders", "ai"),
    ],
    "work_hilkhot_harif": [
        ("learning >= 16", "Learning 16", True),
        (xp("talmudics", 70), "Talmudics experience 70", True),
        ("kehillah_has_mastered_shas_trigger = yes", "Master the whole Bavli", True),
        (landmarks.mastered("work_halakhot_gedolot"), f"Master {name('work_halakhot_gedolot')}", True),
    ],
    "work_tosafot": [
        (landmarks.mastered("work_rashi_talmud"), f"Master {name('work_rashi_talmud')}", False),
        ("learning >= 16", "Learning 16", True),
        (xp("talmudics", 70), "Talmudics experience 70", True),
        ("kehillah_lib_bavli_mastered_count_value >= 4", "Master 4 Bavli orders", True),
    ],
    # 2026-11-25 audit: Kuzari, Bahir and Sefer Hasidim were the easiest
    # ambitions; each gained a Learning floor and a line of its own.
    "work_kuzari": [
        ("learning >= 16", "Learning 16", False),
        (landmarks.mastered("work_emunot_vedeot"), f"Master {name('work_emunot_vedeot')}", False),
        (f"{xp('hashkafa', 50)} OR = {{ has_trait = lifestyle_poet {xp('hashkafa', 75)} }}",
         "Machshavah experience 50 as a poet, or 75", False),
        ("knows_language = language_arabic", "Knows Arabic", False),
        ("kehillah_deed_debate_ok_value >= 3", "Take a side in 3 machlokot", False),
    ],
    "work_mishneh_torah": [
        ("kehillah_has_mastered_shas_trigger = yes", "Master the whole Bavli", False),
        ("learning >= 18", "Learning 18", True),
        (xp("talmudics", 80), "Talmudics experience 80", True),
        (landmarks.mastered("work_mishnah"), f"Master {name('work_mishnah')}", True),
        # 2026-12-27 (Daniel: the Rambam should not be able to write the code on the first day).
        ("kehillah_lib_yerushalmi_mastered_count_value >= 2", "Master 2 Yerushalmi orders", "ai"),
    ],
    "work_moreh_nevukhim": [
        (landmarks.mastered("work_emunot_vedeot"), f"Master {name('work_emunot_vedeot')}", False),
        ("learning >= 18", "Learning 18", True),
        (xp("hashkafa", 80), "Machshavah experience 80", True),
    ],
    "work_sefer_habahir": [
        ("learning >= 16", "Learning 16", False),
        (xp("hashkafa", 50), "Machshavah experience 50", False),
        (landmarks.mastered("work_sefer_yetzirah"), f"Master {name('work_sefer_yetzirah')}", False),
        (landmarks.mastered("work_hekhalot_rabbati"), f"Master {name('work_hekhalot_rabbati')}", False),
    ],
    "work_sefer_hasidim": [
        ("learning >= 15", "Learning 15", False),
        (xp("hashkafa", 50), "Machshavah experience 50", False),
        ("kehillah_deed_sermon_ok_value >= 5", "Preach 5 sermons", False),
        (landmarks.mastered("work_chovot_halevavot"), f"Master {name('work_chovot_halevavot')}", False),
        ("OR = { culture = culture:ashkenazi rite ?= { rite_has_doctrine = doctrine_monogamy } }",
         "Be Ashkenazi, or of a monogamous rite", False),
    ],
    "work_zohar": [
        ("learning >= 16", "Learning 16", False),
        (xp("hashkafa", 80), "Machshavah experience 80", False),
        (landmarks.mastered("work_sefer_habahir"), f"Master {name('work_sefer_habahir')}", False),
        (landmarks.mastered("work_sefer_yetzirah"), f"Master {name('work_sefer_yetzirah')}", False),
    ],
}
# Ambitions that also require knowing a tenet: folded into the thesis line,
# which then needs both.
KNOWS = {"work_moreh_nevukhim": "tenet_kehillah_hokhmah", "work_sefer_habahir": "tenet_esotericism"}


def condition_label(cond: str) -> str:
    if cond in landmarks.LABELS:
        return landmarks.LABELS[cond]
    if cond in RITE_LABEL:
        return RITE_LABEL[cond]
    if cond.startswith("learning >= "):
        return f"Learning {cond.split()[-1]}"
    if cond == "knows_language = language_arabic":
        return "Knows Arabic"
    if cond.startswith("kehillah_lib_bavli_mastered_count_value >= "):
        n = cond.split()[-1]
        return f"Master {n} Bavli orders"
    if cond.startswith("is_target_in_variable_list"):
        work = cond.split("flag:")[1].split()[0]
        return f"Master $kehillah_lib_name_{work}$"
    raise ValueError(cond)


def niche_conditions(key: str) -> list[tuple[str, str]]:
    """(trigger, label) pairs shown for one landmark niche."""
    work = WORKS[key]
    out = []
    if work.get("named"):
        for cond, label, shortcut in NAMED[key]:
            if shortcut == "ai":
                cond = f"OR = {{ AND = {{ is_ai = yes {SHORTCUT[key]} }} {cond} }}"
            elif shortcut:
                cond = f"OR = {{ {SHORTCUT[key]} {cond} }}"
            out.append((cond, label))
    else:
        for cond in landmarks.EXTRA[key]:
            if cond not in RITE_LABEL:  # shown niches already match the viewer's rite
                out.append((cond, condition_label(cond)))
    thesis = work.get("writing_thesis_tenet")
    if thesis:
        cond = f"kehillah_writing_believes_thesis_trigger = {{ TENET = {thesis} }}"
        if key in KNOWS:
            cond += f" kehillah_sefer_author_knows_tenet_trigger = {{ TENET = {KNOWS[key]} }}"
        out.append((cond, f"Hold ${thesis}_name$"))
    elif key in KNOWS:
        out.append((f"kehillah_sefer_author_knows_tenet_trigger = {{ TENET = {KNOWS[key]} }}", f"Hold ${KNOWS[key]}_name$"))
    assert len(out) <= MAX_CONDITIONS, key
    return out


def niche_home(key: str) -> str:
    """The lines that say where its author lived. No study meets them, so a writer who does not is
    never shown the work (2026-12-21: an Ashkenazi was offered a Greek midrash)."""
    return " ".join(cond for cond, label in niche_conditions(key) if " or live in " in label or label.startswith("Be Ashkenazi"))


def niche_rite(key: str) -> str | None:
    if WORKS[key].get("named"):
        return landmarks.RABBANITE  # every historical ambition is Rabbanite
    for cond in landmarks.EXTRA[key]:
        if cond in RITE_LABEL:
            return cond
    return None


HEADER = "# Generated by scripts/kehillah_writing_sparks.py. Do not edit by hand."


FORM_DISC = {f: d[0] for f, d in FORMS.items()}
HIST_NICHE = {k: N.history_niche(k, "law" if k == "work_maggid_mishneh" else f, WORKS[k]) for k, f in landmarks.FORMS.items()}
HIST_TENET = {k: N.history_tenet(f, WORKS[k]) for k, f in landmarks.FORMS.items() if f in N.THESES}
GLOSSABLE = N.glossable(WORKS)
AUTHORED = [k for k in sorted(WORKS) if k.startswith("work_authored_")]
ORDERS = ("zeraim", "moed", "nashim", "nezikin", "kodashim", "tahorot")
YERUSHALMI = ("zeraim", "moed", "nashim", "nezikin")
COMMENTS = ("torah", "midrash", "talmud", "yerushalmi")
KINDS = [f for f in FORMS if f not in COMMENTS]
WAY_OF_KIND = {"law": "pesak", "responsa": "pesak", "minhag": "pesak", "scriptural_law": "pesak", "siddur": "devotion", "ethics": "devotion",
               "devotion": "devotion", "poetry": "devotion", "disputation": "tradition", "chronicle": "tradition",
               "tradition_history": "tradition", "mystical": "mysticism", "systematic_dialogue": "philosophy",
               "dialogue": "philosophy", "translation": "philosophy", "grammar": "pshat"}
IN = ("niche", "form", "genre", "disc", "work", "track", "way", "tenet", "topic_1", "topic_2", "about", "subject", "hist")
KEEP = ("niche", "form", "genre", "work", "track", "way", "tenet", "topic_1", "topic_2", "hist")
WHAT = ("about", "subject")  # kept as KEEP is; an idea from before 2026-12-24 has neither yet
SAID = WHAT + ("tenet",)  # what the text that names an idea reads, after its niche
ROWS = (1, 2, 3)
PROGRESS = ("have", "need", "count", "raised")


def year(key):
    return WORKS[key]["year"]


def fills(niche):
    return [k for k, n in HIST_NICHE.items() if n == niche]


def candidates(niche):
    """Historical works this niche could become, earliest first."""
    return sorted(fills(niche), key=year)


def loc_in(key, value):
    return f"set_local_variable = {{ name = kehillah_in_{key} value = {value} }}"


def loc_out(key, value):
    return f"set_local_variable = {{ name = kehillah_out_{key} value = {value} }}"


def is_in(key, value):
    return f"local_var:kehillah_in_{key} ?= flag:{value}"


def when(cond, *lines):
    return f"if = {{ limit = {{ {cond} }} {' '.join(lines)} }}"


def one_of(conds):
    conds = list(conds)
    return conds[0] if len(conds) == 1 else "OR = { " + " ".join(conds) + " }"


def row(n, label, cond):
    return [loc_out(f"l{n}", f"flag:{label}"), loc_out(f"r{n}", 0), when(cond, loc_out(f"r{n}", 1))]


def chain(branches):
    """[(limit, lines)] -> if / else_if blocks."""
    out = []
    for i, (cond, lines) in enumerate(branches):
        out += [f"\t{'if' if i == 0 else 'else_if'} = {{", f"\t\tlimit = {{ {cond} }}"]
        out += [f"\t\t{line}" for line in lines] + ["\t}"]
    return out


def read(work):
    return f"is_target_in_variable_list = {{ name = kehillah_mastered_works target = flag:{work} }}"


# ---------------------------------------------------------------- triggers
def triggers() -> str:
    out = [HEADER]
    for form in FORMS:
        out.append(f"kehillah_spark_can_hold_{form}_trigger = {{ {BASE_GATE[form]} }}")
    out.append("kehillah_has_any_spark_trigger = { OR = { " + " ".join(f"has_variable = kehillah_spark_{s}_niche" for s in SLOTS) + " } }")
    out.append("kehillah_has_ready_spark_trigger = { OR = { " + " ".join(f"var:kehillah_spark_{s}_left ?= 0" for s in SLOTS) + " } }")
    out.append("# Ready, but for books of its kind he has not read (kehillah_choose_inspired_sefer_effect).")
    reads = " ".join(f"var:kehillah_spark_$S$_form ?= flag:{f}" for f in KINDS if f in N.READ_NEED)
    for s in SLOTS:
        out.append(f"kehillah_spark_patron_would_finish_{s}_trigger = {{ has_variable = kehillah_spark_{s}_niche OR = {{ var:kehillah_spark_{s}_left ?= 0 "
                   f"AND = {{ var:kehillah_spark_{s}_left ?= 1 var:kehillah_spark_{s}_r1 ?= 0 OR = {{ {reads.replace('$S$', s)} }} }} }} }}")
    out.append("kehillah_spark_patron_would_finish_any_trigger = { OR = { " + " ".join(f"kehillah_spark_patron_would_finish_{s}_trigger = yes" for s in SLOTS) + " } }")
    out.append("# A historical work still unwritten, open to the reader's rite, tongue and country.")
    for key in HIST_NICHE:
        gates = " ".join(g for g in (niche_rite(key), niche_home(key)) if g)
        out.append(f"kehillah_spark_niche_shown_{key}_trigger = {{ NOT = {{ has_global_variable = kehillah_wk_{key}_written }}{' ' + gates if gates else ''} }}")
    out.append("# Historical authors (Rashi, the Rif, the Ri, Maimonides, ...).")
    for key, ref in HIST_AUTHOR.items():
        out.append(f"kehillah_spark_is_author_of_{key}_trigger = {{ character:{ref} ?= this }}")
    out.append("kehillah_spark_is_historical_author_trigger = { OR = { " +
               " ".join(f"kehillah_spark_is_author_of_{k}_trigger = yes" for k in HIST_AUTHOR) + " } }")
    out.append("# Command of a topic for a book of law: Pesak at the second depth on an order that treats it,")
    out.append("# or, where no order does, a case of that kind judged lately.")
    for t, orders in TOPIC_ORDERS.items():
        conds = [f"kehillah_reading_work_bavli_{o}_pesak_depth >= 2" for o in orders]
        conds += [f"kehillah_reading_work_yerushalmi_{o}_pesak_depth >= 2" for o in orders if o in YERUSHALMI]
        if not orders:
            conds = [f"is_target_in_variable_list = {{ name = kehillah_din_recent_topics target = flag:{t} }}"]
        out.append(f"kehillah_spark_topic_ok_{t}_trigger = {{ {one_of(conds)} }}")
    out.append("# Scope: an author naming his book. It can be called by its subject, and no book is yet.")
    out += ["kehillah_title_from_subject_trigger = {", "\thas_variable = kehillah_title_about", f"\t{one_of(f'var:kehillah_title_about = flag:{a}' for a in subjects.TITLED)}",
            "\tsave_temporary_scope_as = kehillah_subject_author", "\tNOT = {", "\t\tany_in_global_list = {", "\t\t\tvariable = kehillah_books", "\t\t\tvar:kehillah_bk_style ?= 5",
            "\t\t\t# The naming event reads every line of its rules: a town is never to be compared with a faith.",
            "\t\t\ttrigger_if = {", "\t\t\t\tlimit = { var:kehillah_bk_about ?= scope:kehillah_subject_author.var:kehillah_title_about }",
            "\t\t\t\tvar:kehillah_bk_subject ?= scope:kehillah_subject_author.var:kehillah_title_subject", "\t\t\t}", "\t\t\ttrigger_else = { always = no }",
            "\t\t}", "\t}", "}"]
    out.append("# Scope: a book of rulings, called by its author and the topic it rules on.")
    out.append("kehillah_book_about_topic_trigger = { " + one_of(f"var:kehillah_bk_about ?= flag:{a}" for a in subjects.ABOUT if a not in subjects.TITLED) + " }")
    out.append("")
    out.append("# 2026-11-24 Ledger news (events/kehillah_ledger_news_events.txt): may this")
    out.append("# reader ban the newly written var:kehillah_ledger_news_work?")
    out.append("kehillah_ledger_news_can_cherem_trigger = { OR = { " + " ".join(
        f"AND = {{ var:kehillah_ledger_news_work ?= flag:{k} kehillah_review_can_cherem_{k}_trigger = yes }}"
        for k in sorted(WORKS)) + " } }")
    out.append("")
    out.append("# The book being studied, by discipline (the study scheme's agents).")
    for disc in DISCS:
        ws = [k for k in sorted(WORKS) if WORKS[k].get("genre") == disc]
        out.append(f"kehillah_spark_studying_{disc}_trigger = {{ OR = {{ " +
                   " ".join(f"var:kehillah_study_current_work ?= flag:{w}" for w in ws) + " } }")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- values
def values() -> str:
    out = [HEADER, "# Lifetime deeds, which some historical works ask for (landmarks.deeds)."]
    for deed in DEEDS:
        out.append(f"kehillah_deed_{deed}_count_value = {{ value = 0 if = {{ limit = {{ has_variable = kehillah_deed_{deed}_count }} "
                   f"value = var:kehillah_deed_{deed}_count }} }}")
        # AI scholars count as having done enough.
        out.append(f"kehillah_deed_{deed}_ok_value = {{ value = kehillah_deed_{deed}_count_value "
                   f"if = {{ limit = {{ is_ai = yes }} value = 1000 }} }}")
    out.append("kehillah_spark_held_count_value = { value = 0 " + " ".join(
        when(f"has_variable = kehillah_spark_{s}_niche", "add = 1") for s in SLOTS) + " }")
    out.append("# The picture of an inspiration that no catalogued book gave: loose leaves (see kehillah_sefer_portrait_values.txt).")
    out += [f"kehillah_sefer_portrait_{source} = 36" for source in ("deed_letter", "petahiah_travel_notes", "none", "talmud_whole")]
    out.append("# What each historical work asks of its author, line by line.")
    for key in HIST_NICHE:
        conds = niche_conditions(key)
        for n in range(1, MAX_CONDITIONS + 1):
            if n <= len(conds):
                out.append(f"kehillah_spark_nc_{key}_{n} = {{ value = 0 if = {{ limit = {{ {conds[n - 1][0]} }} value = 1 }} }}")
            else:
                out.append(f"kehillah_spark_nc_{key}_{n} = {{ value = -1 }}")
        out.append(f"kehillah_spark_nc_{key}_left_value = {{ value = {len(conds)} " +
                   " ".join(f"subtract = kehillah_spark_nc_{key}_{n}" for n in range(1, len(conds) + 1)) + " }")
    out.append("# Books of a kind the writer has read, the kinds that go with it included.")
    for form in N.READ_NEED:
        kin = N.KIN.get(form, (form,))
        srcs = [w for w in PREFERRED if set(PREFERRED[w]) & set(kin)]
        out.append(f"kehillah_spark_reads_{form}_value = {{ value = 0 " + " ".join(
            [when(read(w), "add = 1") for w in srcs] +
            [when(f"has_variable = kehillah_custom_read_{f}", f"add = var:kehillah_custom_read_{f}") for f in kin]) + " }")
    out.append("kehillah_spark_pesak_orders_value = { value = 0 " + " ".join(
        when(one_of([f"kehillah_reading_work_bavli_{o}_pesak_depth >= 2"]
                    + ([f"kehillah_reading_work_yerushalmi_{o}_pesak_depth >= 2"] if o in YERUSHALMI else [])), "add = 1") for o in ORDERS) + " }")
    out.append("kehillah_spark_pesak_best_value = { value = 0 " + " ".join(
        [f"min = kehillah_reading_work_bavli_{o}_pesak_depth" for o in ORDERS] +
        [f"min = kehillah_reading_work_yerushalmi_{o}_pesak_depth" for o in YERUSHALMI]) + " }")
    out.append("# The depth a commentary asks of its author: the fourth on the Torah, one below the deepest elsewhere.")
    for niche, (w, m) in N.TRACKS.items():
        body = "value = 4" if w == N.TORAH else f"value = kehillah_reading_{w}_max_depth subtract = 1 min = 2 max = 4"
        out.append(f"kehillah_spark_need_{niche} = {{ {body} }}")
    out.append("# Steps of depth across the six orders of the Bavli: how many he has made, and how many there are to make.")
    for r in ("iyyun", "pesak"):
        out.append(f"kehillah_steps_{r}_value = {{ value = 0 " + " ".join(f"add = kehillah_reading_work_bavli_{o}_{r}_depth" for o in ORDERS) + " }")
    out.append("kehillah_steps_top_value = { value = 0 " + " ".join(f"add = kehillah_reading_work_bavli_{o}_max_depth" for o in ORDERS) + " }")
    out.append("kehillah_spark_iyyun_orders_value = { value = 0 " + " ".join(
        when(f"kehillah_reading_work_bavli_{o}_iyyun_depth >= {N.STEPS['talmud_whole'][3]}", "add = 1") for o in ORDERS) + " }")
    out.append("kehillah_spark_iyyun_best_value = { value = 0 " + " ".join(f"min = kehillah_reading_work_bavli_{o}_iyyun_depth" for o in ORDERS) + " }")
    out.append("# How many lasting books there are of a kind.")
    for niche in N.NICHES:
        out.append(f"kehillah_niche_taken_{niche} = {{ value = 0 " + " ".join(
            [when(f"has_global_variable = kehillah_niche_n_{niche}", f"add = global_var:kehillah_niche_n_{niche}")] +
            [when(f"has_global_variable = kehillah_wk_{k}_written", "add = 1") for k in fills(niche)]) + " }")
    out.append("# The depth of the deepest book of a kind that the author's own rite esteems.")
    for niche in N.COMPETES:
        if niche in N.TRACKS:
            w, m = N.TRACKS[niche]
            var, hist = f"kehillah_established_{w}_{m}", []
        else:
            var, hist = f"kehillah_established_{niche}", fills(niche)
        out.append(f"kehillah_niche_rival_{niche} = {{ value = 0 " + " ".join(
            [f"if = {{ limit = {{ rite ?= {{ has_variable = {var} }} }} value = rite.var:{var} }}"] +
            [when(f"has_global_variable = kehillah_wk_{k}_written kehillah_lib_standing_{k} >= 7", f"min = {N.history_depth(k, niche)}") for k in hist]) + " }")
    # Ledger news: this reader's stance toward the newly written work.
    out.append("kehillah_ledger_news_stance_value = { value = 0 " + " ".join(
        f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ var:kehillah_ledger_news_work ?= flag:{k} }} add = kehillah_review_stance_{k}_value }}"
        for i, k in enumerate(sorted(WORKS))) + " }")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- effects
def could_lines(niche):
    """The earliest historical work the niche could still become, and what it asks beyond the rows. A work of
    thought could be one that argued for the same tenet."""
    same = lambda key: is_in("tenet", HIST_TENET[key]) + " " if key in HIST_TENET else ""
    return [f"{'if' if i == 0 else 'else_if'} = {{ limit = {{ {same(key)}kehillah_spark_niche_shown_{key}_trigger = yes }} "
            f"{loc_out('could', f'flag:{key}')} {loc_out('could_left', f'kehillah_spark_nc_{key}_left_value')} }}"
            for i, key in enumerate(candidates(niche))]


def count_row(label, value, need):
    """The first row, when its text carries its progress ("2 of 3")."""
    return [loc_out("l1", f"flag:{label}"), loc_out("r1", 0), loc_out("count", 1), loc_out("need", need),
            loc_out("have", f"{{ value = {value} max = {need} }}"), when(f"{value} >= {need}", loc_out("r1", 1))]


def once_line(niche):
    if niche in N.ONCE_A_TENET:
        return when(f"is_target_in_variable_list = {{ name = kehillah_argued_{niche} target = local_var:kehillah_in_tenet_is }}", loc_out("open", 0), loc_out("shut", "flag:mine"))
    return when(f"has_variable = kehillah_wrote_{niche}", loc_out("open", 0), loc_out("shut", "flag:mine"))


def compete_lines(niche, value, base, top):
    """The first row of a kind whose readers want the deepest book: as deep as the kind asks, and
    deeper than the books his rite esteems and than his own, as far as the text goes."""
    rival, wrote = f"kehillah_niche_rival_{niche}", f"kehillah_wrote_{niche}"
    out = [loc_out("depth", value), loc_out("open", 1), loc_out("need", base), loc_out("r1", 0),
           when(f"{rival} >= {base}", loc_out("need", f"{{ value = {rival} add = 1 max = {top} }}"), loc_out("raised", 1)),
           when(f"has_variable = {wrote} var:{wrote} >= local_var:kehillah_out_need", loc_out("need", f"{{ value = var:{wrote} add = 1 max = {top} }}"), loc_out("raised", 0),
                when(f"var:{wrote} >= {top}", loc_out("open", 0), loc_out("shut", "flag:mine")))]
    out += [when(f"{top} < {base}", loc_out("open", 0), loc_out("shut", "flag:rite")),
            when(f"{value} >= local_var:kehillah_out_need", loc_out("r1", 1))]
    return out


def niche_lines(niche):
    form, detail = N.NICHES[niche]
    if niche in N.TRACKS:
        w, m = detail
        out = compete_lines(niche, f"kehillah_reading_{w}_{m}_depth", f"kehillah_spark_need_{niche}", f"kehillah_reading_{w}_max_depth")
        out += [when(f"local_var:kehillah_out_need = {d}", loc_out("l1", f"flag:depth_{w}_{m}_{d}")) for d in (2, 3, 4, 5)]
    elif niche in N.STEPS:
        reading, base = N.STEPS[niche][:2]
        out = compete_lines(niche, f"kehillah_steps_{reading}_value", base, "kehillah_steps_top_value")
        out += [loc_out("l1", f"flag:steps_{reading}"), loc_out("count", 1), loc_out("have", f"kehillah_steps_{reading}_value"),
                when("local_var:kehillah_out_have > local_var:kehillah_out_need", loc_out("have", "local_var:kehillah_out_need"))]
    else:
        out = [loc_out("open", 1)]
        if niche == "law_mitzvot":
            out += [loc_out("depth", "kehillah_spark_pesak_best_value")] + count_row("orders", "kehillah_spark_pesak_orders_value", 2)
            out += row(2, f"depth_{N.TORAH}_pshat_3", f"kehillah_reading_{N.TORAH}_pshat_depth >= 3")
        elif form == "law":
            out.append(loc_out("depth", "kehillah_spark_pesak_best_value"))
        elif form == "responsa":
            out += [loc_out("depth", "kehillah_spark_pesak_best_value")] + count_row("letters", "kehillah_deed_letter_ok_value", 3)
        else:
            reads = f"kehillah_spark_reads_{form}_value"
            out += [loc_out("depth", reads)] + count_row(f"read_{form}", reads, N.READ_NEED[form])
            if form in N.THESES:
                # The line is there from the start and holds: it shows what the book argues for, and that he must go on holding it.
                out += [loc_out("l2", "local_var:kehillah_in_tenet"), loc_out("r2", 0), when("kehillah_writing_believes_thesis_trigger = { TENET = local_var:kehillah_in_tenet_is }", loc_out("r2", 1))]
            if form == "systematic_dialogue":
                out += row(3, f"depth_{N.TORAH}_remez_3", f"OR = {{ kehillah_reading_{N.TORAH}_remez_depth >= 3 kehillah_reading_work_tanakh_neviim_remez_depth >= 3 }}")
            if form == "scriptural_law":
                out += row(2, f"depth_{N.TORAH}_pshat_3", f"kehillah_reading_{N.TORAH}_pshat_depth >= 3")
        if niche not in N.REPEATS:
            out.append(once_line(niche))
    return out + could_lines(niche)


def gloss_lines():
    out = [loc_out("open", 1), when("is_target_in_variable_list = { name = kehillah_glossed_by_me target = local_var:kehillah_in_work }",
                                    loc_out("open", 0), loc_out("shut", "flag:mine"))]
    out += row(1, "glossed", "is_target_in_variable_list = { name = kehillah_mastered_works target = local_var:kehillah_in_work }")
    out += ["kehillah_spark_track_depth_effect = yes"]
    out += [when(f"local_var:kehillah_in_gloss_size ?= {d}", loc_out("l2", f"flag:gloss_{d}"), loc_out("r2", 0),
                 when(f"local_var:kehillah_out_depth >= {d}", loc_out("r2", 1))) for d in (1, 2, 3)]
    for key, on in N.GLOSSED_BY.items():
        out.append(when(is_in("work", on) + f" kehillah_spark_niche_shown_{key}_trigger = yes", loc_out("could", f"flag:{key}"),
                        loc_out("could_left", f"kehillah_spark_nc_{key}_left_value")))
    return out


def topic_rows():
    """Rows 2 and 3 of a book of law or responsa: the two topics it will cover."""
    out = []
    for n, r in ((1, 2), (2, 3)):
        out += [f"\t\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ {is_in(f'topic_{n}', t)} }} "
                f"{' '.join(row(r, f'topic_{t}', f'kehillah_spark_topic_ok_{t}_trigger = yes'))} }}" for i, t in enumerate(TOPIC_ORDERS)]
    return out


def effects() -> str:
    out = [HEADER, "", "# ---- Taking a measure (scope: a writer; everything on local variables) ----",
           "kehillah_spark_in_reset_effect = {"]
    out += [f"\t{loc_in(k, '0' if k == 'way' else 'flag:none')}" for k in IN] + [f"\t{loc_in('gloss_size', 0)}", "}"]
    out += ["# A track's depth, for a gloss.", "kehillah_spark_track_depth_effect = {"]
    out += chain([(is_in("track", n), [loc_out("depth", f"kehillah_reading_{w}_{m}_depth")]) for n, (w, m) in N.TRACKS.items()]
                 + [(is_in("track", N.WHOLE_TRACK), [loc_out("depth", "kehillah_spark_iyyun_best_value")])]) + ["}"]
    out += ["# What the niche in the kehillah_in_* locals asks of him, and what it could become. _open is 0 where",
            "# he cannot write one: _shut says why (mine: he has written his; rite: his rite does not hold",
            "# the text dear enough to go so deep).",
            "kehillah_spark_measure_effect = {"]
    for n in ROWS:
        out += [f"\t{loc_out(f'r{n}', -1)}", f"\t{loc_out(f'l{n}', 'flag:none')}"]
    out += [f"\t{loc_out(k, v)}" for k, v in (("depth", 0), ("open", 0), ("shut", "flag:none"), ("could", "flag:none"), ("could_left", 0), ("left", 0),
                                              *((k, 0) for k in PROGRESS))]
    out += chain([(is_in("niche", n), niche_lines(n)) for n in N.NICHES] + [(is_in("niche", "super"), gloss_lines())])
    out += ["\tif = {", f"\t\tlimit = {{ OR = {{ {is_in('form', 'law')} {is_in('form', 'responsa')} }} NOR = {{ {is_in('niche', 'super')} {is_in('niche', 'law_code')} {is_in('niche', 'law_mitzvot')} }} }}"] + topic_rows() + ["\t}"]
    out += [f"\t{when(f'local_var:kehillah_out_r{n} = 0', 'change_local_variable = { name = kehillah_out_left add = 1 }')}" for n in ROWS]
    out += ["\t# A historical author's own work asks only what that work asks; Petahiah's notes, nothing.",
            "\tif = {", f"\t\tlimit = {{ NOT = {{ {is_in('hist', 'none')} }} }}", f"\t\t{loc_out('open', 1)}",
            f"\t\t{loc_out('could', 'flag:none')}", f"\t\t{loc_out('could_left', 0)}", f"\t\t{loc_out('shut', 'flag:none')}"] + [f"\t\t{loc_out(f'r{n}', -1)}" for n in ROWS]
    for key in HIST_NICHE:
        if key in HIST_AUTHOR:
            out.append(f"\t\t{when(is_in('hist', key) + f' NOT = {{ has_global_variable = kehillah_wk_{key}_written }}', loc_out('could', f'flag:{key}'), loc_out('could_left', f'kehillah_spark_nc_{key}_left_value'))}")
    out += [f"\t\t{loc_out('left', 'local_var:kehillah_out_could_left')}", "\t}", "}", ""]

    rowvars = tuple(f"{c}{n}" for n in ROWS for c in "rl")
    out += ["# ---- A slot's life ----", "kehillah_spark_clear_slot_effect = {"]
    out += [f"\tremove_variable = kehillah_spark_$S$_{k}" for k in KEEP + WHAT + ("tenet_is",) + rowvars + ("could", "could_left", "left", "depth", "told", "gloss_size") + PROGRESS] + ["}"]
    out += ["# Copies the last measure into slot $S$.", "kehillah_spark_keep_measure_effect = {"]
    out += [f"\tset_variable = {{ name = kehillah_spark_$S$_{k} value = local_var:kehillah_out_{k} }}" for k in rowvars + ("could", "could_left", "left", "depth") + PROGRESS] + ["}"]
    out += ["# Measures slot $S$ again, and tells a player when it is one line short, then ready.",
            "kehillah_spark_refresh_slot_effect = {", "\tif = {", "\t\tlimit = { has_variable = kehillah_spark_$S$_niche }",
            "\t\tkehillah_spark_in_reset_effect = yes", "\t\tkehillah_thesis_from_save_effect = { V = kehillah_spark_$S$ }"]
    out += [f"\t\t{loc_in(k, f'var:kehillah_spark_$S$_{k}')}" for k in KEEP]
    out += ["\t\t" + when("has_variable = kehillah_spark_$S$_tenet_is", loc_in("tenet_is", "var:kehillah_spark_$S$_tenet_is"))]
    out += ["\t\tif = { limit = { has_variable = kehillah_spark_$S$_about } " + " ".join(loc_in(k, f"var:kehillah_spark_$S$_{k}") for k in WHAT) + " }",
            "\t\t# An idea from before 2026-12-24 finds its subject now.",
            "\t\telse = {", f"\t\t\tif = {{ limit = {{ {is_in('hist', 'none')} }} kehillah_subject_choose_effect = yes }}",
            *(f"\t\t\tset_variable = {{ name = kehillah_spark_$S$_{k} value = local_var:kehillah_in_{k} }}" for k in WHAT), "\t\t}"]
    out += [f"\t\t{when('has_variable = kehillah_spark_$S$_gloss_size', loc_in('gloss_size', 'var:kehillah_spark_$S$_gloss_size'))}",
            "\t\tkehillah_spark_measure_effect = yes", "\t\tkehillah_spark_keep_measure_effect = { S = $S$ }",
            "\t\tif = {", "\t\t\tlimit = { is_ai = no NOT = { var:kehillah_writing_slot ?= flag:$S$ } }",
            "\t\t\tif = {", "\t\t\t\tlimit = { var:kehillah_spark_$S$_left = 0 NOT = { var:kehillah_spark_$S$_told ?= 2 } }",
            "\t\t\t\tset_variable = { name = kehillah_spark_$S$_told value = 2 }",
            "\t\t\t\tkehillah_spark_toast_effect = { S = $S$ KIND = ready }", "\t\t\t}",
            "\t\t\telse_if = {", "\t\t\t\tlimit = { var:kehillah_spark_$S$_left = 1 NOT = { has_variable = kehillah_spark_$S$_told } }",
            "\t\t\t\tset_variable = { name = kehillah_spark_$S$_told value = 1 }",
            "\t\t\t\tkehillah_spark_toast_effect = { S = $S$ KIND = near }", "\t\t\t}",
            "\t\t\t# He could have written it, and a book his rite now esteems goes as deep.",
            "\t\t\telse_if = {", "\t\t\t\tlimit = { var:kehillah_spark_$S$_told ?= 2 var:kehillah_spark_$S$_r1 = 0 var:kehillah_spark_$S$_raised = 1 }",
            "\t\t\t\tset_variable = { name = kehillah_spark_$S$_told value = 1 }",
            "\t\t\t\tkehillah_spark_toast_effect = { S = $S$ KIND = passed }", "\t\t\t}", "\t\t}", "\t}", "}"]
    out += ["kehillah_spark_toast_effect = {",
            "\tset_variable = { name = kehillah_spark_toast_niche value = var:kehillah_spark_$S$_niche }",
            *(f"\tset_variable = {{ name = kehillah_spark_toast_{k} value = var:kehillah_spark_$S$_{k} }}" for k in SAID),
            "\tsend_interface_toast = { type = msg_kehillah_spark_toast title = kehillah_spark_$KIND$_toast_t desc = kehillah_spark_$KIND$_toast left_icon = this }", "}"]
    out += ["# All six places: for the Learning window, and after anything that may have moved a line.",
            "kehillah_spark_ripen_all_effect = {",
            "\tif = {", "\t\tlimit = { is_ai = no kehillah_spark_is_historical_author_trigger = yes }",
            *(f"\t\tkehillah_spark_own_idea_upgrade_effect = {{ S = {s} }}" for s in SLOTS), "\t}"] + [f"\tkehillah_spark_refresh_slot_effect = {{ S = {s} }}" for s in SLOTS] + ["}"]
    out += ["# Scope: the character the Learning window shows.", "kehillah_spark_list_slots_effect = {", "\tclear_variable_list = kehillah_spark_slots"] + \
           [line for d in DISCS for line in [f"\tclear_variable_list = kehillah_spark_slots_{d}"] + [
               f"\tadd_to_variable_list = {{ name = kehillah_spark_slots_{d} target = flag:{d}_{n} }}" for n in (1, 2)]] + ["}", ""]

    out += ["# ---- Receiving one ----",
            "# The kehillah_in_* locals describe it. Kept when its niche is open to him, his language and",
            "# rite allow the form, he does not hold it already and the discipline has a free place.",
            "kehillah_spark_receive_effect = {", f"\t{loc_in('disc', 'flag:none')}"]
    out += chain([(is_in("form", f), [loc_in("genre", f"flag:{FORMS[f][1]}"),
                                      when(f"kehillah_spark_can_hold_{f}_trigger = yes", loc_in("disc", f"flag:{FORM_DISC[f]}"))]) for f in FORMS])
    same = " ".join(f"AND = {{ has_variable = kehillah_spark_{s}_niche var:kehillah_spark_{s}_niche = local_var:kehillah_in_niche "
                    f"var:kehillah_spark_{s}_tenet = local_var:kehillah_in_tenet "
                    f"OR = {{ NOT = {{ {is_in('niche', 'super')} }} kehillah_same_work_trigger = {{ A = var:kehillah_spark_{s}_work B = local_var:kehillah_in_work }} }} }}" for s in SLOTS)
    out += ["\tif = {", "\t\tlimit = {", "\t\t\tis_adult = yes", "\t\t\tkehillah_sefer_can_write_trigger = yes",
            f"\t\t\tNOT = {{ {is_in('disc', 'none')} }}", f"\t\t\tNOT = {{ {is_in('niche', 'none')} }}", f"\t\t\tNOR = {{ {same} }}", "\t\t}",
            "\t\t# What it would be about. With nothing left to write of, no idea comes.",
            f"\t\tif = {{ limit = {{ {is_in('hist', 'none')} }} kehillah_subject_choose_effect = yes }}",
            "\t\tkehillah_spark_measure_effect = yes", "\t\tif = {", f"\t\t\tlimit = {{ local_var:kehillah_out_open = 1 NOT = {{ {is_in('disc', 'none')} }} }}"]
    for i, s in enumerate(SLOTS):
        out += [f"\t\t\t{'if' if i == 0 else 'else_if'} = {{ limit = {{ {is_in('disc', s[:-2])} NOT = {{ has_variable = kehillah_spark_{s}_niche }} }} "
                f"kehillah_spark_store_effect = {{ S = {s} }} }}"]
    out += ["\t\t\telse = { set_variable = { name = kehillah_spark_no_place value = local_var:kehillah_in_niche days = 5 } }"]
    out += ["\t\t}", "\t}", "}"]
    out += ["kehillah_spark_store_effect = {", "\tkehillah_spark_clear_slot_effect = { S = $S$ }"]
    out += [f"\tset_variable = {{ name = kehillah_spark_$S$_{k} value = local_var:kehillah_in_{k} }}" for k in KEEP + WHAT]
    out += ["\t" + when(f"NOT = {{ {is_in('tenet', 'none')} }}", "set_variable = { name = kehillah_spark_$S$_tenet_is value = local_var:kehillah_in_tenet_is }")]
    out += [f"\t{when(is_in('niche', 'super'), 'set_variable = { name = kehillah_spark_$S$_gloss_size value = local_var:kehillah_in_gloss_size }')}",
            "\tkehillah_spark_keep_measure_effect = { S = $S$ }",
            "\t# Read by the study completion message (kehillah_study_torah.0001).",
            "\tset_variable = { name = kehillah_spark_just_gained value = local_var:kehillah_in_niche days = 5 }",
            *(f"\tset_variable = {{ name = kehillah_spark_gained_{k} value = local_var:kehillah_in_{k} days = 5 }}" for k in SAID),
            "\tif = {", "\t\tlimit = { is_ai = no }", "\t\tset_variable = { name = kehillah_spark_$S$_told value = 1 }",
            "\t\tif = { limit = { var:kehillah_spark_$S$_left = 0 } set_variable = { name = kehillah_spark_$S$_told value = 2 } }",
            "\t\tkehillah_spark_toast_effect = { S = $S$ KIND = new }", "\t}", "}", ""]

    out += ["# The topics of a book of law: $N$ is 1 or 2, from the order each effect names. What he has",
            "# judged lately comes to mind first, then what no book of his rite treats. The first topic is the",
            "# book's subject: he does not write on it twice."]
    pools = {o: topics_of_orders([o]) for o in ORDERS}
    pools["any"] = list(TOPIC_ORDERS)
    for o, ts in pools.items():
        out += [f"kehillah_spark_pick_topic_{o}_effect = {{", "\trandom_list = {"]
        for t in ts:
            out.append(f"\t\t10 = {{ trigger = {{ NOR = {{ {is_in('topic_1', t)} {is_in('topic_2', t)} }} kehillah_subject_topic_free_$N$_trigger = {{ TOPIC = {t} }} }} "
                       f"modifier = {{ add = 15 kehillah_subject_topic_new_$N$_trigger = {{ TOPIC = {t} }} }} "
                       f"modifier = {{ add = 40 is_target_in_variable_list = {{ name = kehillah_din_recent_topics target = flag:{t} }} }} "
                       + (f"modifier = {{ add = 20 kehillah_spark_topic_ok_{t}_trigger = yes }} " if o == "any" else "")
                       + f"set_local_variable = {{ name = kehillah_in_topic_$N$ value = flag:{t} }} }}")
        out += ["\t\t1 = { }", "\t}", "}"]
    out += ["# The book of law's niche: the domain of its first topic; now and then, for one who rules from",
            "# three orders, a code of the whole law.", "kehillah_spark_law_niche_effect = {", f"\t{loc_in('form', 'flag:law')}", f"\t{loc_in('way', N.READING_ID['pesak'])}"]
    for d in DOMAINS:
        ts = [t[0] for t in TOPICS if t[2] == d]
        out.append("\t" + when(f"OR = {{ {' '.join(is_in('topic_1', t) for t in ts)} }}", loc_in("niche", f"flag:law_{d}")))
    out += [f"\tif = {{ limit = {{ kehillah_spark_pesak_orders_value >= {N.STEPS['law_code'][2]} }} random = {{ chance = 40 {loc_in('niche', 'flag:law_code')} }} }}",
            f"\tif = {{ limit = {{ NOT = {{ {is_in('niche', 'law_code')} }} kehillah_spark_pesak_orders_value >= 2 kehillah_reading_{N.TORAH}_pshat_depth >= 2 }} random = {{ chance = 25 {loc_in('niche', 'flag:law_mitzvot')} }} }}", "}",
            "# A step of Iyyun on an order of the Bavli, for one who knows three of them well: now and then his",
            "# mind turns to the whole.", "kehillah_spark_whole_talmud_effect = {", "\tif = {",
            f"\t\tlimit = {{ kehillah_spark_iyyun_orders_value >= {N.STEPS['talmud_whole'][2]} NOR = {{ " + " ".join(f"var:kehillah_spark_{s}_niche ?= flag:talmud_whole" for s in SLOTS) + " } }",
            f"\t\trandom = {{ chance = 40 {loc_in('niche', 'flag:talmud_whole')} {loc_in('work', 'flag:talmud_whole')} {loc_in('track', f'flag:{N.WHOLE_TRACK}')} }}", "\t}", "}", ""]

    out += ["# ---- Where they come from ----",
            "# Scope: the reader, after a step of depth on core text $W$ in reading $M$. Not a roll.",
            "kehillah_spark_from_step_effect = {", "\tkehillah_spark_in_reset_effect = yes",
            f"\t{loc_in('track', 'flag:t_$W$_$M$')}", f"\t{loc_in('work', 'flag:$W$')}", "\tkehillah_spark_step_effect = yes",
            "\tkehillah_spark_ripen_all_effect = yes", "}", "kehillah_spark_step_effect = {"]
    branches = [(is_in("track", n), [loc_in("niche", f"flag:{n}"), loc_in("form", f"flag:{N.track_form(w, m)}"), loc_in("way", N.READING_ID[m])]
                 + (["kehillah_spark_whole_talmud_effect = yes"] if m == "iyyun" and w.startswith("work_bavli_") else []))
                for n, (w, m) in N.TRACKS.items()]
    for w in N.CORE:
        if "pesak" in N.PROFILES[w]:
            o = "any" if w == "work_mishnah" else w.rsplit("_", 1)[1]
            branches.append((is_in("track", f"t_{w}_pesak"),
                             [loc_in("form", "flag:law")] + [f"kehillah_spark_pick_topic_{o}_effect = {{ N = {n} }}" for n in (1, 2)] +
                             ["kehillah_spark_law_niche_effect = yes", loc_in("track", "flag:none")]))
    out += chain(branches) + ["\tkehillah_spark_receive_effect = yes", "}"]

    out += thesis_effects()
    out += ["# One idea for a work of each kind. kehillah_in_work holds its source."]
    for form in KINDS:
        out += [f"kehillah_spark_idea_{form}_effect = {{", f"\t{loc_in('form', f'flag:{form}')}", f"\t{loc_in('niche', f'flag:{form}')}",
                f"\t{loc_in('way', N.READING_ID[WAY_OF_KIND[form]])}"]
        if form in N.THESES:
            out += [f"\tkehillah_thesis_pick_{form}_effect = yes"]
        if form in ("law", "responsa"):
            out += [f"\tkehillah_spark_pick_topic_any_effect = {{ N = {n} }}" for n in (1, 2)]
        if form == "law":
            out.append("\tkehillah_spark_law_niche_effect = yes")
        out += ["\tkehillah_spark_receive_effect = yes", "}"]

    out += ["# Scope: the reader, on finishing a book for the first time. A commentary suggests a gloss on",
            "# itself; a work of thought or law, another of its kind, or glosses if it is one that draws them.",
            "# Core texts give theirs by the step.",
            "kehillah_spark_from_study_effect = {", "\tkehillah_spark_in_reset_effect = yes", f"\t{loc_in('work', '$WORK$')}", "\tkehillah_spark_from_book_effect = yes",
            "\tkehillah_spark_ripen_all_effect = yes", "}", "kehillah_spark_from_book_effect = {"]
    branches = []
    for w in [*GLOSSABLE, *(k for k in PREFERRED if k not in GLOSSABLE and k not in N.CORE)]:
        offers = [f"\t10 = {{ trigger = {{ kehillah_spark_can_hold_{f}_trigger = yes }} kehillah_spark_idea_{f}_effect = yes }}" for f in kinds_of(w)]
        if w in GLOSSABLE:
            offers.append(f"\t10 = {{ kehillah_spark_gloss_{w}_effect = yes }}")
        if len(offers) == 1:
            branches.append((is_in("work", w), [f"kehillah_spark_gloss_{w}_effect = yes" if w in GLOSSABLE else f"kehillah_spark_idea_{kinds_of(w)[0]}_effect = yes"]))
        elif offers:
            branches.append((is_in("work", w), ["random_list = {"] + offers + ["\t1 = { }", "}"]))
    out += chain(branches) + ["\telse = { kehillah_spark_from_custom_book_effect = yes }", "}"]
    out += ["# A book written in play is read through its own fields: a commentary suggests a gloss, any",
            "# other a work of its kind; and it counts among the books of its kind he has read.",
            "kehillah_spark_from_custom_book_effect = {"]
    out += chain([(is_in("work", k), [f"kehillah_spark_read_custom_effect = {{ SLOT = {k} }}"]) for k in AUTHORED]) + ["}"]
    out += ["kehillah_spark_read_custom_effect = {", "\tif = {",
            "\t\tlimit = { has_global_variable = kehillah_wk_$SLOT$_track NOT = { global_var:kehillah_wk_$SLOT$_track ?= flag:none } NOT = { global_var:kehillah_wk_$SLOT$_niche ?= flag:super } }",
            f"\t\t{loc_in('track', 'global_var:kehillah_wk_$SLOT$_track')}", f"\t\t{loc_in('way', 'global_var:kehillah_wk_$SLOT$_reading')}",
            f"\t\t{loc_in('form', 'global_var:kehillah_wk_$SLOT$_form')}", f"\t\t{loc_in('gloss_size', 'global_var:kehillah_wk_$SLOT$_size')}",
            f"\t\t{loc_in('niche', 'flag:super')}", "\t\tkehillah_spark_receive_effect = yes", "\t}",
            "\telse_if = {", "\t\tlimit = { has_global_variable = kehillah_wk_$SLOT$_form }",
            f"\t\t{loc_in('form', 'global_var:kehillah_wk_$SLOT$_form')}", "\t\tkehillah_spark_count_read_effect = yes", "\t\trandom_list = {", "\t\t\t10 = { kehillah_spark_idea_like_effect = yes }",
            "\t\t\t10 = {", "\t\t\t\ttrigger = { OR = { global_var:kehillah_wk_$SLOT$_niche ?= flag:law_code global_var:kehillah_wk_$SLOT$_niche ?= flag:law_mitzvot } }",
            "\t\t\t\tkehillah_spark_gloss_as_law_effect = yes", "\t\t\t}"]
    for f, m in N.GLOSSED_FORMS.items():
        out.append(f"\t\t\t10 = {{ trigger = {{ global_var:kehillah_wk_$SLOT$_form ?= flag:{f} }} kehillah_spark_gloss_as_thought_effect = {{ M = {m} WAY = {N.READING_ID[m]} FORM = {f} }} }}")
    out += ["\t\t}", "\t}", "}"]
    out += ["kehillah_spark_idea_like_effect = {"] + chain([(is_in("form", f), [f"kehillah_spark_idea_{f}_effect = yes"]) for f in KINDS]) + ["}"]
    out += ["kehillah_spark_count_read_effect = {"] + chain(
        [(is_in("form", f), [f"set_variable = {{ name = kehillah_custom_read_{f} value = {{ value = 1 {when(f'has_variable = kehillah_custom_read_{f}', f'add = var:kehillah_custom_read_{f}')} }} }}"])
         for f in KINDS]) + ["}"]
    law = N.LAW_TRACKS
    out += ["# Glosses on a book of law follow it by Iyyun, on the order he knows best; on a book of thought, by the",
            "# way it reads Scripture ($M$).", "kehillah_spark_gloss_as_law_effect = {", f"\t{loc_in('niche', 'flag:super')}", f"\t{loc_in('gloss_size', 3)}",
            f"\t{loc_in('track', f'flag:t_{law[0][0]}_iyyun')}", f"\t{loc_in('way', N.READING_ID['iyyun'])}", f"\t{loc_in('form', 'flag:law')}",
            f"\tset_local_variable = {{ name = kehillah_gloss_best value = kehillah_reading_{law[0][0]}_iyyun_depth }}"]
    out += ["\t" + when(f"kehillah_reading_{t}_{m}_depth > local_var:kehillah_gloss_best",
                        f"set_local_variable = {{ name = kehillah_gloss_best value = kehillah_reading_{t}_{m}_depth }}", loc_in("track", f"flag:t_{t}_{m}")) for t, m in law[1:]]
    out += ["\tkehillah_spark_receive_effect = yes", "}", "kehillah_spark_gloss_as_thought_effect = {", f"\t{loc_in('niche', 'flag:super')}", f"\t{loc_in('gloss_size', 3)}",
            f"\t{loc_in('track', f'flag:t_{N.TORAH}_$M$')}", f"\t{loc_in('way', '$WAY$')}", f"\t{loc_in('form', 'flag:$FORM$')}", "\tkehillah_spark_receive_effect = yes", "}"]
    for w, tracks in GLOSSABLE.items():
        if w in N.GLOSSED_LAW:
            out.append(f"kehillah_spark_gloss_{w}_effect = {{ kehillah_spark_gloss_as_law_effect = yes }}")
            continue
        if w in N.GLOSSED_THOUGHT:
            m = N.GLOSSED_THOUGHT[w]
            out.append(f"kehillah_spark_gloss_{w}_effect = {{ kehillah_spark_gloss_as_thought_effect = {{ M = {m} WAY = {N.READING_ID[m]} FORM = {kinds_of(w)[0]} }} }}")
            continue
        t0, m0 = tracks[0]
        form = N.track_form(t0, m0)
        out += [f"kehillah_spark_gloss_{w}_effect = {{", f"\t{loc_in('niche', 'flag:super')}", f"\t{loc_in('gloss_size', N.gloss_size(w))}",
                f"\t{loc_in('track', f'flag:t_{t0}_{m0}')}", f"\t{loc_in('way', N.READING_ID[m0])}", f"\t{loc_in('form', f'flag:{form}')}"]
        if len(tracks) > 1:  # the track he knows best among those it serves
            out.append(f"\tset_local_variable = {{ name = kehillah_gloss_best value = kehillah_reading_{t0}_{m0}_depth }}")
            out += ["\t" + when(f"kehillah_reading_{t}_{m}_depth > local_var:kehillah_gloss_best",
                                f"set_local_variable = {{ name = kehillah_gloss_best value = kehillah_reading_{t}_{m}_depth }}",
                                loc_in("track", f"flag:t_{t}_{m}"), loc_in("way", N.READING_ID[m])) for t, m in tracks[1:]]
        out += ["\tkehillah_spark_receive_effect = yes", "}"]

    out += ["", "# Scope: a writer. Lifetime deeds; an answer sent to another community may join a book of them."]
    for deed in DEEDS:
        out += [f"kehillah_spark_from_deed_{deed}_effect = {{",
                f"\tset_variable = {{ name = kehillah_deed_{deed}_count value = {{ value = kehillah_deed_{deed}_count_value add = 1 }} }}"]
        if deed == "letter":
            out += ["\tkehillah_spark_in_reset_effect = yes", f"\t{loc_in('work', 'flag:deed_letter')}", "\tkehillah_spark_idea_responsa_effect = yes"]
        out += ["\tkehillah_spark_ripen_all_effect = yes", "}"]

    out += ["", "# AI scholars, who rarely open the study window: once in a while the idea their learning would",
            "# have given them. The same rules decide whether they may keep it.", "kehillah_spark_ai_find_effect = {",
            "\tkehillah_spark_in_reset_effect = yes", "\trandom_list = {"]
    out += [f"\t\t10 = {{ trigger = {{ kehillah_reading_{w}_{m}_depth >= 2 }} {loc_in('track', f'flag:{n}')} {loc_in('work', f'flag:{w}')} kehillah_spark_step_effect = yes }}"
            for n, (w, m) in N.TRACKS.items()]
    out += [f"\t\t10 = {{ trigger = {{ kehillah_reading_{w}_pesak_depth >= 1 }} {loc_in('track', f'flag:t_{w}_pesak')} {loc_in('work', f'flag:{w}')} kehillah_spark_step_effect = yes }}"
            for w in N.CORE if "pesak" in N.PROFILES[w]]
    for f in KINDS:
        if f != "law":
            more = f"kehillah_spark_reads_{f}_value >= 1" if f in N.READ_NEED else "kehillah_deed_letter_count_value >= 1"
            out.append(f"\t\t10 = {{ trigger = {{ kehillah_spark_can_hold_{f}_trigger = yes {more} }} kehillah_spark_idea_{f}_effect = yes }}")
    out += ["\t\t1 = { }", "\t}", "}"]
    out += ["", "# ---- A historical author's own work ----",
            "# kehillah_spark_own_idea_in_<work>_effect describes the idea in the kehillah_in_* locals.",
            "# Scope: the author, a player. Gives him the idea for his own $WORK$ (work_rashi_talmud ...).",
            "kehillah_spark_receive_own_idea_effect = {", "\tkehillah_spark_own_idea_in_$WORK$_effect = yes", "\tkehillah_spark_receive_effect = yes", "}"]
    ai_author, upgrade = [], []
    for key in HIST_AUTHOR:
        niche = HIST_NICHE[key]
        form = landmarks.FORMS[key]
        disc = FORM_DISC[form]
        track, work, way = "none", "none", N.READING_ID[WAY_OF_KIND[form]] if form in WAY_OF_KIND else 0
        if niche in N.TRACKS:
            track, work, way = niche, N.TRACKS[niche][0], N.READING_ID[N.TRACKS[niche][1]]
        elif niche == "talmud_whole":
            track, work, way = N.WHOLE_TRACK, niche, N.READING_ID["iyyun"]
        elif niche == "super":
            work, track, way = N.GLOSSED_BY[key], "t_work_bavli_nezikin_iyyun", N.READING_ID["iyyun"]
        held = " ".join(f"var:kehillah_spark_{disc}_{n}_hist ?= flag:{key}" for n in (1, 2))
        out += [f"kehillah_spark_own_idea_in_{key}_effect = {{",
                "\tkehillah_spark_in_reset_effect = yes", f"\t{loc_in('hist', f'flag:{key}')}", f"\t{loc_in('niche', f'flag:{niche}')}",
                f"\t{loc_in('form', f'flag:{form}')}", f"\t{loc_in('genre', f'flag:{FORMS[form][1]}')}", f"\t{loc_in('work', f'flag:{work}')}",
                f"\t{loc_in('track', f'flag:{track}')}", f"\t{loc_in('way', way)}", f"\t{loc_in('gloss_size', 3)}"]
        if form in N.THESES:
            out += [f"\t{loc_in('tenet', f'flag:{HIST_TENET[key]}')}", f"\t{loc_in('tenet_is', f'tenet:{HIST_TENET[key]}')}"]
        out += ["}"]
        unwritten = f"kehillah_spark_is_author_of_{key}_trigger = yes NOT = {{ has_global_variable = kehillah_wk_{key}_written }}"
        ai_author += ["\tif = {",
                      f"\t\tlimit = {{ {unwritten} NOR = {{ {held} var:kehillah_writing_slot ?= flag:{disc}_1 }} }}",
                      f"\t\tkehillah_spark_own_idea_in_{key}_effect = yes",
                      "\t\tkehillah_spark_measure_effect = yes", f"\t\tkehillah_spark_store_effect = {{ S = {disc}_1 }}", "\t}"]
        argues = f" var:kehillah_spark_$S$_tenet ?= flag:{HIST_TENET[key]}" if form in N.THESES else ""
        same_text = f" var:kehillah_spark_$S$_work ?= flag:{work}" if niche == "super" else ""
        upgrade += [f"\tif = {{ limit = {{ var:kehillah_spark_$S$_niche ?= flag:{niche}{argues}{same_text} {unwritten} }} "
                    f"set_variable = {{ name = kehillah_spark_$S$_hist value = flag:{key} }} }}"]
    out += ["# Scope: an AI writer, yearly. A historical author holds his own work, in the first place of its",
            "# discipline, until what that work asks of him is done.", "kehillah_spark_ai_author_effect = {", *ai_author, "}",
            "# 2026-12-27 (Daniel: Rashi wrote a \"Leket Shlomo\", not Rashi on the Torah). Scope: a player who is a",
            "# historical author. An idea of the very kind his own book is becomes the idea for that book: it",
            "# waits until he has done what the book asks, and the book then bears its historical name.",
            "kehillah_spark_own_idea_upgrade_effect = {", "\tif = {",
            "\t\tlimit = { has_variable = kehillah_spark_$S$_niche var:kehillah_spark_$S$_hist ?= flag:none NOT = { var:kehillah_writing_slot ?= flag:$S$ } }",
            *("\t" + line for line in upgrade), "\t}"]
    out += ["}", "# Scope: the keeper of Petahiah's travel notes: a chronicle whose reading is done.",
            "kehillah_spark_petahiah_effect = {", "\tkehillah_spark_in_reset_effect = yes", f"\t{loc_in('hist', 'flag:petahiah')}", f"\t{loc_in('niche', 'flag:chronicle')}",
            f"\t{loc_in('form', 'flag:chronicle')}", f"\t{loc_in('way', N.READING_ID['tradition'])}", f"\t{loc_in('work', 'flag:petahiah_travel_notes')}",
            "\tkehillah_spark_receive_effect = yes", "}"]

    copied = ("form", "niche", "work", "track", "way", "tenet", "topic_1", "topic_2")
    out += ["", "# ---- Writing ----",
            "# Scope: the author. The project takes its shape from slot $S$ (kept until the book is done).",
            "kehillah_writing_take_slot_effect = {", "\tset_variable = { name = kehillah_writing_slot value = flag:$S$ }"]
    out += [f"\tset_variable = {{ name = kehillah_writing_{k} value = var:kehillah_spark_$S$_{k} }}" for k in copied]
    out += ["\tset_variable = { name = kehillah_book_genre value = var:kehillah_spark_$S$_genre }",
            "\tkehillah_writing_copy_measure_effect = { S = $S$ }"]
    out += ["\tremove_variable = kehillah_writing_tenet_is"]
    out += [f"\tif = {{ limit = {{ has_variable = kehillah_spark_$S$_{k} }} set_variable = {{ name = kehillah_writing_{k} value = var:kehillah_spark_$S$_{k} }} }}" for k in WHAT + ("tenet_is",)]
    out += [
            "\t# A commentary's text, or the commentary a gloss follows.", "\tremove_variable = kehillah_writing_comment_target",
            "\tif = { limit = { NOT = { var:kehillah_writing_track ?= flag:none } } set_variable = { name = kehillah_writing_comment_target value = var:kehillah_writing_work } }",
            "\t# Glosses on a book of thought help the study of thought, not of the Torah (study rework, D5).",
            "\tif = { limit = { var:kehillah_writing_niche ?= flag:super var:kehillah_book_genre ?= flag:hashkafa } set_variable = { name = kehillah_writing_track value = flag:none } }"]
    out += ["}", "kehillah_writing_copy_measure_effect = {", "\tkehillah_spark_refresh_slot_effect = { S = $S$ }",
            "\tset_variable = { name = kehillah_writing_depth value = var:kehillah_spark_$S$_depth }",
            "\tset_variable = { name = kehillah_writing_could value = var:kehillah_spark_$S$_could }", "}",
            "# Scope: the author finishing: how deep he has gone by now, and what the book could be.",
            "kehillah_writing_remeasure_effect = {"]
    out += [f"\tif = {{ limit = {{ var:kehillah_writing_slot ?= flag:{s} has_variable = kehillah_spark_{s}_niche }} kehillah_writing_copy_measure_effect = {{ S = {s} }} }}" for s in SLOTS]
    out += ["}", "# Scope: a scholar without a library, looking for a patron: the held idea a patron's money would",
            "# finish. Money buys him the books of its kind he has not read; it does not buy depth.",
            "kehillah_choose_inspired_sefer_effect = {", "\tkehillah_spark_ripen_all_effect = yes", "\trandom_list = {"]
    out += [f"\t\t10 = {{ trigger = {{ kehillah_spark_patron_would_finish_{s}_trigger = yes }} modifier = {{ add = 20 var:kehillah_spark_{s}_left ?= 0 }} "
            f"set_variable = {{ name = kehillah_inspired_sefer_slot value = flag:{s} }} set_variable = {{ name = kehillah_inspired_sefer_niche value = var:kehillah_spark_{s}_niche }} "
            f"set_variable = {{ name = kehillah_inspired_sefer_form value = var:kehillah_spark_{s}_form }} set_variable = {{ name = kehillah_inspired_sefer_genre value = var:kehillah_spark_{s}_genre }} }}" for s in SLOTS]
    out += ["\t\t1 = { trigger = { NOT = { kehillah_spark_patron_would_finish_any_trigger = yes } } }", "\t}", "}",
            "# Scope: the same scholar, his book paid for.", "kehillah_inspired_sefer_take_slot_effect = {"]
    out += [f"\tif = {{ limit = {{ var:kehillah_inspired_sefer_slot ?= flag:{s} var:kehillah_spark_{s}_niche ?= var:kehillah_inspired_sefer_niche }} kehillah_writing_take_slot_effect = {{ S = {s} }} }}" for s in SLOTS]
    out += ["}", "# Scope: the author, once the book is finished: the idea has become a book.",
            "kehillah_spark_consume_current_effect = {"]
    out += [f"\tif = {{ limit = {{ var:kehillah_writing_slot ?= flag:{s} }} kehillah_spark_clear_slot_effect = {{ S = {s} }} }}" for s in SLOTS]
    out += ["\tremove_variable = kehillah_writing_slot", "}",
            "# Scope: the author finishing a manuscript that could be a historical work. Whoever has done all",
            "# that work asks has written it; there is no roll.", "kehillah_spark_claim_effect = {"]
    out += chain([(f"var:kehillah_writing_could ?= flag:{key} kehillah_spark_niche_shown_{key}_trigger = yes " + " ".join(c for c, _ in niche_conditions(key)),
                   [f"set_variable = {{ name = kehillah_book_named_work value = flag:{key} }}", "set_variable = { name = kehillah_writing_landmark value = yes }"])
                  for key in HIST_NICHE]) + ["}"]
    def written(n):
        """What the author of a new book of kind n has done, and who hears of it."""
        if n in N.ONCE_A_TENET:
            return [when("has_variable = kehillah_writing_tenet_is", f"add_to_variable_list = {{ name = kehillah_argued_{n} target = var:kehillah_writing_tenet_is }}")]
        lines = [] if n in N.REPEATS else [f"set_variable = {{ name = kehillah_wrote_{n} value = kehillah_writing_depth_value }}"]
        return lines + ([f"kehillah_niche_rival_news_effect = {{ NICHE = {n} }}"] if n in N.COMPETES else [])
    out += ["# Scope: the author of a book that is not a historical work (those count by being written): one more",
            "# book of its kind.", "kehillah_niche_count_effect = {"]
    out += chain([(f"var:kehillah_writing_niche ?= flag:{n}", [
        f"set_global_variable = {{ name = kehillah_niche_n_{n} value = {{ value = 1 {when(f'has_global_variable = kehillah_niche_n_{n}', f'add = global_var:kehillah_niche_n_{n}')} }} }}",
        *written(n)]) for n in N.NICHES])
    out += ["\telse_if = {", "\t\tlimit = { var:kehillah_writing_niche ?= flag:super }",
            "\t\tadd_to_variable_list = { name = kehillah_glossed_by_me target = var:kehillah_writing_work }", "\t}", "}",
            "# A new book of a kind that competes: a player of the author's rite who holds an idea for one hears who",
            "# wrote it and where it stands. If their rite comes to esteem it, his own must go deeper.", "kehillah_niche_rival_news_effect = {",
            "\tsave_scope_as = kehillah_niche_author", "\tevery_player = {", "\t\tlimit = {", "\t\t\tNOT = { this = scope:kehillah_niche_author }",
            "\t\t\trite ?= scope:kehillah_niche_author.rite",
            "\t\t\tOR = { " + " ".join(f"var:kehillah_spark_{s}_niche ?= flag:$NICHE$" for s in SLOTS) + " }", "\t\t}",
            "\t\tset_variable = { name = kehillah_niche_rival value = flag:$NICHE$ days = 90 }",
            "\t\ttrigger_event = { id = kehillah_spark.0004 days = 3 }", "\t}", "}",
            "# Scope: the author of a historical work, just written.", "kehillah_niche_named_effect = {"]
    out += chain([(f"var:kehillah_writing_niche ?= flag:{n}", written(n)) for n in N.NICHES if fills(n) and written(n)]) + ["}",
            "# Rite scope, yearly (kehillah_depth_dispatch_accepted_guide_effect): the book in $SLOT$, which the rite",
            "# esteems, sets the mark for the kinds measured in steps.", "kehillah_niche_established_reset_effect = {"]
    out += [f"\tset_variable = {{ name = kehillah_established_{n} value = 0 }}" for n in N.STEPS] + ["}", "kehillah_niche_establish_effect = {"]
    out += [f"\tif = {{ limit = {{ global_var:kehillah_wk_$SLOT$_niche ?= flag:{n} global_var:kehillah_wk_$SLOT$_depth > var:kehillah_established_{n} }} "
            f"set_variable = {{ name = kehillah_established_{n} value = global_var:kehillah_wk_$SLOT$_depth }} }}" for n in N.STEPS] + ["}"]

    out += subject_effects()
    out += ["", "# ---- Titles ----",
            "# Scope: the author, with var:kehillah_title_form. Sets var:kehillah_title_pattern and",
            "# var:kehillah_title_phrase to titles no book of this game was ever offered; a title with the",
            "# author's own name is always the first offer.", "kehillah_title_offers_effect = {",
            "\tremove_variable = kehillah_title_pattern", "\tremove_variable = kehillah_title_phrase"]

    def pick(var, ids, t):
        return [f"{t}random_list = {{"] + [
            f"{t}\t10 = {{ trigger = {{ NOT = {{ is_target_in_global_variable_list = {{ name = kehillah_titles_used target = flag:{p} }} }} }} "
            f"set_variable = {{ name = {var} value = flag:{p} }} }}" for p in ids] + [f"{t}\t1 = {{ }}", f"{t}}}"]
    out += pick("kehillah_title_pattern", N.PATTERNS, "\t")
    out += chain([(one_of(f"var:kehillah_title_form ?= flag:{f}" for f in FORMS if N.POOL_OF_FORM[f] == pool),
                   pick("kehillah_title_phrase", phrases, "")) for pool, phrases in N.PHRASES.items()])
    out += [f"\tif = {{ limit = {{ has_variable = kehillah_title_{v} }} add_to_global_variable_list = {{ name = kehillah_titles_used target = var:kehillah_title_{v} }} }}" for v in ("pattern", "phrase")]
    out += ["}", "# Scope: the author. Gives his latest book its title: STYLE 1 by its author, 2 a pattern, 3 a",
            "# phrase, 4 glosses on the book it follows.", "kehillah_title_give_effect = {"]
    out += chain([(f"var:kehillah_sefer_my_latest_work ?= flag:{k}", [f"kehillah_title_give_slot_effect = {{ SLOT = {k} STYLE = $STYLE$ }}", "kehillah_book_name_effect = yes"]) for k in AUTHORED]) + ["}"]
    out += ["kehillah_title_give_slot_effect = {", "\tset_global_variable = { name = kehillah_wk_$SLOT$_style value = $STYLE$ }",
            "\tif = { limit = { global_var:kehillah_wk_$SLOT$_style ?= 2 has_variable = kehillah_title_pattern } set_global_variable = { name = kehillah_wk_$SLOT$_tk value = var:kehillah_title_pattern } }",
            "\telse_if = { limit = { global_var:kehillah_wk_$SLOT$_style ?= 3 has_variable = kehillah_title_phrase } set_global_variable = { name = kehillah_wk_$SLOT$_tk value = var:kehillah_title_phrase } }",
            "\telse_if = { limit = { NOR = { global_var:kehillah_wk_$SLOT$_style ?= 4 global_var:kehillah_wk_$SLOT$_style ?= 5 } } set_global_variable = { name = kehillah_wk_$SLOT$_style value = 1 } }", "}"]

    out += ["", "# ---- Saves from before 2026-12-21 ----",
            "# An old Spark becomes an inspiration of its kind; one for a commentary comes back by study.", "kehillah_spark_migrate_effect = {"]
    for d in DISCS:
        out += ["\tif = {", f"\t\tlimit = {{ has_variable = kehillah_spark_{d}_form }}", "\t\tkehillah_spark_in_reset_effect = yes"]
        out += ["\t" + line for line in chain([(f"var:kehillah_spark_{d}_form ?= flag:{f}", [f"kehillah_spark_idea_{f}_effect = yes"]) for f in KINDS if FORM_DISC[f] == d])]
        out += [f"\t\tremove_variable = kehillah_spark_{d}_{k}" for k in ("form", "tier", "work", "base", "apt", "ready_told", "pioneer_reading")]
        out += [f"\t\tclear_variable_list = kehillah_spark_{d}_paths", "\t}"]
    out += ["}"]
    return "\n".join(out) + "\n"


def thesis_effects():
    """Which tenet an idea of thought argues for: one he or his rite holds and has not argued for in this form."""
    out = ["", "# ---- What a work of thought argues for ----",
           "# Scope: the writer an idea comes to. Any tenet he holds himself or his rite holds as its own, but one he",
           "# has argued for in this form already, or has such an idea for. With none left, no idea comes. Leaves",
           "# local_var:kehillah_in_tenet, a flag, and _tenet_is, the tenet."]
    for form, likely in N.THESES.items():
        argued = f"is_target_in_variable_list = {{ name = kehillah_argued_{form} target = scope:kehillah_tenet_tried }}"
        out += [f"kehillah_thesis_consider_{form}_effect = {{", "\tsave_temporary_scope_as = kehillah_tenet_tried", "\tif = {", "\t\tlimit = {",
                "\t\t\tkehillah_tenet_has_flag_trigger = yes", "\t\t\tNOT = { is_in_list = kehillah_theses }", "\t\t\tscope:kehillah_thesis_author = {", "\t\t\t\tNOR = {",
                *([f"\t\t\t\t\t{argued}"] if form in N.ONCE_A_TENET else []),
                *(f"\t\t\t\t\tAND = {{ var:kehillah_spark_{s}_niche ?= flag:{form} var:kehillah_spark_{s}_tenet_is ?= scope:kehillah_tenet_tried }}"
                  for s in SLOTS if s.startswith(FORM_DISC[form])),
                "\t\t\t\t}", "\t\t\t}", "\t\t}", "\t\tadd_to_temporary_list = kehillah_theses", "\t}", "}",
                f"kehillah_thesis_pick_{form}_effect = {{", "\tsave_temporary_scope_as = kehillah_thesis_author",
                f"\tevery_personal_tenet = {{ kehillah_thesis_consider_{form}_effect = yes }}",
                f"\trite ?= {{ every_rite_tenet = {{ status = core kehillah_thesis_consider_{form}_effect = yes }} }}",
                f"\t{loc_in('tenet', 'flag:none')}", "\trandom_in_list = {", "\t\tlist = kehillah_theses", "\t\tweight = {", "\t\t\tbase = 10",
                f"\t\t\tmodifier = {{ add = 20 {one_of(f'this = tenet:{t}' for t in likely)} }}", "\t\t}",
                "\t\tsave_temporary_scope_as = kehillah_tenet_asked", "\t\tkehillah_tenet_flag_effect = yes",
                f"\t\t{loc_in('tenet', 'local_var:kehillah_tenet_flag')}", f"\t\t{loc_in('tenet_is', 'scope:kehillah_tenet_asked')}", "\t}",
                "\t# A list lives on after the effect that made it.", "\tevery_in_list = { list = kehillah_theses remove_from_list = kehillah_theses }",
                f"\t{when(is_in('tenet', 'none'), loc_in('niche', 'flag:none'))}", "}"]
    out += ["# An idea or a draft from before 2026-12-25 has only the flag, and its kind was the form and the tenet",
            "# together. $V$: what its variables are called.", "kehillah_thesis_from_save_effect = {", "\tif = {",
            "\t\tlimit = { has_variable = $V$_tenet NOT = { var:$V$_tenet = flag:none } NOT = { has_variable = $V$_tenet_is } }",
            "\t\tset_local_variable = { name = kehillah_tenet_flag value = var:$V$_tenet }", "\t\tkehillah_tenet_of_flag_effect = yes",
            "\t\tset_variable = { name = $V$_tenet_is value = scope:kehillah_tenet_asked }",
            "\t\tset_variable = { name = $V$_niche value = var:$V$_form }", "\t}", "}", ""]
    return out


def kinds_of(work):
    return [f for f in PREFERRED.get(work, []) if f not in COMMENTS]


def subject_effects():
    """What an idea or a book is about (scripts/kehillah_book_subjects.py)."""
    A = subjects.ABOUT
    give = lambda a, what: f"{loc_in('about', f'flag:{a}')} {loc_in('subject', what)}"
    out = ["", "# ---- What a book is about ----",
           "# Scope: the writer an idea comes to, its form and niche in the locals. A form that needs a subject",
           "# finds one he has not written on; where there is none, the idea is dropped (kehillah_in_disc).",
           "kehillah_subject_choose_effect = {", "\tsave_temporary_scope_as = kehillah_subject_author"]
    topic = lambda a: [f"if = {{ limit = {{ {is_in('topic_1', 'none')} }} {loc_in('disc', 'flag:none')} }}", f"else = {{ {loc_in('about', f'flag:{a}')} kehillah_subject_take_topic_effect = yes }}"]
    whole = " ".join(is_in("niche", n) for n in ("law_code", "law_mitzvot"))
    out += chain([(is_in("form", f), [f"kehillah_subject_pick_{f}_effect = yes"]) for f in subjects.FOUND] +
                 [(is_in("form", "responsa"), topic("responsa_topic")), (f"{is_in('form', 'law')} NOR = {{ {whole} }}", topic("law_topic"))]) + ["}"]
    out += ["kehillah_subject_take_topic_effect = {"] + chain([(is_in("topic_1", t), [loc_in("subject", f"flag:on_{t}")]) for t in TOPIC_ORDERS]) + ["}"]
    for form, abouts in subjects.FOUND.items():
        out += [f"kehillah_subject_pick_{form}_effect = {{"]
        for a in abouts:
            out += [f"\tset_local_variable = {{ name = kehillah_got_{a} value = 0 }}", f"\tkehillah_subject_find_{a}_effect = yes"]
        out += ["\trandom_list = {"]
        out += [f"\t\t{A[a][4]} = {{ trigger = {{ local_var:kehillah_got_{a} >= 1 }} modifier = {{ add = {2 * A[a][4]} local_var:kehillah_got_{a} >= 2 }} "
                f"{give(a, f'local_var:kehillah_try_{a}')} }}" for a in abouts]
        out += [f"\t\t1 = {{ trigger = {{ {' '.join(f'local_var:kehillah_got_{a} = 0' for a in abouts)} }} {loc_in('disc', 'flag:none')} }}", "\t}", "}"]
    out += ["# A season of the year he has no hymns for.", "kehillah_subject_find_poetry_season_effect = {", "\trandom_list = {"]
    for s in subjects.SEASONS:
        done = f"kehillah_subject_treated_trigger = {{ ABOUT = poetry_season SUBJECT = flag:season_{s} }}"
        new = f"rite ?= {{ NOT = {{ {done} }} }}"
        out.append(f"\t\t10 = {{ trigger = {{ NOT = {{ {done} }} }} modifier = {{ add = 20 {new} }} set_local_variable = {{ name = kehillah_got_poetry_season value = 1 }} "
                   f"{when(new, 'set_local_variable = { name = kehillah_got_poetry_season value = 2 }')} set_local_variable = {{ name = kehillah_try_poetry_season value = flag:season_{s} }} }}")
    out += ["\t\t1 = { }", "\t}", "}"]
    out += ["# Scope: the author, his book just entered. He and his rite have a book on this now.", "kehillah_subject_note_effect = {"]
    note = "add_to_variable_list = {{ name = kehillah_treated_{0} target = {1} }}"
    out += ["\tsave_temporary_scope_as = kehillah_subject_author"]
    out += chain([(f"var:kehillah_writing_about ?= flag:{a}", [note.format(a, "var:kehillah_writing_subject"),
                   f"rite ?= {{ if = {{ limit = {{ NOT = {{ is_target_in_variable_list = {{ name = kehillah_treated_{a} target = scope:kehillah_subject_author.var:kehillah_writing_subject }} }} }} "
                   f"{note.format(a, 'scope:kehillah_subject_author.var:kehillah_writing_subject')} }} }}"]) for a in A]) + ["}"]
    out += ["# Scope: a rite; scope:kehillah_bk has been forgotten.", "kehillah_subject_forget_effect = {"]
    out += chain([(f"scope:kehillah_bk.var:kehillah_bk_about ?= flag:{a}", [f"kehillah_subject_forget_one_effect = {{ ABOUT = {a} }}"]) for a in A]) + ["}"]
    out += ["# Scope: a book named for its subject (kehillah_book_name_effect).", "kehillah_book_name_from_subject_effect = {"]
    out += chain([(f"var:kehillah_bk_about ?= flag:{a}", [f"set_title_name = KEHILLAH_BOOK_TITLE_5_{a}"]) for a in subjects.TITLED]) + ["}"]
    return out


# ---------------------------------------------------------------- events
def events() -> str:
    out = ["\ufeff" + HEADER, "namespace = kehillah_spark", "",
           "# The writing screen (Write a Sefer, a card's Write button, the top-bar suggestion): one option",
           "# for each inspiration whose lines are all met.",
           "kehillah_spark.0001 = {", "\ttype = character_event", "\ttitle = kehillah_spark.0001.t", "\tdesc = kehillah_spark.0001.desc",
           "\ttheme = learning", "\tleft_portrait = { character = root animation = thinking }", "\timmediate = {",
           "\t\t# Never clear a draft a running or pending book depends on.",
           "\t\tif = { limit = { NOT = { kehillah_writing_busy_trigger = yes } } kehillah_writing_clear_draft_effect = yes }",
           "\t\tkehillah_spark_ripen_all_effect = yes", "\t}"]
    for s in SLOTS:
        out += ["\toption = {", f"\t\tname = kehillah_spark.0001.{s}",
                f"\t\ttrigger = {{ var:kehillah_spark_{s}_left ?= 0 NOT = {{ kehillah_writing_busy_trigger = yes }} }}",
                f"\t\tif = {{ limit = {{ var:kehillah_spark_{s}_could_left ?= 0 NOT = {{ var:kehillah_spark_{s}_could ?= flag:none }} }} custom_tooltip = kehillah_spark.0001.{s}.could }}",
                "\t\tcustom_tooltip = kehillah_spark.0001.tt",
                f"\t\tkehillah_writing_choose_project_effect = {{ S = {s} }}", "\t\ttrigger_event = { id = kehillah_writing.0010 days = 1 }",
                "\t\tai_chance = {", "\t\t\tbase = 10", f"\t\t\tmodifier = {{ add = 90 NOT = {{ var:kehillah_spark_{s}_hist ?= flag:none }} }}", "\t\t}", "\t}"]
    out += ["\toption = {", "\t\tname = kehillah_spark.0001.later", "\t\tai_chance = { base = 0 }", "\t}", "}", "",
            "# Setting one aside, from a card's corner button.", "kehillah_spark.0003 = {", "\ttype = character_event", "\ttitle = kehillah_spark.0003.t",
            "\tdesc = kehillah_spark.0003.desc", "\ttheme = learning", "\tleft_portrait = { character = root animation = thinking }",
            "\ttrigger = { has_variable = kehillah_spark_discarding }", "\toption = {", "\t\tname = kehillah_spark.0003.a", "\t\tcustom_tooltip = kehillah_spark.0003.a.tt", "\t\thidden_effect = {"]
    out += [f"\t\t\tif = {{ limit = {{ var:kehillah_spark_discarding ?= flag:{s} }} kehillah_spark_clear_slot_effect = {{ S = {s} }} }}" for s in SLOTS]
    out += ["\t\t}", "\t}", "\toption = { name = kehillah_spark.0003.b }",
            "\tafter = { remove_variable = kehillah_spark_discarding remove_variable = kehillah_spark_discarding_niche remove_variable = kehillah_spark_discarding_about remove_variable = kehillah_spark_discarding_subject }", "}", "",
            "# A scholar of his rite has written a book the player holds an idea for (kehillah_niche_rival_news_effect).",
            "kehillah_spark.0004 = {", "\ttype = character_event", "\ttitle = kehillah_spark.0004.t", "\tdesc = {", "\t\tdesc = kehillah_spark.0004.desc",
            "\t\ttriggered_desc = { trigger = { exists = scope:kehillah_niche_library } desc = kehillah_spark.0004.where }", "\t\tdesc = kehillah_spark.0004.next", "\t}",
            "\ttheme = learning", "\tleft_portrait = { character = root animation = personality_rational }",
            "\tright_portrait = { character = scope:kehillah_niche_author animation = personality_honorable }",
            "\ttrigger = { scope:kehillah_niche_author ?= { has_variable = kehillah_sefer_my_latest_work } }",
            "\timmediate = {", "\t\tkehillah_spark_ripen_all_effect = yes",
            "\t\tscope:kehillah_niche_author = { var:kehillah_sefer_book_library ?= { save_scope_as = kehillah_niche_library } }", "\t}",
            "\toption = { name = kehillah_spark.0004.a }", "}", "",
            "# A ruling, remembered as a deed. An event of its own, because the calls stand in options, whose",
            "# tooltips run every effect again each frame, hidden or not (live 2026-12-21: 85,000 errors).",
            "kehillah_spark.0005 = {", "\ttype = character_event", "\thidden = yes",
            "\timmediate = { kehillah_spark_from_deed_ruling_effect = yes }", "}",
            "# The same for a sermon preached and a letter answered.",
            "kehillah_spark.0006 = {", "\ttype = character_event", "\thidden = yes",
            "\timmediate = { kehillah_spark_from_deed_sermon_effect = yes }", "}",
            "kehillah_spark.0007 = {", "\ttype = character_event", "\thidden = yes",
            "\timmediate = { kehillah_spark_from_deed_letter_effect = yes }", "}"]
    return "\n".join(out) + "\n"


def custom() -> str:
    out = [HEADER, "# The whole study-icon sentence of the scheme panel: what the open book can suggest.",
           "KehillahSparkStudyLine = {", "\ttype = character"]
    out += [f"\ttext = {{ trigger = {{ var:kehillah_study_current_work ?= flag:{work} }} localization_key = kehillah_spark_bookline_{work} }}"
            for work in sorted(WORKS) if work not in AUTHORED]
    out += ["\ttext = { trigger = { always = yes } localization_key = kehillah_spark_bookline_custom fallback = yes }", "}"]
    return "\n".join(out) + "\n"


def sgui() -> str:
    out = [HEADER, "# The buttons on an inspiration's card (gui/kehillah_spark_cards.gui). Scope: the player."]
    for s in SLOTS:
        out += [f"kehillah_spark_write_{s} = {{", "\tscope = character", f"\tis_shown = {{ has_variable = kehillah_spark_{s}_niche }}", "\tis_valid = {",
                f"\t\tcustom_tooltip = {{ text = kehillah_spark_needed_tt var:kehillah_spark_{s}_left ?= 0 }}",
                "\t\tkehillah_sefer_can_write_trigger = yes", "\t\tis_adult = yes", "\t\tis_imprisoned = no",
                "\t\tcustom_tooltip = { text = kehillah_writing_no_active_project_tt NOT = { kehillah_writing_busy_trigger = yes } }",
                "\t\tpiety >= kehillah_rabbi_book_piety_cost", "\t}", "\teffect = { trigger_event = kehillah_spark.0001 }", "}",
                f"kehillah_spark_discard_{s} = {{", "\tscope = character", f"\tis_shown = {{ has_variable = kehillah_spark_{s}_niche }}",
                # 2026-12-26: one at a time. Both crosses wrote to kehillah_spark_discarding, so two pressed in a row emptied the same card twice.
                f"\tis_valid = {{ NOT = {{ var:kehillah_writing_slot ?= flag:{s} }} NOT = {{ has_variable = kehillah_spark_discarding }} }}", "\teffect = {",
                f"\t\tset_variable = {{ name = kehillah_spark_discarding value = flag:{s} }}",
                f"\t\tset_variable = {{ name = kehillah_spark_discarding_niche value = var:kehillah_spark_{s}_niche }}",
                *(f"\t\tif = {{ limit = {{ has_variable = kehillah_spark_{s}_{k} }} set_variable = {{ name = kehillah_spark_discarding_{k} value = var:kehillah_spark_{s}_{k} }} }}" for k in SAID),
                "\t\ttrigger_event = kehillah_spark.0003", "\t}", "}"]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- localization
def book_noun(niche):
    form, detail = N.NICHES[niche]
    if niche in N.TRACKS:
        w, m = detail
        on = N.CORE[w][1]
        return {"midrash": f"a midrash on {on}", "iyyun": f"novellae on {on}", "aggadah": f"a commentary on the Aggadah of {on}",
                "remez": f"an allegorical commentary on {on}", "esoteric": f"a commentary on the secrets of {on}",
                "devotion": f"a devotional commentary on {on}", "tradition": f"a commentary on {on} and its traditions"}.get(m, f"a plain-sense commentary on {on}")
    if niche == "law_code":
        return "a code of the whole law"
    if niche == "law_mitzvot":
        return "a book of the commandments"
    if niche == "talmud_whole":
        return "a commentary on the whole Talmud"
    if form == "law":
        return f"a book of law on {N.LAW_ON[detail]}"
    return FORMS[form][2]


def card_title(niche):
    noun = book_noun(niche)
    return noun[0].upper() + noun[1:]


def with_links(label):
    """A condition's text, with every book and tenet it names linked."""
    import re
    label = re.sub(r"\$kehillah_lib_name_(\w+?)\$", lambda m: linked(m[1]), label)
    return re.sub(r"\$(tenet_\w+?)_name\$", lambda m: f"#tooltip:{m[1]}_desc #L ${m[1]}_name$#!#!", label)


def linked(work):
    return f"#tooltip:kehillah_lib_tt_{work} #L $kehillah_lib_name_{work}$#!#!"


def book_line(work):
    if work in N.CORE:
        return "Each step deeper on one of its tracks can give you an inspiration for a book on it."
    fs = kinds_of(work)
    if work in GLOSSABLE:
        return f"Finishing it can give you an inspiration for {' or '.join(['glosses on it'] + [FORMS[f][2] for f in fs])}."
    if fs:
        return f"Finishing it can give you an inspiration for {' or '.join(FORMS[f][2] for f in fs)}."
    return "It gives no inspiration of its own."


def loc() -> str:
    out = ["l_english:", ' kehillah_spark_form_unknown:0 "a new work"', ' kehillah_spark_book_super:0 "glosses on another\'s book"',
           ' kehillah_spark_card_super:0 "Glosses"', ' kehillah_spark_open_place:0 "No inspiration yet"', ' kehillah_spark_of_places:0 " of 2"',
           ' kehillah_spark_how_they_come:0 "A step deeper on a core text gives an inspiration for a book on it; finishing a book of thought or law gives one for another of its kind."', ' kehillah_spark_row_none:0 ""', ' kehillah_spark_could_none:0 ""',
           ' kehillah_title_a_super:0 "The Glosses of"', ' kehillah_title_b_super:0 ""']
    out += [f' kehillah_spark_disc_{d}:0 "{v[0]}"' for d, v in DISCS.items()]
    for form, (_, _, noun, title) in FORMS.items():
        out += [f' kehillah_spark_form_{form}:0 "{noun}"', f' kehillah_spark_title_{form}:0 "{title}"']
    for niche in N.NICHES:
        noun = book_noun(niche)
        a, b = N.by_author(niche)
        out += [f' kehillah_spark_book_{niche}:0 "{noun}"', f' kehillah_spark_card_{niche}:0 "{card_title(niche)}"',
                f' kehillah_title_a_{niche}:0 "{a} of"', f' kehillah_title_b_{niche}:0 "{b}"']
    for table in (N.PATTERNS, *N.PHRASES.values()):
        for p, (heb, eng) in table.items():
            out += [f' kehillah_title_p_{p}:0 "{heb}"', f' kehillah_title_g_{p}:0 "{eng}"']
    tracks = [(w, m, d) for w, m in N.TRACKS.values() for d in (2, 3, 4, 5)]
    for w, m, d in tracks:
        out.append(f' kehillah_spark_row_depth_{w}_{m}_{d}:0 "#V $kehillah_depth_name_{d}$#! in [kehillah_reading_{m}|E] on {linked(w)}"')
    out += [' kehillah_spark_row_glossed:0 "Read the book itself"',
            ' kehillah_spark_row_steps_iyyun:0 "Depth in [kehillah_reading_iyyun|E] across all six orders of the Bavli"',
            ' kehillah_spark_row_steps_pesak:0 "Depth in [kehillah_reading_pesak|E] across all six orders of the Bavli"',
            ' kehillah_spark_raised:0 " #weak to go beyond the books your rite esteems#!"',
            ' kehillah_spark_count_open:0 " #weak ("', ' kehillah_spark_count_of:0 " of "', ' kehillah_spark_count_close:0 ")#!"',
            ' kehillah_lib_name_talmud_whole:0 "the Talmud"']
    out += [f' kehillah_spark_row_gloss_{d}:0 "#V $kehillah_depth_name_{d}$#! in the reading it follows"' for d in (1, 2, 3)]
    out += [' kehillah_spark_row_orders:0 "#V $kehillah_depth_name_2$#! in [kehillah_reading_pesak|E] on two orders"',
            ' kehillah_spark_row_letters:0 "Answer three she\'elot"']
    for form, need in N.READ_NEED.items():
        noun = N.READ_NOUN[form]
        if need == 1:
            noun = {"siddur": "order of prayer", "translation": "work of the philosophers"}[form]
        out.append(f' kehillah_spark_row_read_{form}:0 "Read {("", "one", "two", "three")[need]} {noun}"')
    # The line's flag is the tenet's own (tenet_asceticism), so every tenet has a text.
    out += [f' kehillah_spark_row_{t}:0 "Hold ${tenets.KEY.format(t)}$"' for t in tenets.TENETS]
    for t in TOPIC_NAMES:
        link = f"#tooltip:kehillah_din_topic_tt_{t} #L $kehillah_din_topic_{t}$#!#!"
        out.append(f' kehillah_spark_row_topic_{t}:0 "' + (
            f"#V $kehillah_depth_name_2$#! in [kehillah_reading_pesak|E] on {link}" if TOPIC_ORDERS[t] else f"Judge a case of {link}") + '"')
    for key in HIST_NICHE:
        # Named by its author alone, a book not yet written is called what it is (Rashi may not be born).
        name_ = N.KNOWN_BY_AUTHOR[key][1] if key in N.KNOWN_BY_AUTHOR else f"$kehillah_lib_name_{key}$"
        out.append(f' kehillah_spark_could_{key}:0 "This could become #tooltip:kehillah_lib_tt_{key} #L {name_}#!#!."')
        out.append(f' kehillah_spark_could_short_{key}:0 "Could become #L {name_}#!"')
        out.append(f' kehillah_spark_could_tt_{key}:0 "#T {name_[0].upper() + name_[1:]}#!\\n{NICHE_HINT[key]}."')
        out += [f' kehillah_spark_nc_{key}_{n}:0 "{with_links(label)}"' for n, (_, label) in enumerate(niche_conditions(key), 1)]
    out += [' kehillah_lib_name_deed_letter:0 "an answered she\'elah"', ' kehillah_lib_name_none:0 ""']
    for s in SLOTS:
        def flag(k):
            return f"GetPlayer.MakeScope.Var('kehillah_spark_{s}_{k}').GetFlagName"
        out += [f' kehillah_spark.0001.{s}:0 "Write [GetPlayer.Custom(\'KehillahIdea_{s}\')]."',
                f' kehillah_spark.0001.{s}.could:0 "[Localize(Concatenate(\'kehillah_spark_could_\', {flag("could")}))] #P You have done all it asks.#!"']
    out += [f' kehillah_spark_bookline_{work}:0 "{book_line(work)}"' for work in sorted(WORKS) if work not in AUTHORED]
    out += [' kehillah_spark_bookline_custom:0 "Finishing it can give you an inspiration for a work of its kind, or for glosses on it."']
    toast = "[GetPlayer.Custom('KehillahIdea_toast')]"
    out += [f' kehillah_spark_new_toast:0 "An idea for {toast}. #weak Click to see what it needs.#!"',
            f' kehillah_spark_passed_toast:0 "Our rite has come to esteem a book as deep as mine would be. I must go deeper to write {toast}."',
            f' kehillah_spark_near_toast:0 "One thing more, and I could write {toast}. #weak Click to see it.#!"',
            f' kehillah_spark_ready_toast:0 "I am ready to write {toast}. #weak Click to begin.#!"']
    return "\ufeff" + "\n".join(out) + "\n"


# ---------------------------------------------------------------- the card
VIEW = "GetPlayer.MakeScope.Var( 'kehillah_learning_view' ).Char"


def V(key):
    return f"{VIEW}.MakeScope.Var( Concatenate( 'kehillah_spark_', Concatenate( Scope.GetFlagName, '_{key}' ) ) )"


def progress(said, var):
    """The first line's text with how far he is, and why it asks so much. var(key) -> the variable."""
    num = lambda k: f"IntToString( FixedPointToInt( {var(k)}.GetValue ) )"
    yes = lambda k: f"EqualTo_CFixedPoint( {var(k)}.GetValue, '(CFixedPoint)1' )"
    count = (f"Concatenate( Localize( 'kehillah_spark_count_open' ), Concatenate( {num('have')}, Concatenate( Localize( 'kehillah_spark_count_of' ), "
             f"Concatenate( {num('need')}, Localize( 'kehillah_spark_count_close' ) ) ) ) )")
    return (f"Concatenate( {said}, Concatenate( Select_CString( {yes('count')}, {count}, '' ), "
            f"Select_CString( {yes('raised')}, Localize( 'kehillah_spark_raised' ), '' ) ) )")


def check_line(value: str, text: str, indent: int, visible: str, width: int) -> str:
    """One check or cross with its line of text."""
    t = "\t" * indent
    return f"""{t}hbox = {{
{t}	visible = "{visible}"
{t}	spacing = 4
{t}	widget = {{
{t}		size = {{ 16 16 }}
{t}		icon = {{
{t}			visible = "[EqualTo_CFixedPoint( {value}, '(CFixedPoint)1' )]"
{t}			size = {{ 16 16 }}
{t}			texture = "gfx/interface/icons/symbols/icon_check.dds"
{t}		}}
{t}		icon = {{
{t}			visible = "[EqualTo_CFixedPoint( {value}, '(CFixedPoint)0' )]"
{t}			size = {{ 16 16 }}
{t}			texture = "gfx/interface/icons/symbols/icon_cross.dds"
{t}		}}
{t}	}}
{t}	text_multi = {{
{t}		autoresize = yes
{t}		max_width = {width}
{t}		min_width = {width}
{t}		text = "{text}"
{t}		align = left|nobaseline
{t}		format_override = {{ weak medium }}
{t}	}}
{t}}}"""


# Every width in the tab is fixed: one row across the parchment (580 wide), leaving room for the scrollbar.
ROW_W = 550
STAGE_W = 116  # the manuscript's picture
EDGE = 10  # clear space at a row's right end
BODY_W = ROW_W - STAGE_W - 8 - EDGE
WRITE_W = 110


def gui() -> str:
    could = f"{V('could')}.GetFlagName"
    has_could = f"And( {V('could')}.IsSet, Not( EqualTo_string( {could}, 'none' ) ) )"
    # A historical author's own book (Rashi's on the Torah) asks what that book asks, and nothing else.
    own = f"Not( EqualTo_string( {V('hist')}.GetFlagName, 'none' ) )"
    list_w = BODY_W - WRITE_W - 4 - 20
    def text(n):
        said = f"Localize( Concatenate( 'kehillah_spark_row_', {V(f'l{n}')}.GetFlagName ) )"
        return progress(said, V) if n == 1 else said
    rows = "\n".join(check_line(f"{V(f'r{n}')}.GetValue", f"[{text(n)}]", 7,
                                f"[GreaterThanOrEqualTo_CFixedPoint( {V(f'r{n}')}.GetValue, '(CFixedPoint)0' )]", list_w) for n in ROWS)

    def conds(indent, width):
        out = []
        for n in range(1, MAX_CONDITIONS + 1):
            key = f"Concatenate( Concatenate( 'kehillah_spark_nc_', {could} ), '_{n}' )"
            value = f"{VIEW}.MakeScope.ScriptValue( {key} )"
            out.append(check_line(value, f"[Localize( {key} )]", indent, f"[GreaterThanOrEqualTo_CFixedPoint( {value}, '(CFixedPoint)0' )]", width))
        return "\n".join(out)
    # A work of thought does not name its tenet here: that has a line of its own.
    title = (f"Select_CString( And( {V('about')}.IsSet, Not( EqualTo_string( {V('about')}.GetFlagName, 'none' ) ) ), {VIEW}.Custom( Concatenate( 'KehillahIdea_', Scope.GetFlagName ) ), "
             f"Localize( Concatenate( 'kehillah_spark_card_', {N.shown(V('niche') + '.GetFlagName')} ) ) )")
    held = f"{V('niche')}.IsSet"
    mine = f"{VIEW}.IsLocalPlayer"
    work = f"{V('work')}.GetFlagName"

    def button(kind):
        return f"GetScriptedGui( Concatenate( 'kehillah_spark_{kind}_', Scope.GetFlagName ) )"
    root = "GuiScope.SetRoot( GetPlayer.MakeScope ).End"

    def has(d, n):
        return f"{VIEW}.MakeScope.Var( 'kehillah_spark_{d}_{n}_niche' ).IsSet"

    # A discipline with nothing in it shows one open place, not two: its second waits for the first.
    # 2026-12-26: but a second place that holds an idea is always shown. With the first set aside and the
    # second filled, the idea in the second could not be seen, written or set aside, and it kept the next
    # idea out (Rashi's campaign, faults 75 and 83).
    sections = "\n".join(f"""			vbox = {{
				spacing = 4
				ignoreinvisible = yes
				kehillah_learning_heading = {{
					tooltip = "KEHILLAH_LEARNING_INTRO_SPARKS"
					blockoverride "head_tint" {{ color = {{ {c} 1 }} }}
					blockoverride "head_text" {{ text = "kehillah_spark_disc_{d}" }}
					blockoverride "head_right" {{ text = "[Concatenate( IntToString( Add_int32( Select_int32( {has(d, 1)}, '(int32)1', '(int32)0' ), Select_int32( {has(d, 2)}, '(int32)1', '(int32)0' ) ) ), Localize( 'kehillah_spark_of_places' ) )]" }}
				}}
				vbox = {{
					spacing = 6
					ignoreinvisible = yes
					datamodel = "[{VIEW}.MakeScope.GetList( 'kehillah_spark_slots_{d}' )]"
					item = {{
						kehillah_spark_card = {{
							blockoverride "place_shown" {{ visible = "[Or( Or( {has(d, 1)}, EqualTo_string( Scope.GetFlagName, '{d}_1' ) ), {has(d, 2)} )]" }}
							blockoverride "stage_tint" {{ color = {{ {c} 1 }} }}
						}}
					}}
				}}
			}}""" for d, c in DISC_COLOR.items())
    return f"""##########################################################################
# INSPIRATIONS for the Learning window (2026-12-21). GENERATED by
# scripts/kehillah_writing_sparks.py -- edit the script, not this.
# One shared card for all six places. kehillah_spark_sections, the tab's whole content, has a section
# for each discipline: its heading, then the two flags of kehillah_spark_slots_<discipline>
# (parshanut_1, parshanut_2) of the character shown, and every text is computed from the flag's name.
# 2026-12-23 redesign: an inspiration is a full row with a manuscript's picture (the historical work
# it could become, else the book it came from; kehillah_sefer_portrait_<work>), and an open place a
# thin strip. Every width is fixed: vanilla's `expand` grows sideways too, and loose in the headings
# and cards it pushed the rows off the parchment; stretch downward with a spacer widget.
##########################################################################
types KehillahSparkCards
{{
	type kehillah_spark_sections = vbox {{
		margin = {{ 0 6 }}
		spacing = 12
		ignoreinvisible = yes
{sections}
			### Nothing yet in any discipline: how one comes.
			vbox = {{
				visible = "[EqualTo_CFixedPoint( {VIEW}.MakeScope.ScriptValue( 'kehillah_spark_held_count_value' ), '(CFixedPoint)0' )]"
				margin_top = 34
				spacing = 10
				icon = {{ size = {{ 128 128 }} alpha = 0.55 texture = "gfx/interface/icons/kehillah_library/kehillah_sefer_portraits.dds" framesize = {{ 128 128 }} frame = 36 }}
				text_multi = {{
					autoresize = yes
					max_width = 380
					min_width = 380
					align = center|nobaseline
					default_format = "#light_background"
					using = Text_Light_Background_Overrides
					text = "kehillah_spark_how_they_come"
				}}
			}}
	}}

	type kehillah_spark_card = vbox {{
		block "place_shown" {{}}
		ignoreinvisible = yes

		### An open place.
		kehillah_learning_empty_strip = {{
			visible = "[Not( {held} )]"
			tooltip = "KEHILLAH_LEARNING_INTRO_SPARKS"
			blockoverride "strip_text" {{ text = "kehillah_spark_open_place" }}
		}}

		hbox = {{
			visible = "[{held}]"
			margin_top = 8
			margin_bottom = 8
			margin_right = {EDGE}
			spacing = 8
			background = {{ using = Background_Area_ExtraDark alpha = 0.85 }}
			### Every line met: a gold frame.
			background = {{
				visible = "[EqualTo_CFixedPoint( {V('left')}.GetValue, '(CFixedPoint)0' )]"
				using = Background_Frame_Gold
			}}

			### The manuscript, lit in its discipline's colour. On hover, the book or deed that gave the idea.
			widget = {{
				size = {{ {STAGE_W} 104 }}
				tooltip = "[Concatenate( Select_CString( EqualTo_string( {V('niche')}.GetFlagName, 'super' ), Localize( 'kehillah_spark_on' ), Localize( 'kehillah_spark_from' ) ), Localize( Concatenate( 'kehillah_lib_name_', {work} ) ) )]"
				icon = {{
					parentanchor = center
					size = {{ 210 136 }}
					texture = "gfx/interface/colors/white.dds"
					block "stage_tint" {{ color = {{ 0.4 0.4 0.4 1 }} }}
					alpha = 0.75
					modify_texture = {{ texture = "gfx/interface/component_masks/mask_fade_circle.dds" blend_mode = alphamultiply }}
				}}
				icon = {{
					parentanchor = center
					size = {{ 104 104 }}
					texture = "gfx/interface/icons/kehillah_library/kehillah_sefer_portraits.dds"
					framesize = {{ 128 128 }}
					frame = "[FixedPointToInt( GetPlayer.MakeScope.ScriptValue( Concatenate( 'kehillah_sefer_portrait_', Select_CString( {has_could}, {could}, {work} ) ) ) )]"
				}}
			}}

			vbox = {{
				layoutpolicy_vertical = expanding
				spacing = 4
				ignoreinvisible = yes

				### What the book is; on hover, the book or deed that gave the idea.
				hbox = {{
					spacing = 4
					text_multi = {{
						autoresize = yes
						max_width = {BODY_W - 24}
						min_width = {BODY_W - 24}
						default_format = "#high"
						using = Font_Size_Medium
						text = "[{title}|U]"
						tooltip = "[Concatenate( Select_CString( EqualTo_string( {V('niche')}.GetFlagName, 'super' ), Localize( 'kehillah_spark_on' ), Localize( 'kehillah_spark_from' ) ), Localize( Concatenate( 'kehillah_lib_name_', {work} ) ) )]"
						align = left|nobaseline
					}}
					widget = {{
						size = {{ 20 24 }}
						button_close = {{
							visible = "[{mine}]"
							parentanchor = center
							size = {{ 20 20 }}
							enabled = "[{button('discard')}.IsValid( {root} )]"
							onclick = "[{button('discard')}.Execute( {root} )]"
							tooltip = "kehillah_spark_discard_tt"
						}}
					}}
				}}

				### The historical work it could become. What that work was, and what it asks, on hover.
				text_multi = {{
					visible = "[And( {has_could}, Not( {own} ) )]"
					autoresize = yes
					max_width = {BODY_W}
					min_width = {BODY_W}
					text = "[Localize( Concatenate( 'kehillah_spark_could_short_', {could} ) )]"
					align = left|nobaseline
					tooltipwidget = {{ kehillah_spark_could_tooltip = {{}} }}
				}}
				widget = {{ size = {{ {BODY_W} 3 }} divider_light = {{ size = {{ {BODY_W} 3 }} }} }}

				### Everything it asks of its author, in one list, and the button at its foot.
				hbox = {{
					layoutpolicy_vertical = expanding
					spacing = 4
					vbox = {{
						layoutpolicy_vertical = expanding
						spacing = 3
						ignoreinvisible = yes
{rows}
						vbox = {{
							visible = "[And( {has_could}, {own} )]"
							spacing = 1
							ignoreinvisible = yes
{conds(8, list_w)}
						}}
						widget = {{ layoutpolicy_vertical = expanding size = {{ 1 1 }} }}
					}}
					vbox = {{
						layoutpolicy_vertical = expanding
						widget = {{ layoutpolicy_vertical = expanding size = {{ {WRITE_W} 1 }} }}
						button_standard = {{
							visible = "[{mine}]"
							size = {{ {WRITE_W} 30 }}
							text = "kehillah_spark_write_button"
							enabled = "[{button('write')}.IsValid( {root} )]"
							onclick = "[{button('write')}.Execute( {root} )]"
							onclick = "[GetVariableSystem.Clear( 'kehillah_learning_open' )]" ### its event would lie behind these
							onclick = "[GetVariableSystem.Clear( 'kehillah_sefarim_ledger_open' )]"
							tooltip = "[{button('write')}.BuildTooltip( {root} )]"
							glow = {{
								visible = "[EqualTo_CFixedPoint( {V('left')}.GetValue, '(CFixedPoint)0' )]"
								glow_radius = 8
								using = Glow_Standard
								using = Color_Bright_Yellow
							}}
						}}
					}}
				}}
			}}
		}}
	}}

	type kehillah_spark_could_tooltip = widget {{
		using = GeneralTooltipSetup
		alwaystransparent = no
		using = DefaultTooltipBackground
		vbox = {{
			set_parent_size_to_minimum = yes
			margin = {{ 16 10 }}
			spacing = 4
			ignoreinvisible = yes
			text_multi = {{
				autoresize = yes
				max_width = 380
				min_width = 380
				text = "[Localize( Concatenate( 'kehillah_spark_could_tt_', {could} ) )]"
				align = left|nobaseline
			}}
			text_multi = {{
				autoresize = yes
				max_width = 380
				min_width = 380
				text = "kehillah_spark_could_asks"
				default_format = "#weak"
				align = left|nobaseline
			}}
{conds(3, 356)}
		}}
	}}
}}
"""


def main() -> None:
    for key, fn in (("triggers", triggers), ("values", values), ("effects", effects), ("custom", custom), ("sgui", sgui)):
        OUT[key].write_text("\ufeff" + fn(), encoding="utf-8", newline="\n")
    OUT["events"].write_text(events(), encoding="utf-8", newline="\n")
    OUT["loc"].write_text(loc(), encoding="utf-8", newline="\n")
    OUT["gui"].write_text(gui(), encoding="utf-8", newline="\n")
    subjects.write(SLOTS, FORM_DISC)


if __name__ == "__main__":
    main()
