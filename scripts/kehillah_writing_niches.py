"""The niches a book can fill, and the titles a new book can carry (2026-12-21, stage 8:
docs/spec/2026-12-20-ways-of-reading-addendum.md, section 13).

Tables only. scripts/kehillah_writing_sparks.py turns them into script.

A niche is a text, a way of reading and a kind of work. Ids:
  t_<text>_<reading>   a commentary, midrash or novellae on a core text, by one reading
  law_<domain>         a book of law on two topics, the first of that domain
  law_code             a code of the whole law
  <form>_<tenet>       a work of thought that argues for a tenet
  <form>               every other kind has one niche
  super                a gloss on a lasting commentary (its room is counted per commentary)
"""

from kehillah_book_forms import COMMENTARY
from kehillah_din_topics import DOMAINS
from kehillah_mastery_methods import METHODS, SCRIPTURE

CORE = {
    **{f"work_tanakh_{k}": ("scripture", n) for k, n in
       (("torah", "the Torah"), ("neviim", "Nevi'im"), ("ketuvim", "Ketuvim"))},
    "work_samaritan_pentateuch": ("scripture", "the Samaritan Pentateuch"),
    "work_orit": ("scripture", "the Orit"),
    "work_mishnah": ("talmud", "the Mishnah"),
    **{f"work_bavli_{o}": ("talmud", n) for o, n in
       (("zeraim", "Berakhot"), ("moed", "Moed"), ("nashim", "Nashim"), ("nezikin", "Nezikin"),
        ("kodashim", "Kodashim"), ("tahorot", "Niddah"))},
    **{f"work_yerushalmi_{o}": ("yerushalmi", f"{n} of the Yerushalmi") for o, n in
       (("zeraim", "Zeraim"), ("moed", "Moed"), ("nashim", "Nashim"), ("nezikin", "Nezikin"))},
}
TORAH = "work_tanakh_torah"
PROFILES = {w: tuple(SCRIPTURE[w]) if w in SCRIPTURE else ("iyyun", "pesak", "aggadah") for w in CORE}
READING_ID = {m: v[0] for m, v in METHODS.items()}
READING_NAME = {"pshat": "Peshat", "remez": "Remez", "midrash": "Derash", "esoteric": "Sod", "devotion": "Devotion",
                "tradition": "Tradition", "iyyun": "Iyyun", "aggadah": "Aggadah", "pesak": "Pesak"}

# Tenets a work of thought may argue for, by form.
THESES = {
    "systematic_dialogue": ["tenet_kehillah_hokhmah", "tenet_literalism", "tenet_unrelenting_faith", "tenet_kehillah_avelei_tziyon"],
    "disputation": ["tenet_kehillah_hokhmah", "tenet_literalism", "tenet_unrelenting_faith"],
    "mystical": ["tenet_esotericism", "tenet_kehillah_hokhmah"],
    "ethics": ["tenet_asceticism"],
    "devotion": ["tenet_asceticism", "tenet_kehillah_covenant_community"],
    "dialogue": ["tenet_literalism", "tenet_unrelenting_faith"],
}
TENET_NAME = {
    "tenet_kehillah_hokhmah": "Reasoned Theology", "tenet_literalism": "Literalism",
    "tenet_unrelenting_faith": "Unrelenting Faith", "tenet_kehillah_avelei_tziyon": "Sacred Homeland",
    "tenet_esotericism": "Esotericism", "tenet_asceticism": "Asceticism", "tenet_kehillah_covenant_community": "Covenant Community",
}
# How many books of its kind a writer has read first. Three for thought (A12); fewer where the
# library holds few of the kind.
READ_NEED = {"systematic_dialogue": 3, "disputation": 3, "dialogue": 3, "mystical": 3, "ethics": 3, "devotion": 3,
             "poetry": 2, "grammar": 2, "chronicle": 2, "siddur": 1, "minhag": 2, "tradition_history": 2,
             "translation": 1, "scriptural_law": 2}
# Kinds that count together when a writer has read "three of that kind".
KIN = {"systematic_dialogue": ("systematic_dialogue", "disputation", "translation"),
       "disputation": ("disputation", "systematic_dialogue"),
       "dialogue": ("dialogue", "systematic_dialogue", "disputation"),
       "ethics": ("ethics", "devotion"), "devotion": ("devotion", "ethics")}
READ_NOUN = {"systematic_dialogue": "works of philosophy", "disputation": "works that defend the faith",
             "dialogue": "works of argument", "mystical": "works of the hidden wisdom", "ethics": "works of ethics",
             "devotion": "works of ethics and devotion", "poetry": "books of sacred verse", "grammar": "works on the holy tongue",
             "chronicle": "histories", "siddur": "orders of prayer", "minhag": "books of custom",
             "tradition_history": "histories of the sages", "translation": "works of the philosophers",
             "scriptural_law": "books of commandments"}


def track_niche(work, method):
    return f"t_{work}_{method}"


TRACKS = {track_niche(w, m): (w, m) for w in CORE for m in PROFILES[w] if m != "pesak"}


def track_form(work, method):
    kind = CORE[work][0]
    return ("midrash" if method == "midrash" else "torah") if kind == "scripture" else kind


SINGLE = ["poetry", "grammar", "chronicle", "siddur", "minhag", "tradition_history", "translation", "scriptural_law", "responsa"]
# niche id -> (form, detail)
NICHES = {n: (track_form(*t), t) for n, t in TRACKS.items()}
NICHES.update({f"law_{d}": ("law", d) for d in DOMAINS})
NICHES["law_code"] = ("law", None)
NICHES.update({f"{form}_{t}": (form, t) for form, ts in THESES.items() for t in ts})
NICHES.update({form: (form, None) for form in SINGLE})
assert not any(n == "super" for n in NICHES)

# The niche each dated historical work fills. A commentary on the whole Talmud belongs to no
# single order and fills none: None (it stays what an Iyyun novella on any order could become).
HISTORY = {
    "work_tafsir_saadia": track_niche(TORAH, "pshat"), "work_yefet_commentary": track_niche(TORAH, "pshat"),
    "work_rashi_torah": track_niche(TORAH, "pshat"), "work_ibn_ezra_torah": track_niche(TORAH, "pshat"),
    "work_sefer_hamivhar": track_niche(TORAH, "pshat"), "work_ramban_torah": track_niche(TORAH, "esoteric"),
    "work_salmon_ben_jeroham_commentary": track_niche("work_tanakh_ketuvim", "pshat"),
    "work_radak_neviim": track_niche("work_tanakh_neviim", "pshat"),
    "work_lekach_tov": track_niche(TORAH, "midrash"),
    "work_siponto_zeraim": track_niche("work_yerushalmi_zeraim", "iyyun"),
    "work_rabbenu_hananel": None, "work_rashi_talmud": None, "work_sefer_haarukh": None, "work_tosafot": None,
    "work_maggid_mishneh": "super",
}
WHOLE_TALMUD = [k for k, v in HISTORY.items() if v is None]
GLOSSED_BY = {"work_maggid_mishneh": "work_mishneh_torah"}


def history_niche(key, form, work):
    if key in HISTORY:
        return HISTORY[key]
    if form == "law":
        return "law_code"
    if form in THESES:
        t = work.get("writing_thesis_tenet")
        return f"{form}_{t if t in THESES[form] else THESES[form][-1]}"
    return form


# Commentaries that can be glossed: every one that comments on a core text, and the two books
# of law that drew glossators. source -> [(core text, reading)], strongest reading first.
def glossable(works):
    out = {}
    order = {"large": 0, "medium": 1, "small": 2}
    for source, entries in COMMENTARY.items():
        if source not in works:
            continue
        pairs = [(t, m, order[s]) for targets, reads in entries for t in targets for m, s in reads.items() if t in CORE]
        best = min(p[2] for p in pairs)
        out[source] = [(t, m) for t, m, s in pairs if s == best]
    for code in ("work_hilkhot_harif", "work_mishneh_torah"):
        if code in works:
            out[code] = [(f"work_bavli_{o}", "iyyun") for o in ("nezikin", "nashim", "moed")]
    return out


def gloss_size(source):
    """The depth a glossator needs on the track: the commentary's own size (S 1, M 2, L 3)."""
    n = {"small": 1, "medium": 2, "large": 3}
    if source not in COMMENTARY:
        return 3
    return max(n[s] for _, reads in COMMENTARY[source] for s in reads.values())


# How deep a historical author went, for "deeper than every author in it".
def history_depth(key, niche):
    if niche in TRACKS:
        w, m = TRACKS[niche]
        sizes = [r[m] for ts, r in COMMENTARY.get(key, []) if w in ts and m in r]
        return {"small": 2, "medium": 3, "large": 4}[sizes[0]] if sizes else 3
    return 4


# ---- Names (section 13, "Names") -------------------------------------------------------------
# Works known by their author alone: "The Commentary of <author> on the Torah" until written by
# him. The rest have a title of their own, which any author who meets the conditions may give it.
KNOWN_BY_AUTHOR = {
    "work_rashi_torah": ("Rashi's", "the great plain-sense commentary on the Torah"),
    "work_rashi_talmud": ("Rashi's", "the great line-by-line commentary on the Talmud"),
    "work_ibn_ezra_torah": ("Ibn Ezra's", "the grammarian's commentary on the Torah"),
    "work_ramban_torah": ("the Ramban's", "the commentary on the Torah that hints at its secrets"),
    "work_radak_neviim": ("the Radak's", "the plain-sense commentary on the Prophets"),
    "work_hilkhot_harif": ("the Rif's", "the Talmud distilled to its law"),
    "work_responsa_maharam": ("the Maharam of Rothenburg's", "the responsa that ruled the northern communities"),
    "work_responsa_rashba": ("the Rashba's", "the responsa sent from Barcelona to a whole sea of communities"),
}

# By the author: "<a> Meir of Worms<b>".
def by_author(niche):
    if niche in TRACKS:
        w, m = TRACKS[niche]
        on = CORE[w][1]
        noun = {"midrash": "The Midrash", "aggadah": "The Aggadot", "iyyun": "The Novellae"}.get(m, "The Commentary")
        if m == "esoteric":
            return "The Secrets", f" on {on}"
        if m == "remez":
            return "The Allegories", f" on {on}"
        return noun, f" on {on}"
    form, detail = NICHES[niche]
    if form == "law":
        return ("The Code", "") if detail is None else ("The Rulings", f" on {LAW_ON[detail]}")
    return {
        "responsa": ("The Responsa", ""), "poetry": ("The Poems", ""), "grammar": ("The Grammar", ""),
        "chronicle": ("The Chronicle", ""), "siddur": ("The Order of Prayer", ""), "minhag": ("The Customs", ""),
        "tradition_history": ("The Chain of Tradition", ""), "translation": ("The Translations", ""),
        "scriptural_law": ("The Book of Commandments", ""), "systematic_dialogue": ("The Philosophy", ""),
        "disputation": ("The Defence of the Faith", ""), "dialogue": ("The Dialogue", ""),
        "mystical": ("The Book of Secrets", ""), "ethics": ("The Ethics", ""), "devotion": ("The Duties", ""),
    }[form]


LAW_ON = {"calendar": "the Sabbath and Festivals", "prayer": "Prayer", "food": "Food", "land": "the Gifts of the Land",
          "purity": "Purity", "family": "Marriage and Family", "civil": "Civil Law", "community": "the Court and Community"}

# (2) A traditional pattern on the author's given name: "Minhat Meir". id: (Hebrew, English).
PATTERNS = {
    "minhat": ("Minhat", "The Offering of"), "beit": ("Beit", "The House of"), "yad": ("Yad", "The Hand of"),
    "divrei": ("Divrei", "The Words of"), "torat": ("Torat", "The Teaching of"), "magen": ("Magen", "The Shield of"),
    "ohel": ("Ohel", "The Tent of"), "mishnat": ("Mishnat", "The Study of"), "nahalat": ("Nahalat", "The Inheritance of"),
    "even": ("Even", "The Stone of"), "birkat": ("Birkat", "The Blessing of"), "damesek": ("Gan", "The Garden of"),
    "imrei": ("Imrei", "The Sayings of"), "keter": ("Keter", "The Crown of"), "leket": ("Leket", "The Gleanings of"),
    "shevet": ("Shevet", "The Staff of"), "zikhron": ("Zikhron", "The Memorial of"), "hukkei": ("Hukkei", "The Statutes of"),
    "pnei": ("Pnei", "The Face of"), "hazon": ("Hazon", "The Vision of"),
}
# (3) Phrase titles by pool. id: (Hebrew, English). None is the title of a book in the catalog.
PHRASES = {
    "scripture": {"or_torah": ("Or Torah", "Light of the Torah"), "beer_mayim": ("Be'er Mayim Hayyim", "Well of Living Waters"),
                  "tzeror_hamor": ("Tzeror ha-Mor", "Bundle of Myrrh"), "imrei_shefer": ("Imrei Shefer", "Goodly Words"),
                  "tiferet_mikra": ("Tiferet ha-Mikra", "Glory of Scripture"), "petah_einayim": ("Petah Einayim", "Opening of the Eyes"),
                  "keli_yakar": ("Keli Yakar", "Precious Vessel"), "ner_mitzvah": ("Ner Mitzvah", "Lamp of the Commandment")},
    "talmud": {"yam_talmud": ("Yam ha-Talmud", "Sea of the Talmud"), "sefat_emet": ("Sefat Emet", "Lip of Truth"),
               "migdal_oz": ("Migdal Oz", "Tower of Strength"), "shaar_hamelekh": ("Sha'ar ha-Melekh", "Gate of the King"),
               "pri_etz": ("Pri Etz", "Fruit of the Tree"), "ketzot": ("Ketzot ha-Hoshen", "Ends of the Breastplate"),
               "asefat_zekenim": ("Asefat Zekenim", "Gathering of the Elders"), "netiv_binah": ("Netiv Binah", "Path of Understanding")},
    "law": {"darkhei_din": ("Darkhei Din", "Ways of Judgment"), "shulhan_arukh": ("Lehem ha-Panim", "Bread of the Presence"),
            "shaarei_tzedek": ("Sha'arei Tzedek", "Gates of Justice"), "torat_habayit": ("Torat ha-Bayit", "Law of the House"),
            "peulat_sakhir": ("Pe'ulat Sakhir", "The Labourer's Wage"), "orhot_mishpat": ("Orhot Mishpat", "Paths of Judgment"),
            "luhot": ("Luhot ha-Edut", "Tablets of Testimony"), "kol_bo": ("Kol Bo", "All Is Within")},
    "thought": {"derekh_emunah": ("Derekh Emunah", "Way of Faith"), "ruah_hen": ("Ruah Hen", "Spirit of Grace"),
                "olam_katan": ("Olam Katan", "Small World"), "shevil_emunah": ("Shevilei Emunah", "Paths of Faith"),
                "maor_hasekhel": ("Ma'or ha-Sekhel", "Light of the Mind"), "even_bohan": ("Even Bohan", "Touchstone"),
                "magen_vahereb": ("Magen va-Herev", "Shield and Sword"), "ezer_haemunah": ("Ezer ha-Emunah", "Help of Faith")},
    "hidden": {"gan_naul": ("Gan Na'ul", "Garden Enclosed"), "keter_shem": ("Keter Shem Tov", "Crown of the Good Name"),
               "maayan": ("Ma'ayan ha-Hokhmah", "Spring of Wisdom"), "sod_hashem": ("Sod ha-Shem", "Secret of the Name"),
               "even_sapir": ("Even Sapir", "Sapphire Stone"), "sulam": ("Sulam ha-Aliyah", "Ladder of Ascent")},
    "devotion": {"orhot_tzaddikim": ("Orhot Tzaddikim", "Paths of the Righteous"), "menorat": ("Menorat ha-Ma'or", "Lamp of Light"),
                 "reshit": ("Reshit Hokhmah", "Beginning of Wisdom"), "sefer_hayirah": ("Sefer ha-Yir'ah", "Book of Awe"),
                 "mesillat": ("Mesillat Yesharim", "Path of the Upright"), "lev_tov": ("Lev Tov", "A Good Heart")},
    "poetry": {"shirei_tziyon": ("Shirei Tziyon", "Songs of Zion"), "zemirot": ("Zemirot Laylah", "Songs in the Night"),
               "anak": ("Sefer ha-Anak", "Book of the Necklace"), "kinnor": ("Kinnor Naim", "The Sweet Lyre"),
               "ayelet": ("Ayelet ha-Shahar", "Hind of the Dawn")},
    "history": {"emek_habakha": ("Emek ha-Bakha", "Vale of Tears"), "tzemah_david": ("Divrei Yemei Olam", "Annals of the World"),
                "seder_dorot": ("Seder ha-Dorot", "Order of the Generations"), "shalshelet": ("Shalshelet ha-Kabbalah", "Chain of Tradition"),
                "megillat": ("Megillat Zikaron", "Scroll of Remembrance")},
    "language": {"zikhron_lashon": ("Leshon Limmudim", "Tongue of the Learned"), "sefat_yeter": ("Sefat Yeter", "Lofty Speech"),
                 "tzahut": ("Sefer Tzahut", "Book of Clear Speech"), "mozenei": ("Moznei Lashon", "Scales of Language")},
    "prayer": {"avodat_halev": ("Avodat ha-Lev", "Service of the Heart"), "seder_avodah": ("Seder ha-Avodah", "Order of the Service"),
               "minhagot": ("Minhagei Avot", "Customs of the Fathers"), "shaarei_tefillah": ("Sha'arei Tefillah", "Gates of Prayer"),
               "mateh": ("Mateh Moshe", "Staff of Moses")},
}
POOL_OF_FORM = {"torah": "scripture", "midrash": "scripture", "talmud": "talmud", "yerushalmi": "talmud", "law": "law",
                "responsa": "law", "scriptural_law": "law", "systematic_dialogue": "thought", "disputation": "thought",
                "dialogue": "thought", "translation": "thought", "mystical": "hidden", "ethics": "devotion",
                "devotion": "devotion", "poetry": "poetry", "chronicle": "history", "tradition_history": "history",
                "grammar": "language", "siddur": "prayer", "minhag": "prayer"}

# What a custom book that is no commentary gives its readers' study: a small bonus to these
# readings, under the cap every other book's shares (kehillah_book_forms.FAMILY's rules).
FORM_FAMILY = {"law": ("pesak", "tradition"), "responsa": ("pesak", "tradition"), "minhag": ("pesak", "tradition"),
               "scriptural_law": ("pesak", "tradition"), "siddur": ("aggadah", "devotion"), "ethics": ("aggadah", "devotion"),
               "devotion": ("aggadah", "devotion"), "poetry": ("aggadah", "devotion"), "disputation": ("aggadah", "devotion"),
               "mystical": ("esoteric",), "systematic_dialogue": ("remez",), "dialogue": ("remez",), "translation": ("remez",),
               "grammar": ("pshat",)}


def check():
    import json
    from pathlib import Path
    works = json.loads((Path(__file__).with_name("kehillah_library_catalog.json")).read_text(encoding="utf-8"))["works"]
    named = {str((w.get("prose") or {}).get("name", "")).lower() for w in works.values()}
    for pool in PHRASES.values():
        for heb, _ in pool.values():
            assert heb.lower() not in named, heb


check()
